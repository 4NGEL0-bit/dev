#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
BR = b64("bricolage.woff2")
JB = b64("jetbrains-mono.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>marksync, collaborative markdown</title>
<meta name="description" content="marksync is a real-time collaborative markdown editor: a shared document where every keystroke broadcasts over WebSockets, with live preview, presence and autosave.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep presence glows soft and behind the opaque editor */
@font-face{font-family:"Bricolage Grotesque";src:url(data:font/woff2;base64,__BR__) format("woff2");font-weight:200 800;font-display:swap;font-style:normal}
@font-face{font-family:"JetBrains Mono";src:url(data:font/woff2;base64,__JB__) format("woff2");font-weight:100 800;font-display:swap;font-style:normal}

:root{
  --color-void:oklch(18% 0.022 292);
  --color-panel:oklch(22% 0.024 292);
  --color-panel-2:oklch(25.5% 0.026 292);
  --color-rail:oklch(30% 0.028 292);
  --color-line:oklch(34% 0.03 292);
  --color-ink:oklch(95% 0.01 290);
  --color-ink-2:oklch(75% 0.016 291);
  --color-muted:oklch(61% 0.02 292);
  --color-violet:oklch(70% 0.16 296);
  --color-violet-2:oklch(76% 0.14 300);
  --color-teal:oklch(80% 0.12 190);
  --color-amber:oklch(82% 0.13 74);
  --color-pink:oklch(76% 0.16 350);
  --color-on-violet:oklch(18% 0.03 295);
  --color-violet-soft:oklch(70% 0.16 296 / 0.14);
  --color-code-bg:oklch(24% 0.025 292);
  --font-display:"Bricolage Grotesque",system-ui,sans-serif;
  --font-mono:"JetBrains Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;--s9:96px;
  --maxw:1300px;
}
*{box-sizing:border-box}
html,body{overflow-x:clip}
html{background:var(--color-void)}
body{margin:0;background:var(--color-void);color:var(--color-ink);
  font-family:var(--font-display);font-weight:400;font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
::selection{background:var(--color-violet);color:var(--color-on-violet)}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:var(--color-rail);border:3px solid var(--color-void)}
::-webkit-scrollbar-track{background:var(--color-void)}

#bg{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 var(--s6)}
@media(max-width:620px){.wrap{padding:0 var(--s4)}}

.topbar{position:sticky;top:0;z-index:8;background:var(--color-void);border-bottom:1px solid var(--color-line)}
.topbar .in{max-width:var(--maxw);margin:0 auto;padding:var(--s3) var(--s6);display:flex;align-items:center;gap:var(--s3)}
.brand{display:flex;align-items:center;gap:var(--s3);font-weight:600;letter-spacing:-0.02em}
.brand .d{width:22px;height:22px;background:var(--color-violet);transform:rotate(45deg);border-radius:4px}
.brand .sub{color:var(--color-muted);font-size:13px;font-weight:400}
.presence{margin-left:auto;display:flex;align-items:center;gap:var(--s3)}
.avs{display:flex}
.av{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-weight:600;
  color:var(--color-on-violet);margin-left:-8px;border:2px solid var(--color-void)}
.av.you{background:var(--color-violet)}.av.sara{background:var(--color-teal)}.av.max{background:var(--color-amber)}
.presence .n{font-family:var(--font-mono);font-size:12px;color:var(--color-muted)}
@media(max-width:560px){.brand .sub{display:none}}

.hero{padding:var(--s8) 0 var(--s5)}
.hero h1{font-size:clamp(2.3rem,5vw,3.8rem);font-weight:600;line-height:1.0;letter-spacing:-0.035em;margin:0;max-width:14ch;text-wrap:balance}
.hero p{margin:var(--s4) 0 0;max-width:52ch;color:var(--color-ink-2);font-size:1.1rem}
.hero .row{display:flex;gap:var(--s3);margin-top:var(--s5);flex-wrap:wrap;align-items:center}
.btn{font-family:var(--font-display);font-size:14.5px;font-weight:500;padding:12px 20px;cursor:pointer;
  border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);letter-spacing:-0.01em}
