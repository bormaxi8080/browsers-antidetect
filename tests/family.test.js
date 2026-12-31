import test from "node:test"
import assert from "node:assert/strict"
import {filterTree} from "../web/family.js"

const tree = {edges:[{parent:"webkit",child:"blink",families:["webkit","chromium"],kind:"fork"}],
  events:[{date:"2013-04",families:["webkit","chromium"],products:["webkit","blink"],category:"fork"},
    {date:"2018-02-27",families:["kde"],products:["falkon"],category:"rename"}]}

test("year and decade zoom retain undated branches and original date precision",()=>{
  assert.equal(filterTree(tree,{period:"201"}).events.length,2)
  const view=filterTree(tree,{period:"2013"})
  assert.equal(view.events[0].date,"2013-04")
  assert.equal(filterTree(tree,{period:"2018"}).edges.length,1)
})
test("family, product and relationship filters intersect",()=>{
  const selected=filterTree(tree,{line:"chromium",focus:"blink",relation:"fork"})
  assert.equal(selected.events.length,1)
  assert.equal(selected.edges.length,1)
  assert.equal(filterTree(tree,{line:"webkit",relation:"rename"}).events.length,0)
  assert.equal(filterTree(tree,{focus:"falkon"}).edges.length,0)
})
