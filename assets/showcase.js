/* ============================================================
   showcase.js — shared behavior for the dev project pages
   Launch gate, animated field, scroll reveal/progress, section
   nav active-state, count-up stats, spot mouse-follow, theme.
   Page-specific demos live inline in each page.
   ============================================================ */
(function(){
"use strict";
window.$=function(id){return document.getElementById(id)};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ---- theme (shared with the courses via the same key) ---- */
var root=document.documentElement;
try{var t=localStorage.getItem("dev:theme");if(t)root.dataset.theme=JSON.parse(t)}catch(e){}
document.addEventListener("click",function(e){
  var b=e.target.closest(".themeb");if(!b)return;
  var cur=root.dataset.theme||(matchMedia("(prefers-color-scheme: light)").matches?"light":"dark");
  var next=cur==="light"?"dark":"light";root.dataset.theme=next;
  try{localStorage.setItem("dev:theme",JSON.stringify(next))}catch(e){}
});

/* ---- launch gate: auto-advancing phases, then open ---- */
function initGate(phases){
  var gate=$("gate");if(!gate)return afterGate();
  var bar=$("gateBar"),ph=$("gatePhase"),skip=document.querySelector(".gatebox .skip");
  var done=false,i=0,timer=null;
  function close(){if(done)return;done=true;if(timer)clearInterval(timer);gate.classList.add("done");gate.setAttribute("aria-hidden","true");afterGate()}
  if(skip)skip.addEventListener("click",close);
  document.addEventListener("keydown",function(e){if(e.key==="Escape")close()});
  if(reduce){ph.textContent=phases[phases.length-1];bar.style.width="100%";setTimeout(close,300);return}
  timer=setInterval(function(){
    ph.textContent=phases[i];bar.style.width=((i+1)/phases.length*100)+"%";i++;
    if(i>=phases.length){clearInterval(timer);setTimeout(close,420)}
  },460);
}

/* ---- after the gate: reveal, nav, count-up ---- */
function afterGate(){
  // scroll reveal
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target)}})},{threshold:.12});
  document.querySelectorAll(".reveal").forEach(function(el){io.observe(el)});
  // count-up stats when hero is seen
  document.querySelectorAll("[data-count]").forEach(function(el){
    var io2=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){countUp(el);io2.unobserve(el)}})},{threshold:.5});
    io2.observe(el);
  });
  // section nav active-state
  var links=[].slice.call(document.querySelectorAll(".navp a[href^='#']"));
  var secs=links.map(function(a){return document.getElementById(a.getAttribute("href").slice(1))}).filter(Boolean);
  if(secs.length){
    var sio=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){
      links.forEach(function(a){a.classList.toggle("on",a.getAttribute("href")==="#"+en.target.id)})}})},{rootMargin:"-45% 0px -50% 0px"});
    secs.forEach(function(s){sio.observe(s)});
  }
}
function countUp(el){
  var to=parseFloat(el.dataset.count),dec=(el.dataset.count.split(".")[1]||"").length,pre=el.dataset.pre||"",suf=el.dataset.suf||"";
  if(reduce){el.textContent=pre+to+suf;return}
  var t0=performance.now(),dur=900;
  (function f(t){var p=Math.min((t-t0)/dur,1);var v=(to*p).toFixed(dec);el.textContent=pre+v+suf;if(p<1)requestAnimationFrame(f)})(t0);
}

/* ---- scroll progress bar ---- */
var prog=document.querySelector(".progress");
if(prog)addEventListener("scroll",function(){
  var h=document.documentElement,max=h.scrollHeight-h.clientHeight;
  prog.style.width=(max>0?(h.scrollTop/max*100):0)+"%";
},{passive:true});

/* ---- spot mouse-follow highlight ---- */
document.querySelectorAll(".spot").forEach(function(s){
  s.addEventListener("pointermove",function(e){var r=s.getBoundingClientRect();s.style.setProperty("--mx",(e.clientX-r.left)+"px");s.style.setProperty("--my",(e.clientY-r.top)+"px")});
});

/* ---- animated field: a calm drifting node-grid in the page accent ----
   Reads --accent from the computed style so each page's field matches. */
function initField(){
  var cv=$("field");if(!cv||reduce)return;
  var ctx=cv.getContext("2d"),W,H,DPR=Math.min(devicePixelRatio||1,2),nodes=[];
  function accent(){return getComputedStyle(root).getPropertyValue("--accent").trim()||"#f0a92b"}
  function resize(){W=cv.width=innerWidth*DPR;H=cv.height=innerHeight*DPR;cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";
    var n=Math.min(64,Math.round(innerWidth*innerHeight/26000));nodes=[];
    for(var i=0;i<n;i++)nodes.push({x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.14*DPR,vy:(Math.random()-.5)*.14*DPR});}
  resize();addEventListener("resize",resize,{passive:true});
  var raf=null;
  function frame(){
    ctx.clearRect(0,0,W,H);var a=accent();
    for(var i=0;i<nodes.length;i++){var p=nodes[i];p.x+=p.vx;p.y+=p.vy;
      if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1;
      for(var j=i+1;j<nodes.length;j++){var q=nodes[j],dx=p.x-q.x,dy=p.y-q.y,d=dx*dx+dy*dy,md=(150*DPR)*(150*DPR);
        if(d<md){ctx.globalAlpha=(1-d/md)*.16;ctx.strokeStyle=a;ctx.lineWidth=1*DPR;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke()}}
      ctx.globalAlpha=.5;ctx.fillStyle=a;ctx.beginPath();ctx.arc(p.x,p.y,1.3*DPR,0,7);ctx.fill();
    }
    ctx.globalAlpha=1;raf=requestAnimationFrame(frame);
  }
  raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf)raf=requestAnimationFrame(frame)});
}

/* ---- log helper for page demos ---- */
window.logger=function(el){return{clear:function(){el.innerHTML=""},line:function(t,c){var d=document.createElement("div");if(c)d.className=c;d.textContent=t;el.appendChild(d);el.scrollTop=el.scrollHeight}}};
window.sleep=function(ms){return new Promise(function(r){setTimeout(r,reduce?Math.min(ms,50):ms)})};

/* ---- boot: page calls DEVSHOW.start([...phases]) ---- */
window.DEVSHOW={start:function(phases){initField();initGate(phases||["Ready","Loading","Open"])}};
})();