.btn:hover{border-color:var(--color-violet);color:var(--color-violet-2)}
.btn:focus-visible{outline:2px solid var(--color-violet);outline-offset:3px}
.btn:active{transform:translateY(1px)}
.btn:disabled{opacity:0.45;cursor:not-allowed}
.btn.primary{background:var(--color-violet);border-color:var(--color-violet);color:var(--color-on-violet);font-weight:600}
.btn.primary:hover{background:var(--color-violet-2);border-color:var(--color-violet-2);color:var(--color-on-violet)}
.hero .note{font-family:var(--font-display);font-size:13px;color:var(--color-muted)}

/* editor */
.editor{margin-top:var(--s6);background:var(--color-panel);border:1px solid var(--color-line);overflow:hidden}
.etabs{display:flex;align-items:center;gap:var(--s3);padding:var(--s2) var(--s3);border-bottom:1px solid var(--color-line);background:var(--color-panel-2)}
.tab{font-family:var(--font-mono);font-size:12.5px;padding:var(--s2) var(--s3);color:var(--color-ink);
  background:var(--color-panel);border:1px solid var(--color-line);display:flex;align-items:center;gap:var(--s2)}
.tab .dot{width:7px;height:7px;border-radius:50%;background:var(--color-violet)}
.etabs .typing{margin-left:auto;font-family:var(--font-mono);font-size:12px;color:var(--color-teal);
  display:flex;align-items:center;gap:var(--s2);opacity:0;transition:opacity .2s}
.etabs .typing.on{opacity:1}
.etabs .typing .d{width:7px;height:7px;border-radius:50%;background:var(--color-teal)}
.epane{display:grid;grid-template-columns:1fr 1fr;min-height:420px}
.src-wrap{position:relative;border-right:1px solid var(--color-line)}
.src-head,.prev-head{font-family:var(--font-mono);font-size:11px;color:var(--color-ink-2);
  padding:var(--s2) var(--s4);border-bottom:1px solid var(--color-line);background:var(--color-panel-2)}
#src{width:100%;height:calc(100% - 33px);min-height:388px;resize:none;border:0;outline:none;
  background:transparent;color:var(--color-ink-2);font-family:var(--font-mono);font-size:13.5px;line-height:1.75;
  padding:var(--s4);display:block}
#src:focus{color:var(--color-ink)}
.prev-wrap{display:flex;flex-direction:column;min-width:0}
#prev{padding:var(--s5);overflow-y:auto;max-height:520px;flex:1}
#prev h1,#prev h2,#prev h3{font-family:var(--font-display);letter-spacing:-0.02em;line-height:1.15;margin:0 0 var(--s3)}
#prev h1{font-size:1.9rem;font-weight:600;margin-top:var(--s2)}
#prev h2{font-size:1.35rem;font-weight:600;margin-top:var(--s5)}
#prev h3{font-size:1.1rem;font-weight:600;margin-top:var(--s4)}
#prev p{margin:0 0 var(--s4);color:var(--color-ink-2)}
#prev ul,#prev ol{margin:0 0 var(--s4);padding-left:var(--s5);color:var(--color-ink-2)}
#prev li{margin:var(--s1) 0}
#prev strong{color:var(--color-ink);font-weight:600}
#prev em{color:var(--color-violet-2);font-style:italic}
#prev a{color:var(--color-violet-2)}
#prev code{font-family:var(--font-mono);font-size:0.86em;background:var(--color-code-bg);padding:0.12em 0.4em;color:var(--color-teal)}
#prev pre{background:var(--color-code-bg);border:1px solid var(--color-line);padding:var(--s4);overflow-x:auto;margin:0 0 var(--s4)}
#prev pre code{background:transparent;padding:0;color:var(--color-ink-2);font-size:12.5px;line-height:1.7}
#prev blockquote{margin:0 0 var(--s4);padding:var(--s3) var(--s4);border:1px solid var(--color-line);
  background:var(--color-panel-2);color:var(--color-ink-2);font-style:italic}
