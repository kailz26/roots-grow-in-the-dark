# -*- coding: utf-8 -*-
"""Map prototype v5: wider spread, camera centres on the open seed, SEARCH box
(jump to any guide), CALM mode toggle (+ respects prefers-reduced-motion).
Builds on v4 (gold icons, latch interaction, grow-roots, labels)."""
import json, io, math, os, random
WEB=r"D:\11.WEBSITES\ROOTS GROW IN THE DARK\PART3\CURIOSITY\WEBSITE"
man=json.load(io.open(os.path.join(WEB,"docs-manifest.json"),encoding="utf-8"))
try:
    ALIASES=json.load(io.open(os.path.join(WEB,"aliases.json"),encoding="utf-8"))
except Exception:
    ALIASES={}
COLORS={"health":"#e3c98a","money":"#ecc24d","work":"#d99640","law":"#cdb37a",
 "housing":"#d68a49","family":"#e6c27f","government":"#c9b98a","civic":"#d7b25f",
 "environment":"#b6b45a","technology":"#cbb06a","safety":"#d97a45",
 "community":"#e8b45a","thinking":"#c9c07a"}
ICONFILE={"health":"HEALTH","money":"MONEY","work":"WORK","law":"LAW","housing":"HOME",
 "family":"FAMILY","government":"GOVERNMENT","civic":"SPEECH","environment":"ENVIRONMENT",
 "technology":"TECHNOLOGY","safety":"SHEILD","community":"COMMUNITY","thinking":"THINKING"}
clusters=man["clusters"]; docs=man["docs"]; counts={}
for d in docs: counts[d["cluster"]]=counts.get(d["cluster"],0)+1
def fib(n,r):
    p=[];ga=math.pi*(3-math.sqrt(5))
    for i in range(n):
        y=1-(i/float(n-1))*2;rad=math.sqrt(max(0,1-y*y));th=ga*i
        p.append((math.cos(th)*rad*r,y*r*0.8,math.sin(th)*rad*r))
    return p
cl=sorted(clusters,key=lambda k:clusters[k]["order"]);hub=dict(zip(cl,fib(len(cl),430)))
nodes=[];links=[];idx={}
for k in cl:
    x,y,z=hub[k];idx[k]=len(nodes)
    nodes.append({"id":"c:"+k,"label":clusters[k]["label"],"cluster":k,"clusterLabel":clusters[k]["label"],
      "color":COLORS[k],"icon":k,"hub":1,"size":9+math.sqrt(counts.get(k,1))*2.4,"x":x,"y":y,"z":z,"count":counts.get(k,0)})
random.seed(11)
for d in docs:
    k=d["cluster"];hx,hy,hz=hub[k];sp=44+math.sqrt(counts.get(k,1))*11
    links.append({"s":idx[k],"t":len(nodes),"b1":random.uniform(-1,1),"b2":random.uniform(-1,1)})
    nodes.append({"id":"d:"+d["slug"],"label":d["title"],"cluster":k,"clusterLabel":clusters[k]["label"],
      "color":COLORS[k],"hub":0,"size":3.0,"x":hx+random.gauss(0,sp),"y":hy+random.gauss(0,sp*0.8),"z":hz+random.gauss(0,sp),
      "slug":d["slug"],"desc":d.get("desc",""),"aka":ALIASES.get(d["slug"],"")})
DATA=json.dumps({"nodes":nodes,"links":links},ensure_ascii=False)
ICONJS=json.dumps(ICONFILE)

