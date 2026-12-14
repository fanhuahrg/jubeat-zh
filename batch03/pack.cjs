const fs=require('fs'),assert=require('assert'),path=require('path')
let h=fs.readFileSync('jubeat-live-50.html','utf8')
const get=n=>JSON.parse(h.match(new RegExp('const '+n+'=(.*);'))[1])
let d=get('draft'),p=get('pics'),e=get('example'),rows=[]
for(let {k,id,zh,orig} of require('./data.json')){
let a='ja'+id,b='cn'+id
d[k]=zh.replaceAll('|','')
p[a]='data:image/png;base64,'+orig
p[b]='data:image/png;base64,'+fs.readFileSync('batch03/zh/'+k).toString('base64')
rows.push([k,null,'','',[['原版样图',a]],[['内置汉化',b]]])
}
e.rows=rows.concat(e.rows)
assert.equal(new Set(e.rows.map(r=>r[0])).size,85)
e.sources=[['原版样图','内置 85 张',85],['内置汉化','本批 35 张和此前 50 张',85]]
for(let [k,,,,a,b] of e.rows){
let [ja,cn]=[a,b].map(v=>Buffer.from(p[v[0][1]].split(',')[1],'base64'))
assert(ja.subarray(16,24).equals(cn.subarray(16,24)),k)
assert(!ja.equals(cn),k)
assert(/^av(by)?\/[\w]+\/[\w]+\.png$/.test(k))
let f='batch03/all/'+k
fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,cn)
}
for(let [n,v] of Object.entries({draft:d,pics:p,example:e}))h=h.replace(new RegExp('const '+n+'=.*;'),()=> 'const '+n+'='+JSON.stringify(v)+';')
h=h.replace('新增 30 张','新增 35 张')
new Function(h.split('<script>')[1].split('</script>')[0])
fs.writeFileSync('jubeat-live-85.html',h)
console.log(e.rows.length)