#prev hr{border:0;border-top:1px solid var(--color-line);margin:var(--s5) 0}
.estatus{display:flex;align-items:center;gap:var(--s4);padding:var(--s2) var(--s4);border-top:1px solid var(--color-line);
  background:var(--color-panel-2);font-family:var(--font-mono);font-size:11.5px;color:var(--color-ink-2)}
.estatus .saved{color:var(--color-teal);display:flex;align-items:center;gap:var(--s2)}
.estatus .saved::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--color-teal)}
.estatus .right{margin-left:auto}
@media(max-width:760px){.epane{grid-template-columns:1fr}.src-wrap{border-right:0;border-bottom:1px solid var(--color-line)}#src{min-height:240px;height:280px}}

/* flow + features */
.row2{display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);margin-top:var(--s6)}
.card{background:var(--color-panel);border:1px solid var(--color-line);color:var(--color-ink);padding:var(--s5)}
.card h2{margin:0 0 var(--s4);font-size:1.2rem;font-weight:600;letter-spacing:-0.02em}
.flow{display:flex;flex-direction:column;gap:var(--s2)}
.ev{display:grid;grid-template-columns:auto 1fr;gap:var(--s3);font-family:var(--font-mono);font-size:12.5px;
  padding:var(--s3);background:var(--color-panel-2);border:1px solid var(--color-line);align-items:baseline}
.ev .t{color:var(--color-violet-2)}
.ev .d{color:var(--color-ink-2)}
.feat{display:flex;flex-direction:column;gap:var(--s3)}
.fi{display:grid;grid-template-columns:auto 1fr;gap:var(--s3);align-items:baseline}
.fi .b{width:8px;height:8px;border-radius:2px;margin-top:var(--s1)}
.fi .b.v{background:var(--color-violet)}.fi .b.t{background:var(--color-teal)}.fi .b.a{background:var(--color-amber)}.fi .b.p{background:var(--color-pink)}
.fi .ft{font-weight:600;font-size:14.5px}
.fi .fd{color:var(--color-ink-2);font-size:13.5px}
@media(max-width:820px){.row2{grid-template-columns:1fr}}

.specs{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s4);margin-top:var(--s4)}
.spec{background:var(--color-panel);border:1px solid var(--color-line);padding:var(--s4)}
.spec .k{font-family:var(--font-mono);font-size:11px;color:var(--color-muted)}
.spec .v{font-family:var(--font-mono);font-size:14px;color:var(--color-ink);margin-top:var(--s2)}
.spec .v b{color:var(--color-violet-2);font-weight:500}
@media(max-width:720px){.specs{grid-template-columns:1fr 1fr}}

footer{padding:var(--s7) 0;border-top:1px solid var(--color-line);color:var(--color-muted);font-family:var(--font-mono);font-size:12px;margin-top:var(--s7)}
footer .wrap{display:flex;gap:var(--s4);flex-wrap:wrap;align-items:baseline}
footer b{color:var(--color-ink-2);font-weight:400}

.no-js .reveal{opacity:1;transform:none}
.js .reveal{opacity:0;transform:translateY(12px)}
.js .reveal.in{opacity:1;transform:none;transition:opacity .5s ease,transform .5s ease}