HTML=r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>System Maps - Roots Grow in the Dark</title><meta name="theme-color" content="#080605"><link rel="manifest" href="manifest.json">
<style>
 html,body{margin:0;height:100%;background:#080605;overflow:hidden;font-family:system-ui,Segoe UI,Roboto,sans-serif;color:#ece2d4;}
 #c{display:block;position:fixed;inset:0;cursor:grab;} #c.drag{cursor:grabbing;}
 .panel{position:fixed;z-index:10;background:rgba(18,13,9,.78);backdrop-filter:blur(9px);border:1px solid rgba(150,120,80,.28);border-radius:12px;padding:14px 16px;}
 #title{position:fixed;top:14px;left:14px;z-index:12;display:flex;align-items:center;gap:12px;}
 #title .eyebrow{font-size:.62rem;letter-spacing:.24em;text-transform:uppercase;color:#d0a860;margin-bottom:.35rem;}
 #title h1{font-size:1rem;margin:0 0 .25rem;font-weight:700;} #title p{margin:.3rem 0 0;font-size:.78rem;line-height:1.5;color:#b6a992;}
 #topr{position:fixed;top:16px;right:16px;display:flex;flex-direction:column;gap:8px;align-items:flex-end;z-index:12;}
 #search{background:rgba(18,13,9,.85);border:1px solid rgba(150,120,80,.4);border-radius:10px;padding:9px 13px;color:#f0e7d6;font-size:.85rem;width:230px;}
 #search::placeholder{color:#9c9081;} #search:focus{outline:2px solid #d0a860;}
 #results{display:none;background:rgba(14,10,7,.96);border:1px solid rgba(150,120,80,.4);border-radius:10px;overflow:hidden;width:256px;}
 #results div{padding:8px 12px;font-size:.8rem;cursor:pointer;border-bottom:1px solid rgba(150,120,80,.14);}
 #results div:hover{background:rgba(210,168,90,.16);} #results .cl{font-size:.64rem;color:#c99a5a;}
 #calm{background:rgba(18,13,9,.85);border:1px solid rgba(150,120,80,.4);border-radius:20px;padding:7px 14px;color:#d0a860;font-size:.74rem;cursor:pointer;letter-spacing:.04em;}
 #calm.on{background:#d0a860;color:#120d09;font-weight:600;}
 #hint{position:fixed;bottom:16px;left:16px;z-index:10;font-size:.7rem;color:#8a8072;line-height:1.6;}
 #tip{position:fixed;z-index:20;pointer-events:none;opacity:0;transition:opacity .1s;background:#120d09;border:1px solid rgba(210,168,90,.45);border-radius:8px;padding:6px 10px;font-size:.8rem;max-width:280px;transform:translate(-50%,-140%);box-shadow:0 6px 24px rgba(0,0,0,.6);}
 #tip b{display:block;font-size:.85rem;margin-bottom:2px;} #tip span{font-size:.66rem;color:#e0b56a;}
 #info{bottom:16px;right:16px;max-width:min(80vw,340px);display:none;}
 #info b{display:block;font-size:.9rem;margin-bottom:.3rem;} #info .cl{font-size:.64rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:.4rem;color:#e0b56a;}
 #info p{margin:.2rem 0 .6rem;font-size:.78rem;line-height:1.5;color:#b3a892;}
 #info .go{display:inline-block;font-size:.74rem;color:#120d09;background:#e0b56a;border-radius:6px;padding:.35rem .7rem;font-weight:600;cursor:pointer;}
 #info .note{display:block;margin-top:.5rem;font-size:.66rem;color:#8a7f6e;font-style:italic;}
 #info .x{position:absolute;top:8px;right:11px;cursor:pointer;color:#9c9081;font-size:1rem;}

 .backlink{font-size:.78rem;color:#e7c987;text-decoration:none;background:rgba(18,13,9,.72);border:1px solid rgba(150,120,80,.4);border-radius:20px;padding:6px 13px;}.wm{font-family:Georgia,serif;font-size:.7rem;letter-spacing:.22em;text-transform:uppercase;color:#c9a15f;}
 .backlink:hover{text-decoration:underline;}
 #listBtn{background:rgba(18,13,9,.85);border:1px solid rgba(150,120,80,.4);border-radius:20px;padding:7px 14px;color:#d0a860;font-size:.74rem;cursor:pointer;}
 #overlay{display:none;position:fixed;inset:0;z-index:40;background:rgba(8,6,5,.98);overflow-y:auto;-webkit-overflow-scrolling:touch;}
 #ovhead{position:sticky;top:0;background:rgba(8,6,5,.99);padding:14px 16px;display:flex;gap:10px;align-items:center;border-bottom:1px solid rgba(150,120,80,.25);}
 #ovsearch{flex:1;background:rgba(255,255,255,.05);border:1px solid rgba(150,120,80,.4);border-radius:10px;padding:12px 14px;color:#f0e7d6;font-size:1rem;}
 #ovsearch:focus{outline:2px solid #d0a860;}
 #ovclose{background:none;border:none;color:#d0a860;font-size:1.7rem;cursor:pointer;padding:0 8px;line-height:1;}
 #ovbody{max-width:720px;margin:0 auto;padding:8px 16px 70px;}
 #ovbody section{margin:6px 0 14px;}
 #ovbody h3{color:#d0a860;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;margin:20px 0 4px;border-bottom:1px solid rgba(150,120,80,.18);padding-bottom:6px;}
 #ovbody h3 em{color:#8a7f6e;font-style:normal;}
 #ovbody a{display:block;color:#e9dcc4;text-decoration:none;padding:11px 10px;border-radius:8px;font-size:.95rem;border-bottom:1px solid rgba(150,120,80,.06);}
 #ovbody a:active,#ovbody a:hover{background:rgba(210,168,90,.14);color:#fff;}
 @media (max-width:640px){
  #title{gap:8px;top:12px;left:12px;}
  #topr{left:10px;right:10px;flex-direction:row;flex-wrap:wrap;justify-content:flex-end;gap:6px;}
  #search{width:100%;order:3;}#hint{display:none;}
 }
</style></head><body>
<canvas id="c"></canvas>
<div id="title"><a class="backlink" href="index.html">&#8592; Home</a><a class="backlink" href="library.html">Library</a><span class="wm" id="wm">The Root Map</span></div>
<div id="topr"><input id="search" type="text" placeholder="Find a guide..." autocomplete="off"><div id="results"></div><button id="calm">Calm mode</button><button id="listBtn">&#9776; List of guides</button></div>
<div id="hint">tap a seed to open &middot; drag to rotate &middot; pinch or scroll to zoom &middot; esc to release<br><a href="system-maps-classic.html" style="color:#9c9081;text-decoration:underline;">classic map view</a></div>
<div class="panel" id="info"><span class="x" id="infox">&times;</span><div class="cl" id="infocl"></div><b id="infot"></b><p id="infod"></p><a class="go" id="infogo" href="#">Open this guide</a></div>
<div id="overlay"><div id="ovhead"><input id="ovsearch" type="text" placeholder="Search all guides..." autocomplete="off"><button id="ovclose" aria-label="Close list">&times;</button></div><div id="ovbody"></div></div><div id="tip"></div>
<script>
const DATA=__DATA__, ICON=__ICON__;
const cv=document.getElementById('c'),ctx=cv.getContext('2d');let W,H,DPR;
function resize(){DPR=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*DPR;cv.height=H*DPR;cv.style.width=W+'px';cv.style.height=H+'px';ctx.setTransform(DPR,0,0,DPR,0,0);}
addEventListener('resize',resize);resize();
const N=DATA.nodes,L=DATA.links;let BASE=0.0015;
let angY=0.4,angX=-0.3,dist=1040,autoY=BASE,focus=null,growT=0,dragging=false,lastX=0,lastY=0,mx=-1,my=-1,litN=new Set(),litL=[],calm=false,hover=null,downX=0,downY=0,moved=false;let labelRects=[];
const camT={x:0,y:0,z:0};
const proj=new Array(N.length),linksOf=N.map(()=>[]);
L.forEach((l,i)=>{linksOf[l.s].push(i);linksOf[l.t].push(i);});
const ONLY=(new URLSearchParams(location.search).get('cluster')||'').toLowerCase()||null;
const IMG={};for(const k in ICON){const im=new Image();im.src='images/map-icons/'+k+'.png';IMG[k]=im;}
if(matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){calm=true;}
function hexA(h,a){const n=parseInt(h.slice(1),16);return`rgba(${(n>>16)&255},${(n>>8)&255},${n&255},${a})`;}
function rot(p){let cy=Math.cos(angY),sy=Math.sin(angY),cx=Math.cos(angX),sx=Math.sin(angX);let x=p.x*cy-p.z*sy,z=p.x*sy+p.z*cy,y=p.y,y2=y*cx-z*sx,z2=y*sx+z*cx;return{x,y:y2,z:z2};}
function prj(r){const f=dist/(dist+r.z);return{x:W/2+r.x*f,y:H/2+r.y*f,f,z:r.z};}
function cps(l,a,b){const dx=b.x-a.x,dy=b.y-a.y,len=Math.hypot(dx,dy)||1,px=-dy/len,py=dx/len;
 return[a.x+dx*0.33+px*len*0.16*l.b1,a.y+dy*0.33+py*len*0.16*l.b1,a.x+dx*0.66+px*len*0.16*l.b2,a.y+dy*0.66+py*len*0.16*l.b2];}
function growRoot(li,frac,col){const l=L[li],a=proj[l.s],b=proj[l.t],c=cps(l,a,b);let prev=null;ctx.lineCap='round';ctx.strokeStyle=col;
 for(let i=0;i<=18;i++){const t=i/18;if(t>frac)break;const u=1-t;
  const x=u*u*u*a.x+3*u*u*t*c[0]+3*u*t*t*c[2]+t*t*t*b.x,y=u*u*u*a.y+3*u*u*t*c[1]+3*u*t*t*c[3]+t*t*t*b.y;
  if(prev){ctx.lineWidth=u*3.0+0.6;ctx.beginPath();ctx.moveTo(prev.x,prev.y);ctx.lineTo(x,y);ctx.stroke();}prev={x,y};}}
function drawImg(k,x,y,r,a){const im=IMG[k];if(!im||!im.complete||!im.naturalWidth)return;ctx.save();ctx.globalAlpha=Math.max(0,Math.min(1,a));ctx.globalCompositeOperation='lighten';ctx.drawImage(im,x-r,y-r,2*r,2*r);ctx.restore();}
function setFocus(i){if(i===focus)return;focus=i;growT=calm?1:0;
 if(i!==null){litL=linksOf[i];litN=new Set([i]);for(const li of litL){litN.add(L[li].s);litN.add(L[li].t);}}else{litL=[];litN=new Set();}}
function frame(){
 const tgt=(focus!==null||calm)?0:(hover!==null?BASE*0.12:BASE);autoY+=(tgt-autoY)*0.12;angY+=autoY;
 ctx.clearRect(0,0,W,H);labelRects=[];
 const t=focus!==null?N[focus]:{x:0,y:0,z:0};camT.x+=(t.x-camT.x)*0.08;camT.y+=(t.y-camT.y)*0.08;camT.z+=(t.z-camT.z)*0.08;
 let bg=ctx.createRadialGradient(W/2,H*0.5,30,W/2,H*0.55,Math.max(W,H)*0.8);
 bg.addColorStop(0,'rgba(46,32,20,0.38)');bg.addColorStop(0.55,'rgba(20,14,9,0.20)');bg.addColorStop(1,'rgba(8,6,5,0)');
 ctx.fillStyle=bg;ctx.fillRect(0,0,W,H);
 let em=ctx.createRadialGradient(W/2,H*1.02,20,W/2,H*1.02,H*0.6);em.addColorStop(0,'rgba(120,60,25,0.13)');em.addColorStop(1,'rgba(120,60,25,0)');
 ctx.fillStyle=em;ctx.fillRect(0,0,W,H);
 for(let i=0;i<N.length;i++)proj[i]=prj(rot({x:N[i].x-camT.x,y:N[i].y-camT.y,z:N[i].z-camT.z}));
 const foc=focus; if(foc!==null&&!calm)growT=Math.min(1,growT+0.09);
 if(foc===null){for(const l of L){if(ONLY&&N[l.t].cluster!==ONLY)continue;const a=proj[l.s],b=proj[l.t],c=cps(l,a,b);const dep=(a.z+b.z)/2,al=Math.max(0.02,0.09-(dep+300)/3400);ctx.lineWidth=1;ctx.strokeStyle=`rgba(176,140,88,${al})`;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.bezierCurveTo(c[0],c[1],c[2],c[3],b.x,b.y);ctx.stroke();}}
 else{for(const l of L){if(ONLY&&N[l.t].cluster!==ONLY)continue;const a=proj[l.s],b=proj[l.t],c=cps(l,a,b);ctx.lineWidth=1;ctx.strokeStyle='rgba(150,120,80,0.03)';ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.bezierCurveTo(c[0],c[1],c[2],c[3],b.x,b.y);ctx.stroke();}
   for(const li of litL) growRoot(li,growT,'rgba(255,224,150,0.85)');}
 const ord=[...proj.keys()].sort((i,j)=>proj[j].z-proj[i].z);
 for(const i of ord){if(ONLY&&N[i].cluster!==ONLY)continue;
   const n=N[i],p=proj[i],depth=(p.z+430)/860,fog=Math.max(0.16,Math.min(1,1-depth*0.68));
   const lit=foc===null?true:litN.has(i),dim=foc!==null&&!lit,isFoc=i===foc;
   const a=fog*(dim?0.10:1);let rad=n.size*p.f*(n.hub?1.15:1);if(isFoc)rad*=1.7;
   const core=isFoc?'#fff0c0':n.color,gr=rad*(n.hub?3.4:3)*(isFoc?1.25:1);
   const g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,gr);
   g.addColorStop(0,hexA(core,0.85*a));g.addColorStop(0.4,hexA(core,0.34*a));g.addColorStop(1,hexA(core,0));
   ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,gr,0,7);ctx.fill();
   if(n.hub){const ir=rad*3.0;if(ir>10)drawImg(n.icon,p.x,p.y,ir,(isFoc?1:0.9)*a);else{ctx.fillStyle=hexA(core,a);ctx.beginPath();ctx.arc(p.x,p.y,rad,0,7);ctx.fill();}}
   else{ctx.fillStyle=hexA(core,a);ctx.beginPath();ctx.arc(p.x,p.y,rad,0,7);ctx.fill();ctx.fillStyle=hexA('#fff7ea',0.6*a);ctx.beginPath();ctx.arc(p.x,p.y,rad*0.42,0,7);ctx.fill();}
   if(isFoc){ctx.strokeStyle=hexA('#fff7ea',0.85);ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(p.x,p.y,rad+5,0,7);ctx.stroke();}
   if(n.hub){ctx.font='600 '+(11.5*Math.max(0.72,p.f))+'px system-ui';ctx.textAlign='center';ctx.fillStyle=hexA('#efe6d6',Math.max(0.3,a));const ly=p.y+rad*3.2+4;ctx.fillText(n.label,p.x,ly);const lw=ctx.measureText(n.label).width;labelRects.push({x:p.x-lw/2-5,y:ly-13,w:lw+10,h:19,i});}
 }
 if(foc!==null&&N[foc].hub){
   const placed=[];let cnt=0;ctx.textAlign='left';ctx.font='500 11px system-ui';
   const docsLit=[...litN].filter(i=>!N[i].hub).sort((i,j)=>proj[j].f-proj[i].f);
   for(const i of docsLit){if(cnt>80)break;const p=proj[i];let t=N[i].label;if(t.length>34)t=t.slice(0,33)+'…';
     const w=ctx.measureText(t).width,rx=p.x+8,ry=p.y-6,rw=w+8,rh=15;let ok=true;
     for(const r of placed){if(rx<r.x+r.w&&rx+rw>r.x&&ry<r.y+r.h&&ry+rh>r.y){ok=false;break;}}
     if(!ok)continue;placed.push({x:rx,y:ry,w:rw,h:rh});labelRects.push({x:rx,y:ry,w:rw,h:rh,i});cnt++;
     ctx.fillStyle='rgba(12,9,6,0.7)';ctx.fillRect(rx,ry,rw,rh);ctx.fillStyle='#e9dcc4';ctx.fillText(t,rx+4,ry+11);}
 } else if(foc!==null){const p=proj[foc],t=N[foc].label;ctx.textAlign='center';ctx.font='600 13px system-ui';
   const w=ctx.measureText(t).width,yy=p.y-N[foc].size*proj[foc].f*1.7-24;
   ctx.fillStyle='rgba(12,9,6,0.8)';ctx.fillRect(p.x-w/2-6,yy,w+12,19);ctx.fillStyle='#f2e7cf';ctx.fillText(t,p.x,yy+14);labelRects.push({x:p.x-w/2-6,y:yy,w:w+12,h:19,i:foc});}
 if(hover!==null&&hover!==focus){const p=proj[hover];if(p){const n=N[hover];const rr=n.size*p.f*(n.hub?1.15:1)+5;ctx.strokeStyle='rgba(255,242,205,0.75)';ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(p.x,p.y,rr,0,7);ctx.stroke();}}
 requestAnimationFrame(frame);
}
function hit(cx,cy){let best=null,bd=1e9;for(let i=0;i<N.length;i++){const p=proj[i];if(!p)continue;if(ONLY&&N[i].cluster!==ONLY)continue;
  const sel=N[i].hub||focus===null||litN.has(i);if(!sel)continue;
  const rad=N[i].size*p.f*3+7,d=Math.hypot(cx-p.x,cy-p.y);if(d<rad&&d<bd){bd=d;best=i;}}
 if(best!==null)return best;
 for(let k=labelRects.length-1;k>=0;k--){const r=labelRects[k];if(cx>=r.x&&cx<=r.x+r.w&&cy>=r.y&&cy<=r.y+r.h)return r.i;}
 return best;}
