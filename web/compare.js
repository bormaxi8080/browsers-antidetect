import {link, asCSV} from "./catalog.js"

// Stable across reordering of both the product list and the variant list.
export function editions(r) {
  return (r.details.variants || []).flatMap(v => v.platforms.map(platform => ({
    platform, engine:v.engine, runtime:v.javascript,
    label:[platform, v.engine || "Unknown engine", v.javascript || "Unknown runtime"].join(" · ")
  })))
}

export function viewState(rows, params) {
  const state = {ids:rows.map(r => r.id).join(",")}
  for (const k of ["diff","compact"]) if (params[k] === "1") state[k] = "1"
  for (const r of rows) {
    const key = "edition-"+r.id
    if (editions(r).some(v => v.label === params[key])) state[key] = params[key]
  }
  return state
}

export const permalink = (rows, params) => link("compare", viewState(rows, params))

export function rowState(values, params) {
  const different = new Set(values).size > 1
  const empty = values.every(v => v === null)
  return {different,hidden:(params.diff === "1" && !different) || (params.compact === "1" && empty)}
}

export function matrixFile(headers, records, format) {
  if (format === "csv") {
    return asCSV(records.map(row => Object.fromEntries(headers.map((k,i) => [k,row[i]]))), headers)
  }
  const escape = value => String(value).replaceAll("&","&amp;").replaceAll("<","&lt;")
    .replaceAll(">", "&gt;").replace(/[\\|`*_\[\]]/g, "\\$&").replace(/\r?\n/g,"<br>")
  const line = row => "| " + row.map(escape).join(" | ") + " |"
  return [line(headers), line(headers.map(() => "---")), ...records.map(line)].join("\n")+"\n"
}