.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:50;background:var(--color-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transition:opacity .5s ease;pointer-events:none}
.gatewrap{width:min(560px,88vw);font-family:var(--font-mono)}
.gboot{font-size:13px;line-height:1.9;color:var(--color-ink-2);min-height:150px}
.gboot .p{color:var(--color-muted)}.gboot .v{color:var(--color-violet-2)}.gboot .t{color:var(--color-teal)}
.gbar{height:2px;background:var(--color-rail);margin-top:var(--s4);overflow:hidden}
.gbar i{display:block;height:100%;background:var(--color-violet);transform:scaleX(0);transform-origin:left}
.gskip{margin-top:var(--s3);font-size:11px;color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){.js .reveal{opacity:1;transform:none}#gate{display:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">

<div class="topbar">
  <div class="in">
    <div class="brand"><span class="d"></span>marksync<span class="sub">collaborative markdown</span></div>
    <div class="presence">
      <div class="avs"><span class="av you">Y</span><span class="av sara">S</span><span class="av max">M</span></div>
      <span class="n">3 editing</span>
    </div>
  </div>
</div>

<main>
  <div class="wrap">
    <div class="hero">
      <h1 class="reveal">Write together, in markdown.</h1>
      <p class="reveal">One shared document. Every keystroke travels over WebSockets to everyone in the room, with a live preview beside it.</p>
      <div class="row reveal">
        <button class="btn primary" id="open" type="button">Open the editor</button>
        <span class="note">type on the left, preview updates live</span>
      </div>
    </div>

    <div class="editor reveal" id="editor">
      <div class="etabs">
        <span class="tab"><span class="dot"></span>welcome.md</span>
        <span class="typing" id="typing"><span class="d"></span>Sara is typing</span>
      </div>
      <div class="epane">
        <div class="src-wrap">
          <div class="src-head">source · markdown</div>
          <textarea id="src" spellcheck="false" aria-label="markdown source"></textarea>
        </div>
        <div class="prev-wrap">
          <div class="prev-head">preview · rendered</div>
          <div id="prev"></div>
        </div>
      </div>
      <div class="estatus">
        <span class="saved" id="saved">saved</span>
        <span>room welcome (in-memory)</span>
        <span class="right"><span id="chars">0</span> chars, autosave 30s</span>
      </div>
    </div>

    <div class="row2">
      <div class="card reveal">
        <h2>What travels on the socket</h2>
        <div class="flow">
          <div class="ev"><span class="t">join-document</span><span class="d">enter a room by doc id, receive the current content and who is here</span></div>
          <div class="ev"><span class="t">text-change</span><span class="d">insert or delete at a position, broadcast to the room</span></div>
          <div class="ev"><span class="t">cursor-move</span><span class="d">share where each caret sits, so others see presence</span></div>
          <div class="ev"><span class="t">disconnect</span><span class="d">drop the user and tell the room they left</span></div>
        </div>
      </div>
      <div class="card reveal">
        <h2>What it does</h2>
        <div class="feat">
          <div class="fi"><span class="b v"></span><span><span class="ft">Live preview</span><div class="fd">markdown renders as you type, no save button</div></span></div>
          <div class="fi"><span class="b t"></span><span><span class="ft">Presence and cursors</span><div class="fd">see who is in the room and where they are editing</div></span></div>
          <div class="fi"><span class="b a"></span><span><span class="ft">Autosave</span><div class="fd">the server flushes each document to disk every 30 seconds</div></span></div>
          <div class="fi"><span class="b p"></span><span><span class="ft">A room per document</span><div class="fd">open any id at /api/docs/:id and start editing</div></span></div>
        </div>
      </div>
    </div>

    <div class="specs">
      <div class="spec reveal"><div class="k">runtime</div><div class="v">Node, <b>Express</b></div></div>
      <div class="spec reveal"><div class="k">realtime</div><div class="v"><b>Socket.IO</b> 4.8</div></div>
      <div class="spec reveal"><div class="k">rendering</div><div class="v"><b>marked</b> 9.1</div></div>
      <div class="spec reveal"><div class="k">health</div><div class="v">GET <b>/health</b></div></div>
    </div>
  </div>
</main>

<footer>
  <div class="wrap"><b>marksync</b><span>real-time collaborative markdown editor</span><span>Express, Socket.IO, marked</span><span>port 3000</span></div>
</footer>

</div>

<div id="gate" aria-hidden="true">
  <div class="gatewrap">
    <div class="gboot" id="boot"></div>
    <div class="gbar"><i id="gbar"></i></div>
    <div class="gskip">press enter to skip</div>
  </div>
</div>

<script>
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}