function showInfo(i){const n=N[i],el=document.getElementById('info');el.style.display='block';
 document.getElementById('infocl').textContent=n.hub?'Topic':n.clusterLabel;document.getElementById('infot').textContent=n.label;const _go=document.getElementById('infogo');if(n.hub){document.getElementById('infod').textContent=n.count+' guides in this topic. Open the map for just this one.';_go.textContent='Open this topic on its own →';_go.href='system-maps.html?cluster='+n.cluster;}else{document.getElementById('infod').textContent=n.desc||'';_go.textContent='Open this guide';_go.href='doc.html?d='+n.slug;}}
cv.addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY;
 if(dragging){if(Math.abs(e.clientX-downX)+Math.abs(e.clientY-downY)>4)moved=true;angY+=(e.clientX-lastX)*0.005;angX+=(e.clientY-lastY)*0.005;angX=Math.max(-1.2,Math.min(1.2,angX));lastX=e.clientX;lastY=e.clientY;return;}
 hover=hit(mx,my);const b=hover;
 const tip=document.getElementById('tip');
 if(b!==null){const n=N[b];tip.innerHTML='<b>'+n.label+'</b><span>'+n.clusterLabel+(n.hub?' &middot; '+n.count+' guides':'')+'</span>';tip.style.left=mx+'px';tip.style.top=my+'px';tip.style.opacity=1;cv.style.cursor='pointer';}
 else{tip.style.opacity=0;cv.style.cursor=dragging?'grabbing':'grab';}});
