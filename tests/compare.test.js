import test from "node:test"
import assert from "node:assert/strict"
import {editions, permalink, rowState, matrixFile} from "../web/compare.js"
const a = {id:"a",details:{variants:[{platforms:["macOS","Linux"],engine:"Blink",javascript:"V8"},{platforms:["iOS"]}]}}
const b = {id:"b",details:{}}

test("comparison links retain only the selected products, editions and toggles", () => {
  const options = editions(a)
  assert.equal(options[2].label,"iOS · Unknown engine · Unknown runtime")
  const state = {q:"private",diff:"1",compact:"0","edition-a":options[1].label,"edition-b":"unknown"}
  const url = permalink([b,a],state)
  assert.equal(new URLSearchParams(url.split("?")[1]).get("edition-a"),options[1].label)
  assert.equal(permalink([b],state),"#compare?ids=b&diff=1")
  assert.ok(!url.includes("private"))
})

test("differences distinguish a gap from a value and compact mode hides only empty rows", () => {
  assert.deepEqual(rowState([null,null],{compact:"1"}),{different:false,hidden:true})
  assert.equal(rowState(["Blink","Blink"],{diff:"1"}).hidden,true)
  assert.equal(rowState([null,"Blink"],{diff:"1",compact:"1"}).hidden,false)
  assert.equal(rowState(["A","B","A"],{}).different,true)
})

test("matrix exports protect spreadsheet formulas, Markdown pipes and inline markup", () => {
  const headers = ["Field","Browser"]
  const data = [["Label",'=SUM(1,2)'],["Code","x|y\n<script>"]]
  assert.ok(matrixFile(headers,data,"csv").includes("'=SUM(1,2)"))
  assert.ok(matrixFile(headers,data,"md").includes("x\\|y<br>&lt;script&gt;"))
})
