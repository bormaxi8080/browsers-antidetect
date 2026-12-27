"""Offline checks for the exact archives in the two extension reports only."""
import base64
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import cbor2
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec, padding, utils

STORE = "61f7f2a6bfcf74cd0bc1fe2497cc9b04254c658f79f2145392867ea8366367cf"
ROOT = "c8a80e9afaef4e219b6fb5d7a71d0f101223bac5001ac28f9b0d43dc59a106db"
REPORTS = Path(__file__).resolve().parents[1] / "reports"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fields(data):
    # The reviewed CRX3 headers contain length-delimited protobuf fields.
    stream = iter(data)

    def number(first):
        value = first & 127
        shift = 7
        while first & 128:
            first = next(stream)
            value |= (first & 127) << shift
            shift += 7
        return value

    result = {}
    for byte in stream:
        tag = number(byte)
        check(tag & 7 == 2, "Unexpected wire type")
        length = number(next(stream))
        result.setdefault(tag >> 3, []).append(bytes(next(stream) for _ in range(length)))
    return result


def chrome(data, expected):
    check(data[:8] == b"Cr24\x03\x00\x00\x00", "Expected CRX3")
    end = 12 + int.from_bytes(data[8:12], "little")
    header = fields(data[12:end])
    signed, = header[10000]
    identifier, = fields(signed)[1]
    check("".join(chr(97 + int(n, 16)) for n in identifier.hex()) == expected, "CRX ID")
    message = b"CRX3 SignedData\x00" + len(signed).to_bytes(4, "little") + signed + data[end:]
    keys = []
    for kind in (2, 3):
        for proof in header.get(kind, []):
            parts = fields(proof)
            spki, = parts[1]
            signature, = parts[2]
            key = serialization.load_der_public_key(spki)
            if kind == 2:
                key.verify(signature, message, padding.PKCS1v15(), hashes.SHA256())
            else:
                key.verify(signature, message, ec.ECDSA(hashes.SHA256()))
            keys.append(digest(spki))
    check(STORE in keys and any(k.startswith(identifier.hex()) for k in keys), "Missing proof")
    return {"verified_spki_sha256": keys}


def contents(z, manifest, excluded):
    sections = manifest.replace(b"\r\n", b"\n").replace(b"\n ", b"").strip().split(b"\n\n")
    names = set()
    for section in sections[1:]:
        attributes = dict(line.split(b": ", 1) for line in section.splitlines())
        name = attributes[b"Name"].decode()
        check(name not in names, "Repeated entry")
        names.add(name)
        check(hashlib.sha256(z.read(name)).digest() == base64.b64decode(attributes[b"SHA256-Digest"]), name)
    files = [n for n in z.namelist() if not n.endswith("/")]
    check(len(files) == len(set(files)) and names == set(files) - excluded, "Archive coverage")
    return len(names)


