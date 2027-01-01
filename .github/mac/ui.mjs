// Exercise the packaged renderer in an isolated test profile on the Mac runner.
import {spawn} from 'node:child_process'
import {mkdirSync,readFileSync,writeFileSync} from 'node:fs'
import path from 'node:path'
import {setTimeout as sleep} from 'node:timers/promises'
import assert from 'node:assert/strict'
const dir=path.resolve("test-profile")
mkdirSync(dir,{recursive:true})
const app=spawn(path.join(process.argv[2],'Contents/MacOS/GPT2-Workshop'),['--remote-debugging-port=9227','--remote-debugging-address=127.0.0.1'],{env:{...process.env,GPT2_DATA:dir,GPT2_PICK:dir},stdio:'inherit'})
let ws
const timer=setTimeout(()=>{app.kill();process.exit(1)},135000)
try {
 let url
 for(let i=0;i<100&&!url;i++){
   if(app.exitCode!==null)throw Error('App exited '+app.exitCode)
   await sleep(350)
   try{
    const list=await (await fetch('http://127.0.0.1:9227/json/list')).json()
    url=list.find(x=>x.type==='page' && x.url.includes('index.html'))?.webSocketDebuggerUrl
   }catch{}
 }
 assert(url,'No Electron renderer')
 ws=new WebSocket(url)
 await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject})
 let id=0
 const pending=new Map()
 ws.onmessage=e=>{
   const obj=JSON.parse(e.data)
   if (pending.has(obj.id)){pending.get(obj.id)(obj);pending.delete(obj.id)}
 }
 async function call(method,params={}){
   ++id
   const done=new Promise(res=>pending.set(id,res))
   ws.send(JSON.stringify({id,method,params}))
   const obj=await done
   if(obj.error)throw Error(JSON.stringify(obj.error))
   return obj.result
 }
 async function js(expression){
   const x=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})
   if(x.exceptionDetails)throw Error(JSON.stringify(x.exceptionDetails).slice(0,700))
   return x.result.value
 }
 async function until(expr){
   for(let i=0;i<90;i++){if(await js(expr))return;await sleep(300)}
   throw Error('Timeout: '+expr+' '+await js("document.body.innerText.slice(0,450)"))
 }
 async function shot(name){
  await sleep(900)
  const r=await call("Page.captureScreenshot",{format:"png"})
  writeFileSync('screen-'+name+'.png',Buffer.from(r.data,'base64'))
 }
 await until("window.__t?.L?.length===32")
 await until("document.querySelector('#tour.on #tskip')?.offsetWidth>0")
 await shot('tour')
 const point=await js("(()=>{const r=document.querySelector('#tskip').getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2}})()")
 for(const type of ['mousePressed','mouseReleased']){
   await call('Input.dispatchMouseEvent',{type,...point,button:'left',clickCount:1})
 }
 await until("document.querySelector('#tour').hidden && __t.S.toured")
 await js("__t.S.sound=false; true")
 console.log('First-run guide dismissed via mouse')
 await shot('start')
 await js("act.click(); document.getElementById('fill').click(); true")
 await until("!document.querySelector('#state').textContent.includes('启动')")
 if(await js("document.querySelector('#state').innerText.includes('出错')"))throw Error("engine initialization failed")
 await js("__t.go();true")
 await until("__t.S.done.includes(0) && __t.stage==='quiz'")
 assert(await js("document.querySelector('#tour').hidden"))
 await shot('quiz')
 await js("document.querySelectorAll('.op')[__t.L[0].quiz[2]].click();true")
 await until("__t.S.quiz.includes(0)")
 const saved=()=>JSON.parse(readFileSync(path.join(dir,'progress.json'))).quiz.includes(0)
 for(let i=0;i<50&&!saved();i++)await sleep(200)
 assert(saved(),'Quiz progress was not persisted within ten seconds')
 await js("document.getElementById('paper').click();true")
 await until("document.querySelector('#paperd[open] #pg')?.innerText.length>30")
 await shot("reader")
 await js("document.getElementById('pclose').click();document.querySelector('[data-m=hard]').click();document.querySelector('#hmake').click();true")
 await until("document.querySelector('#hinfo')?.innerText.includes('python3.13')")
 await shot("hard")
 console.log('Mac UI, Python runner, quiz, persistence, reader and hard mode passed')
} finally {
 clearTimeout(timer)
 ws?.close()
 app.kill()
}
