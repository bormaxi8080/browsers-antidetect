"""Replay Madify 1.2.3 sync serialization offline with synthetic records and no OAuth."""
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

from madify_windows import check


def section(source, start, end):
    begin = source.index(start)
    return source[begin:source.index(end, begin)]


STUBS = r'''
#![allow(dead_code)]
use std::{fs, path::Path};
use serde_json::{json, Value};

mod store { pub fn now() -> u64 { 10 } }

mod google {
    pub struct Config;
    pub fn access_from_refresh(_: &Config, _: &str) -> Result<String,String> { Ok("mock".into()) }
    fn drive_base() -> String { "https://mock.invalid".into() }
    fn drive_id(_: &str, _: &str, _: &str) -> Result<Option<String>,String> { Ok(Some("fixture".into())) }
    pub fn drive_download(_: &str, _: &str) -> Result<Option<Vec<u8>>,String> {
        Ok(Some(br#"{"updated_at":1}"#.to_vec()))
    }
    fn http(method: &str, url: &str, _: &str, data: &[u8]) -> Result<Vec<u8>,String> {
        assert_eq!(method, "PATCH");
        assert!(url.starts_with("https://mock.invalid/"));
        std::fs::write("request.json", data).unwrap();
        Ok(Vec::new())
    }
    // UPLOAD
}

mod profile {
    pub struct Local {
        pub dir: std::path::PathBuf, pub refresh: Option<String>, pub synced_at: u64,
        pub sync_hash: u64, pub sync_state: u8, pub syncing: Option<()>, pub last_sync: Option<()>
    }
    impl Local {
        // FORGET
    }
}
'''

TEST = r'''
fn main() {
    let dir = Path::new("fixture");
    fs::create_dir(dir).unwrap();
    let input = json!({
        "bookmark.json": [{"title":"bookmark","url":"https://example.invalid/","folder":"lab"}],
        "riwayat.json": [{"title":"visit","url":"https://example.invalid/?test=1","time":42}],
        "pengaturan.json": {"downloads":"lab-folder","dns_own":"https://example.invalid/dns",
                            "notes":["https://example.invalid"],"drive_sync":true},
        "akun-token": "dummy", "sync.json": {}, "akun.json": {}, "sesi.json": [], "downloads.json": []
    });
    for (name, data) in input.as_object().unwrap() {
        fs::write(dir.join(name), data.to_string()).unwrap();
    }
    let result = run_sync(&google::Config, "dummy", dir, 1, 0);
    assert!(matches!(result, SyncMsg::Pushed(..)));
    let payload: Value = serde_json::from_slice(&fs::read("request.json").unwrap()).unwrap();
    let files = &payload["files"];
    assert_eq!(files.as_object().unwrap().len(), 3);
    for name in ["bookmark.json","riwayat.json","pengaturan.json"] {
        assert_eq!(files[name], input[name]);
    }
    let mut profile = profile::Local {
        dir: dir.into(), refresh: Some("dummy".into()), synced_at: 1, sync_hash: 1,
        sync_state: 1, syncing: None, last_sync: None
    };
    profile.forget_sync();
    assert!(profile.refresh.is_none());
    assert!(!dir.join("akun-token").exists() && !dir.join("sync.json").exists());
    assert!(dir.join("riwayat.json").exists());
    println!("PASS: three full JSON files, local token and marker removed, local history retained");
}
'''


def main(path):
    blob = Path(path).read_bytes()
    check("Madify-Portable.zip", blob)
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        sync = archive.read("Madify/source/src/sync.rs").decode()
        google = archive.read("Madify/source/src/google.rs").decode()
    code = STUBS.replace("// UPLOAD", section(google, "pub fn drive_upload(", "#[cfg(test)]"))
    code = code.replace("// FORGET", section(sync, "pub(super) fn forget_sync(", "fn save_marker("))
    code += section(sync, "const SYNC_FILES:", "#[derive")
    code += section(sync, "fn hash_files(", "/// The bookmarks")
    code += section(sync, "fn run_sync(", "#[cfg(test)]") + TEST
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "src").mkdir()
        (root / "src/main.rs").write_text(code)
        (root / "Cargo.toml").write_text(
            '[package]\nname="madify-check"\nversion="0.1.0"\nedition="2021"\n'
            '[dependencies]\nserde_json="=1.0.157"\n')
        subprocess.run(["cargo", "run", "--quiet", "--offline"], cwd=root, check=True)


if __name__ == "__main__":
    main(sys.argv[1])