cv.addEventListener('mousedown',e=>{dragging=true;moved=false;downX=lastX=e.clientX;downY=lastY=e.clientY;cv.classList.add('drag');});
addEventListener('mouseup',()=>{dragging=false;cv.classList.remove('drag');});
cv.addEventListener('click',e=>{if(moved){moved=false;return;}const b=hit(e.clientX,e.clientY);
 if(b===null){setFocus(null);document.getElementById('info').style.display='none';return;}
 setFocus(b);showInfo(b);});
cv.addEventListener('wheel',e=>{e.preventDefault();dist=Math.max(320,Math.min(1800,dist+e.deltaY*0.7));},{passive:false});
addEventListener('keydown',e=>{if(e.key==='Escape'){setFocus(null);document.getElementById('info').style.display='none';document.getElementById('search').blur();}});
document.getElementById('infox').onclick=()=>document.getElementById('info').style.display='none';
// search
const sEl=document.getElementById('search'),rEl=document.getElementById('results');
sEl.addEventListener('input',()=>{const q=sEl.value.trim().toLowerCase();if(q.length<2){rEl.style.display='none';return;}
 const m=[];for(let i=0;i<N.length;i++){if((N[i].label+' '+(N[i].aka||'')).toLowerCase().includes(q)){m.push(i);if(m.length>=8)break;}}
 if(!m.length){rEl.style.display='none';return;}
 rEl.innerHTML=m.map(i=>`<div data-i="${i}">${N[i].label}<div class="cl">${N[i].clusterLabel}</div></div>`).join('');rEl.style.display='block';});
