import test from "node:test"
import assert from "node:assert/strict"
import {blank,validate,legacy} from "../web/workspace.js"

const set = {name:"Engines",url:"#compare?ids=brave%2Cfirefox&diff=1"}
test("identical duplicates collapse, removed IDs survive and conflicts fail",()=>{
  const data = {...blank(),favorites:["gone","gone"],comparisons:[set,set]}
  assert.deepEqual(validate(data),{...blank(),favorites:["gone"],comparisons:[set]})
  assert.throws(()=>validate({...data,comparisons:[set,{...set,url:"#compare?ids=brave"}]}))
  assert.deepEqual(legacy(["gone","gone","bad id"],[set,{}]),validate(data))
})
test("workspace rejects unsupported schemas, unsafe links and malformed private fields",()=>{
  for(const patch of [{schema:2},{extra:true},{entries:[{}]},{favorites:["../no"]},
    {queries:[{name:"x",filters:{redirect:"unknown"}}]}, {history:[{at:-1,url:set.url}]},
    ...["javascript:alert(1)","#compare?ids=x&q=private","#compare?ids=a,b,c,d,e"].map(url=>({comparisons:[{...set,url}]}))])
    assert.throws(()=>validate({...blank(),...patch}))
})
