const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=path.resolve(__dirname,'..'),elements=new Map(),storage=new Map(),events={},documentEvents={};
function el(id){if(!elements.has(id))elements.set(id,{id,innerHTML:'',textContent:'',value:'',dataset:{},hidden:false,open:false,listeners:{},classList:{toggle(){return true},remove(){}},setAttribute(){},focus(){},showModal(){this.open=true},close(){this.open=false},addEventListener(k,f){this.listeners[k]=f},querySelectorAll(){return[]},click(){}});return elements.get(id)}
const document={querySelector:s=>el(s),querySelectorAll:()=>[],documentElement:el('html'),title:'',addEventListener:(k,f)=>documentEvents[k]=f,createElement:()=>el('created'),getElementById:el};
const location={hash:'#home'},window={addEventListener:(k,f)=>events[k]=f,scrollTo(){}};
const context={document,window,location,localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},URL,Blob,confirm:()=>true,matchMedia:()=>({matches:false}),setTimeout:()=>0,clearTimeout(){},console};
vm.createContext(context);vm.runInContext(fs.readFileSync(path.join(root,'assets/curriculum.js'),'utf8'),context);vm.runInContext(fs.readFileSync(path.join(root,'assets/app.js'),'utf8'),context);
const get=()=>JSON.parse(storage.get('quang-academy-unified-v1'));const navigate=r=>{location.hash='#'+r;events.hashchange();let h=el('#main').innerHTML;assert(h.length>100,r);assert(!h.includes('Không tìm thấy nội dung'),r);return h};
assert(navigate('home').includes('420'));assert(navigate('week/1').includes('W01'));assert(!navigate('day/1/1').includes('class="task checked"'));assert(navigate('day/1/3').includes('PostgreSQL 18'));
for(let i=1;i<=60;i++){navigate('week/'+i);navigate('source/'+i);for(let j=1;j<=7;j++)navigate('day/'+i+'/'+j)}
for(const r of ['weeks','days','months','quarters','projects','resources','rubric','settings','sources','guide'])navigate(r);
for(const p of window.ACADEMY.projects)navigate('project/'+p.id);
navigate('day/1/1');
const change=(data,more={})=>el('#main').listeners.change({target:{dataset:data,...more}});
const input=(data,more={})=>el('#main').listeners.input({target:{dataset:data,...more}});
change({check:'W01-D1-B'},{checked:true});assert.equal(get().entries['W01-D1-B'].status,'done');
input({note:'W01-D1-B'},{value:'test saved'});assert.equal(get().entries['W01-D1-B'].note,'test saved');
change({hours:'W01-D1-B'},{value:'1.5'});assert.equal(get().entries['W01-D1-B'].hours,1.5);
change({status:'W01-D1-B'},{value:'paused'});assert.equal(get().entries['W01-D1-B'].status,'paused');
navigate('project/M01');change({check:'M01-P1'},{checked:true});assert.equal(get().entries['M01-P1'].status,'done');
navigate('settings');change({}, {id:'start',value:'2027-01-04'});assert.equal(get().start,'2027-01-04');assert(navigate('day/1/1').includes('04/01/2027'));
const importFile=async obj=>{await el('#file').listeners.change({target:{files:[{size:100,text:async()=>JSON.stringify(obj)}],value:'x'}})};
(async()=>{
 await importFile({version:1,progress:{D009:{status:'Hoàn thành',actualHours:2,notes:'imported'}}});
 assert.equal(get().entries['W02-D3-A'].status,'done');
 assert(get().entries['W02-D3-A'].note.includes('imported'));
 await importFile({version:1,app:'Data & Algorithms Academy',completed:['w01d2e1','w01d2e2'],notes:{w01d2:'Python done'}});
 assert.equal(get().entries['W01-D2-B'].status,'done');assert(get().entries['W01-D2-B'].note.includes('Python done'));
 await importFile({dayStatus:{'W01-D1':'done'},dayNotes:{'W01-D1':'postgres ok'},dayMinutes:{'W01-D1':45}});
 assert.equal(get().entries['W01-D3-B'].status,'done');assert.equal(get().entries['W01-D3-B'].hours,.75);
 await importFile({version:1,app:'Quang Academy Unified',entries:{'FINAL-P1':{status:'done',note:'capstone'}}});
 assert.equal(get().entries['FINAL-P1'].status,'done');
 assert.equal(get().entries['M01-P1'].status,'done');
 if(process.argv[2]){await importFile(JSON.parse(fs.readFileSync(process.argv[2],'utf8')));assert.equal(get().entries['W01-D1-A'].status,'done');assert(get().entries['W01-D1-A'].note.includes('JDK'));}
 const persisted=get(); await importFile({invalid:true});assert.deepStrictEqual(get(),persisted);
 events.storage({key:'quang-academy-unified-v1',newValue:JSON.stringify(persisted)});
 assert(navigate('day/1/3').includes('postgres ok'));
 navigate('rubric');change({rubric:'0'},{value:'3'});input({rubricNote:'0'},{value:'JUnit evidence'});assert.equal(get().rubric['Java & OOP'].score,'3');
 navigate('resources');input({}, {id:'resourceFilter',value:'Effective Java'});assert(el('#resourceResults').innerHTML.includes('Effective Java'));
 navigate('weeks');input({}, {id:'weeksFilter',value:'JDBC'});assert(el('#weekResults').innerHTML.includes('JDBC'));
 el('#searchInput').listeners.input({target:{value:'interface'}});assert(el('#searchResults').innerHTML.includes('interface'));
 assert.equal(Object.keys(get().sourceBackups).length,3);
 console.log('PASS mock DOM: 60 week routes, 420 day routes, 60 source routes, 21 project routes, filters/search, note, status, hours, schedule, all 4 backup formats, invalid backup rejection, rubric and progress.');
})().catch(e=>{console.error(e);process.exitCode=1});