rEl.addEventListener('click',e=>{const d=e.target.closest('div[data-i]');if(!d)return;const i=+d.getAttribute('data-i');
 setFocus(i);if(!N[i].hub)showInfo(i);rEl.style.display='none';sEl.value=N[i].label;});
// calm toggle
const calmBtn=document.getElementById('calm');
function syncCalm(){calmBtn.classList.toggle('on',calm);calmBtn.textContent=calm?'Calm mode: on':'Calm mode';}
calmBtn.addEventListener('click',()=>{calm=!calm;if(calm&&focus!==null)growT=1;syncCalm();});syncCalm();
// touch
let tsx=0,tsy=0,pinch=0,pinching=false;
function tdist(t){return Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY);}
cv.addEventListener('touchstart',e=>{if(e.touches.length>=2){pinching=true;pinch=tdist(e.touches);dragging=false;}else{dragging=true;pinching=false;tsx=lastX=e.touches[0].clientX;tsy=lastY=e.touches[0].clientY;}},{passive:true});
cv.addEventListener('touchmove',e=>{if(pinching&&e.touches.length>=2){const d=tdist(e.touches);if(pinch>0)dist=Math.max(320,Math.min(1800,dist*(pinch/d)));pinch=d;return;}if(!dragging)return;const t=e.touches[0];angY+=(t.clientX-lastX)*0.005;angX+=(t.clientY-lastY)*0.005;angX=Math.max(-1.2,Math.min(1.2,angX));lastX=t.clientX;lastY=t.clientY;},{passive:true});
cv.addEventListener('touchend',e=>{if(pinching){if(e.touches.length<2)pinching=false;return;}dragging=false;const t=e.changedTouches[0];if(Math.abs(t.clientX-tsx)<8&&Math.abs(t.clientY-tsy)<8){const b=hit(t.clientX,t.clientY);if(b===null){setFocus(null);document.getElementById('info').style.display='none';}else{setFocus(b);showInfo(b);}}},{passive:true});
(function(){const groups={};N.forEach(n=>{if(!n.hub)(groups[n.cluster]=groups[n.cluster]||[]).push(n);});
 let html='';N.filter(n=>n.hub).forEach(h=>{const g=(groups[h.cluster]||[]).slice().sort((a,b)=>a.label.localeCompare(b.label));
  html+='<section><h3>'+h.clusterLabel+' <em>('+g.length+')</em></h3>'+g.map(d=>'<a href="doc.html?d='+d.slug+'" data-l="'+d.label.toLowerCase().replace(/"/g,'')+'">'+d.label+'</a>').join('')+'</section>';});
 const body=document.getElementById('ovbody');body.innerHTML=html;const ov=document.getElementById('overlay');
 document.getElementById('listBtn').addEventListener('click',()=>{ov.style.display='block';setTimeout(()=>document.getElementById('ovsearch').focus(),50);});
 document.getElementById('ovclose').addEventListener('click',()=>{ov.style.display='none';});
 document.getElementById('ovsearch').addEventListener('input',e=>{const q=e.target.value.trim().toLowerCase();
  body.querySelectorAll('section').forEach(sec=>{let any=false;sec.querySelectorAll('a').forEach(a=>{const m=!q||a.dataset.l.indexOf(q)>=0;a.style.display=m?'block':'none';if(m)any=true;});sec.style.display=any?'block':'none';});});})();
if(ONLY){const hi=N.findIndex(nn=>nn.hub&&nn.cluster===ONLY);if(hi>=0){setFocus(hi);const _wm=document.getElementById('wm');if(_wm)_wm.textContent=N[hi].clusterLabel;}}
frame();
</script><script src="safety.js"></script></body></html>"""
out=HTML.replace("__DATA__",DATA).replace("__ICON__",ICONJS)
dst=r"D:\11.WEBSITES\ROOTS GROW IN THE DARK\PART3\CURIOSITY\WEBSITE\map.html"
io.open(dst,"w",encoding="utf-8").write(out)
io.open(os.path.join(WEB,"system-maps.html"),"w",encoding="utf-8").write(out)
print("wrote map.html + system-maps.html, bytes",len(out))