def firefox(path, expected, root, replacement):
    # Mozilla uses CBOR null for external AAD (third_party/rust/cose/src/util.rs).
    def openssl(*args):
        return subprocess.run(["openssl", *args], capture_output=True, check=True).stdout

    def cert_id(cert):
        check(cert.subject.get_attributes_for_oid(x509.NameOID.COMMON_NAME)[0].value == expected, "XPI ID")

    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(path) as z:
        d = Path(tmp)
        manifest = z.read("META-INF/manifest.mf")
        sf = z.read("META-INF/mozilla.sf")
        (d / "sf").write_bytes(sf)
        (d / "sig").write_bytes(z.read("META-INF/mozilla.rsa"))
        def validate(*args):
            try:
                openssl(*args)
                return "current"
            except subprocess.CalledProcessError as error:
                if expected != "wayback_machine@mozilla.org" or b"certificate has expired" not in error.stderr:
                    raise
                openssl(*args[:1], "-attime", "1717200000", *args[1:])
                return "expired chain, verified at 2024-06-01 UTC"

        cms_status = validate("cms", "-verify", "-binary", "-inform", "DER", "-in", d / "sig",
                "-content", d / "sf", "-CAfile", root, "-no-CApath", "-no-CAstore",
                "-purpose", "any", "-signer", d / "signer", "-out", d / "out")
        signer = x509.load_pem_x509_certificate((d / "signer").read_bytes())
        cert_id(signer)
        check(base64.b64encode(hashlib.sha256(manifest).digest()) ==
              re.search(rb"SHA256-Digest-Manifest: (\S+)", sf)[1], "Manifest digest")
        excluded = {"META-INF/" + n for n in ("manifest.mf", "mozilla.sf", "mozilla.rsa")}
        contents(z, manifest, excluded)
        cose = z.read("META-INF/cose.manifest")
        count = contents(z, cose, excluded | {"META-INF/cose.manifest", "META-INF/cose.sig"})
        obj = cbor2.loads(z.read("META-INF/cose.sig"))
        check(obj.tag == 98, "Expected COSE Sign")
        protected, _, _, signatures = obj.value
        (entry,) = signatures
        headers, _, raw = entry
        params = cbor2.loads(headers)
        check(params[1] == -7 and len(raw) == 64, "Expected ES256")
        leaf = x509.load_der_x509_certificate(params[4])
        cert_id(leaf)
        pem = serialization.Encoding.PEM
        (d / "leaf").write_bytes(leaf.public_bytes(pem))
        (d / "chain").write_bytes(b"".join(x509.load_der_x509_certificate(i).public_bytes(pem)
                                           for i in cbor2.loads(protected)[4]))
        cose_status = validate("verify", "-CAfile", root, "-no-CApath", "-no-CAstore", "-untrusted", d / "chain", d / "leaf")
        sig = utils.encode_dss_signature(int.from_bytes(raw[:32], "big"), int.from_bytes(raw[32:], "big"))
        leaf.public_key().verify(sig, cbor2.dumps(["Signature", protected, headers, None, cose]),
                                 ec.ECDSA(hashes.SHA256()))
        renewal = {}
        if cms_status != "current" or cose_status != "current":
            ca = x509.load_pem_x509_certificate(replacement.read_bytes())
            fingerprint = ca.fingerprint(hashes.SHA256()).hex()
            check(fingerprint == "16761bc97f84d14efb888f36fc923a971865ae001c9288fc4fa47212955bf4a2",
                  "Unexpected intermediate")
            (d / "renewed").write_bytes(ca.public_bytes(pem))
            for name in ("signer", "leaf"):
                openssl("verify", "-CAfile", root, "-no-CApath", "-no-CAstore",
                        "-untrusted", d / "renewed", d / name)
            renewal["current_cms_and_cose_intermediate"] = fingerprint
        return {**renewal, "cms": cms_status, "cose": cose_status, "payload_files": count,
                 "cms_leaf": digest(signer.public_bytes(serialization.Encoding.DER)),
                "cose_leaf": digest(params[4])}


def audit(folder, root, replacement):
    cert = x509.load_pem_x509_certificate(root.read_bytes())
    check(cert.fingerprint(hashes.SHA256()).hex() == ROOT and root.read_bytes().count(b"BEGIN CERTIFICATE") == 1,
          "Unexpected AMO root")
    comparison = json.loads((REPORTS / "extension-comparison.json").read_text())
    pairs = comparison["packages"]
    for key, row in comparison["single_platform"].items():
        pairs[key] = {row["platform"]: row}
    for key, row in json.loads((REPORTS / "firefox-evidence.json").read_text()).items():
        pairs[key] = {"firefox": row}
    paths = {digest(p.read_bytes()): p for p in folder.iterdir() if p.suffix in {".crx", ".xpi"}}
    result = {}
    for key, builds in pairs.items():
        result[key] = {}
        for platform, row in builds.items():
            path = paths[row["sha256"]]
            identity = row.get("id") or row["guid"]
            proof = chrome(path.read_bytes(), identity) if platform == "chrome" else firefox(path, identity, root, replacement)
            result[key][platform] = {"version": row["version"], "sha256": row["sha256"], **proof}
    return {"amo_root": ROOT, "chrome_store_spki": STORE, "packages": result}


if __name__ == "__main__":
    print(json.dumps(audit(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])), indent=2))