/* ---------- background: drifting collaborator presence glows ---------- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,blobs=[];
  function build(){var names=["--color-violet","--color-teal","--color-amber","--color-pink","--color-violet-2"];blobs=[];
    for(var i=0;i<names.length;i++)blobs.push({x:Math.random(),y:Math.random(),
      vx:(Math.random()-.5)*0.00009,vy:(Math.random()-.5)*0.00009,r:0.28+Math.random()*0.16,c:names[i],ph:Math.random()*6.28});}
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);
    cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}
  resize();build();addEventListener("resize",resize,{passive:true});var raf=null;
  function frame(t){
    ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation="lighter";
    var rbase=Math.min(W,H);
    for(var i=0;i<blobs.length;i++){var b=blobs[i];b.x+=b.vx;b.y+=b.vy;
      if(b.x<-0.1||b.x>1.1)b.vx*=-1;if(b.y<-0.1||b.y>1.1)b.vy*=-1;
      var cx=b.x*W,cy=b.y*H,r=b.r*rbase*(0.9+0.1*Math.sin(t*0.0004+b.ph));
      var g=ctx.createRadialGradient(cx,cy,0,cx,cy,r);
      g.addColorStop(0,col(b.c));g.addColorStop(0.55,"transparent");g.addColorStop(1,"transparent");
      ctx.globalAlpha=0.16;ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,r,0,6.283);ctx.fill();}
    ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;
    if(!reduce)raf=requestAnimationFrame(frame);
  }
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---------- reveal ---------- */
(function(){var els=$$(".reveal");
  if(reduce||!("IntersectionObserver" in window)){els.forEach(function(e){e.classList.add("in")});return;}
  var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{threshold:0.08});
  els.forEach(function(e){io.observe(e)});})();

