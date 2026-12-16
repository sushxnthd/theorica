const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync(__dirname+'/workbench.html','utf8').split('<script>')[1].split('const $=id=>')[0];
const compute=Function(src+';return compute')();
test('recovers quadratic on held out points',()=>{let r=compute({data:'0,0\n1,1\n2,4\n3,9\n4,16',candidates:'1,5,6'});assert(r.models[1].rmse<1e-10);assert.equal(r.choices[0].x,6);assert(Math.abs(r.choices[0].quadratic-36)<1e-9);assert.equal(r.choices.length,2)});
test('rejects ambiguous cases',()=>{for(let data of ['1,2\n1,3\n1,5\n2,4','1,1\n2,2\n3,3\n4,NaN'])assert.throws(()=>compute({data,candidates:'6'}))})
