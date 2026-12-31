import test from "node:test"
import assert from "node:assert/strict"
import {distribution} from "../web/world.js"

const records = [{id:"one",group:"browsers",details:{lifecycle:["Historical"],
  variants:[{engine:"Blink"},{engine:"Blink"},{engine:"WebKit"}]}},
  {id:"two",group:"automation",details:{}}]
const items = [{country:"us",basis:"Registration",product:"one"},
  {country:"us",basis:"Headquarters",product:"one"},
  {country:"ie",basis:"Regional presence",product:"one"},
  {country:"ie",basis:"Developer base",product:"two"}]

test("countries, products and engines count unique IDs",()=>{
  const m = distribution(records,items,{})
  assert.equal(m.total,2)
  assert.deepEqual([...m.countries],[["us",1],["ie",2]])
  assert.equal(m.products.get("one").evidence.length,3)
  assert.deepEqual([...m.counts],[["Blink",1],["WebKit",1]])
})
test("historical, regional and technical filters intersect",()=>{
  assert.equal(distribution(records,items,{past:"1",place:"ie",motor:"WebKit"}).products.size,1)
  assert.equal(distribution(records,items,{basis:"Headquarters",place:"ie"}).products.size,0)
  assert.equal(distribution(records,items,{kind:"automation",motor:"Blink"}).total,0)
  assert.equal(distribution(records,items,{basis:"Project origin"}).total,0)
})