/* ---------- mini markdown renderer ---------- */
function mdEsc(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function mdInline(s){return mdEsc(s)
  .replace(/`([^`]+)`/g,'<code>$1</code>')
  .replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>')
  .replace(/\*([^*]+)\*/g,'<em>$1</em>')
  .replace(/\[([^\]]+)\]\(([^)]+)\)/g,'<a href="$2" rel="noopener">$1</a>');}
function md(src){
  var lines=src.split("\n"),out=[],i,inUl=false,inOl=false,inCode=false,code=[];
  function closeLists(){if(inUl){out.push("</ul>");inUl=false}if(inOl){out.push("</ol>");inOl=false}}
  for(i=0;i<lines.length;i++){
    var l=lines[i];
    if(/^```/.test(l)){if(inCode){out.push("<pre><code>"+code.join("\n")+"</code></pre>");code=[];inCode=false}else{closeLists();inCode=true}continue;}
    if(inCode){code.push(mdEsc(l));continue;}
    if(/^\s*$/.test(l)){closeLists();continue;}
    if(/^###\s+/.test(l)){closeLists();out.push("<h3>"+mdInline(l.replace(/^###\s+/,""))+"</h3>");continue;}
    if(/^##\s+/.test(l)){closeLists();out.push("<h2>"+mdInline(l.replace(/^##\s+/,""))+"</h2>");continue;}
    if(/^#\s+/.test(l)){closeLists();out.push("<h1>"+mdInline(l.replace(/^#\s+/,""))+"</h1>");continue;}
    if(/^>\s?/.test(l)){closeLists();out.push("<blockquote>"+mdInline(l.replace(/^>\s?/,""))+"</blockquote>");continue;}
    if(/^(-{3,}|\*{3,})\s*$/.test(l)){closeLists();out.push("<hr>");continue;}
    if(/^\s*[-*]\s+/.test(l)){if(!inUl){closeLists();out.push("<ul>");inUl=true}out.push("<li>"+mdInline(l.replace(/^\s*[-*]\s+/,""))+"</li>");continue;}
    if(/^\s*\d+\.\s+/.test(l)){if(!inOl){closeLists();out.push("<ol>");inOl=true}out.push("<li>"+mdInline(l.replace(/^\s*\d+\.\s+/,""))+"</li>");continue;}
    closeLists();out.push("<p>"+mdInline(l)+"</p>");
  }
  if(inCode)out.push("<pre><code>"+code.join("\n")+"</code></pre>");
  closeLists();return out.join("\n");
}

/* ---------- editor ---------- */
(function(){
  var src=$("#src"),prev=$("#prev"),chars=$("#chars"),saved=$("#saved"),typing=$("#typing");
  var SAMPLE=[
    "# marksync",
    "",
    "Real-time collaborative **markdown** editing.",
    "",
    "## How it works",
    "",
    "- Open a document by its id",
    "- Everyone in the room sees each keystroke",
    "- Changes broadcast over WebSockets",
    "",
    "> Edited by three people at once.",
    "",
    "```",
    "npm start   # http://localhost:3000",
    "```",
    "",
    "Try typing on the left. The preview updates live."
  ].join("\n");
  var SARA_LINE="- Cursors show who is editing where";
  function render(){prev.innerHTML=md(src.value);chars.textContent=src.value.length;}
  function flashSaved(){saved.textContent="saving";setTimeout(function(){saved.textContent="saved"},550)}
  var userTyped=false,scripting=true;
  src.addEventListener("input",function(){userTyped=true;scripting=false;typing.classList.remove("on");render();flashSaved();});
  src.addEventListener("keydown",function(){userTyped=true;scripting=false;});

  function autoType(cb){
    var i=0;src.value="";
    (function step(){
      if(userTyped){render();return;}
      if(i<=SAMPLE.length){src.value=SAMPLE.slice(0,i);render();i+=2;setTimeout(step,16);}
      else{render();cb&&cb();}
    })();
  }
  function saraTypes(){
    if(userTyped)return;
    typing.classList.add("on");
    // insert Sara's line after the bullet list (before the blockquote)
    var anchor="- Changes broadcast over WebSockets";
    var base=src.value,idx=base.indexOf(anchor);
    if(idx<0){typing.classList.remove("on");return;}
    var at=idx+anchor.length;
    var j=0;
    (function ins(){
      if(userTyped){typing.classList.remove("on");render();return;}
      if(j<=SARA_LINE.length+1){
        var piece=(j===0?"\n":"")+SARA_LINE.slice(0,Math.max(0,j-1));
        src.value=base.slice(0,at)+("\n"+SARA_LINE).slice(0,j)+base.slice(at);
        render();j++;setTimeout(ins,26);
      }else{typing.classList.remove("on");flashSaved();}
    })();
  }
  function start(){
    if(reduce){src.value=SAMPLE+"\n"+SARA_LINE;render();return;}
    autoType(function(){setTimeout(saraTypes,900);});
  }
  // expose for gate
  window.__startEditor=start;
  render();
  $("#open").addEventListener("click",function(){
    $("#editor").scrollIntoView({behavior:reduce?"auto":"smooth",block:"center"});
    setTimeout(function(){src.focus();},reduce?0:500);
  });
})();

/* ---------- launch gate ---------- */
(function(){
  var gate=$("#gate");
  function go(){if(window.__startEditor)window.__startEditor();}
  if(!gate){go();return;}
  if(reduce){gate.classList.add("gone");setTimeout(function(){gate.remove();go()},50);return;}
  var boot=$("#boot"),bar=$("#gbar"),done=false;
  var lines=['<span class="p">$</span> node server.js',
   'server  <span class="v">http://localhost:3000</span>',
   'socket.io  <span class="t">listening</span>',
   'room <span class="v">welcome</span>  joined',
   '<span class="t">3 users</span>  You, Sara, Max',
   'document synced  <span class="t">ready</span>'];
  var i=0;function next(){if(i<lines.length){boot.innerHTML+=lines[i]+"<br>";i++;setTimeout(next,220)}}
  setTimeout(next,220);
  var start=null,DUR=1800;
  function finish(){if(done)return;done=true;gate.classList.add("gone");setTimeout(function(){gate.remove()},520);go();}
  function prog(ts){if(start===null)start=ts;var k=Math.min(1,(ts-start)/DUR);bar.style.transform="scaleX("+k+")";
    if(k<1&&!done)requestAnimationFrame(prog);else if(!done)setTimeout(finish,240);}
  requestAnimationFrame(prog);
  addEventListener("keydown",function(e){if(e.key==="Enter")finish()});gate.addEventListener("click",finish);
})();
</script>
</body>
</html>
"""
HTML = HTML.replace("__BR__", BR).replace("__JB__", JB)
out = pathlib.Path("/home/claude/dev/projects/marksync.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
