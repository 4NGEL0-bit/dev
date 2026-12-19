#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
IN = b64("hanken-grotesk.woff2")
PM = b64("ibm-plex-mono-500.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SecureBank SOC, monitored</title>
<meta name="description" content="A Zabbix monitoring wall for a two-host lab: live values per second, host availability, problems by severity, and a trigger firing and clearing.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep the radar sweep behind opaque widgets */
@font-face{font-family:"Hanken Grotesk";src:url(data:font/woff2;base64,__IN__) format("woff2");font-weight:100 900;font-display:swap;font-style:normal}
@font-face{font-family:"IBM Plex Mono";src:url(data:font/woff2;base64,__PM__) format("woff2");font-weight:500;font-display:swap;font-style:normal}

:root{
  --color-void:oklch(17% 0.015 228);
  --color-panel:oklch(21% 0.016 228);
  --color-panel-2:oklch(24% 0.018 228);
  --color-rail:oklch(28% 0.02 228);
  --color-line:oklch(32% 0.022 228);
  --color-ink:oklch(95% 0.008 225);
  --color-ink-2:oklch(74% 0.015 227);
  --color-muted:oklch(60% 0.018 228);
  --color-up:oklch(74% 0.16 152);
  --color-up-2:oklch(68% 0.15 158);
  --color-cyan:oklch(80% 0.12 200);
  --color-disaster:oklch(60% 0.22 24);
  --color-high:oklch(66% 0.2 38);
  --color-avg:oklch(76% 0.16 60);
  --color-warn:oklch(83% 0.14 92);
  --color-info:oklch(70% 0.13 240);
  --color-none:oklch(60% 0.02 228);
  --color-on-up:oklch(18% 0.03 150);
  --color-up-soft:oklch(74% 0.16 152 / 0.14);
  --color-high-soft:oklch(66% 0.2 38 / 0.16);
  --color-zred:oklch(67% 0.2 24);
  --color-zred-ink:oklch(15% 0.02 24);
  --font-display:"Hanken Grotesk",system-ui,sans-serif;
  --font-mono:"IBM Plex Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;--s9:96px;
  --maxw:1340px;
}
*{box-sizing:border-box}
html,body{overflow-x:clip}
html{background:var(--color-void)}
body{margin:0;background:var(--color-void);color:var(--color-ink);
  font-family:var(--font-display);font-weight:400;font-size:15.5px;line-height:1.5;-webkit-font-smoothing:antialiased;letter-spacing:-0.006em}
::selection{background:var(--color-up);color:var(--color-on-up)}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:var(--color-rail);border:3px solid var(--color-void)}
::-webkit-scrollbar-track{background:var(--color-void)}

#bg{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 var(--s6)}
@media(max-width:620px){.wrap{padding:0 var(--s4)}}

.topbar{position:sticky;top:0;z-index:8;background:var(--color-void);border-bottom:1px solid var(--color-line)}
.topbar .in{max-width:var(--maxw);margin:0 auto;padding:var(--s3) var(--s6);display:flex;align-items:center;gap:var(--s4)}
.brand{display:flex;align-items:center;gap:var(--s3);font-weight:600;letter-spacing:-0.015em}
.brand .z{width:26px;height:26px;background:var(--color-zred);display:grid;place-items:center;
  font-family:var(--font-mono);font-size:13px;font-weight:700;color:var(--color-zred-ink)}
.brand .sub{color:var(--color-muted);font-size:13px;font-weight:400}
.tp{margin-left:auto;display:flex;gap:var(--s2);align-items:center}
.tpill{font-family:var(--font-mono);font-size:12px;padding:var(--s1) var(--s3);border:1px solid var(--color-line);
  color:var(--color-ink-2);display:flex;gap:var(--s2);align-items:center;white-space:nowrap}
.tpill b{color:var(--color-ink);font-weight:500}
.tpill .dot{width:7px;height:7px;border-radius:50%;background:var(--color-up)}
.tpill .nvps b{color:var(--color-cyan)}
@media(max-width:920px){.tp .tpill:nth-child(n+3){display:none}}
@media(max-width:560px){.tp .tpill:nth-child(n+2){display:none}}

.hero{padding:var(--s8) 0 var(--s5)}
.hero h1{font-size:clamp(2.1rem,4.4vw,3.4rem);font-weight:600;line-height:1.03;letter-spacing:-0.03em;margin:0;max-width:16ch;text-wrap:balance}
.hero p{margin:var(--s4) 0 0;max-width:54ch;color:var(--color-ink-2);font-size:1.05rem}
.hero .row{display:flex;gap:var(--s3);margin-top:var(--s5);flex-wrap:wrap;align-items:center}
.btn{font-family:var(--font-display);font-size:14.5px;font-weight:500;padding:12px 20px;cursor:pointer;
  border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);letter-spacing:-0.006em}
.btn:hover{border-color:var(--color-up);color:var(--color-up)}
.btn:focus-visible{outline:2px solid var(--color-up);outline-offset:3px}
.btn:active{transform:translateY(1px)}
.btn:disabled{opacity:0.45;cursor:not-allowed}
.btn.primary{background:var(--color-up);border-color:var(--color-up);color:var(--color-on-up);font-weight:600}
.btn.primary:hover{background:var(--color-up-2);border-color:var(--color-up-2);color:var(--color-on-up)}
.hero .note{font-family:var(--font-display);font-size:13px;color:var(--color-muted)}

/* NOC grid */
.grid{display:grid;grid-template-columns:repeat(12,1fr);gap:var(--s4);margin-top:var(--s6)}
.w{background:var(--color-panel);border:1px solid var(--color-line);color:var(--color-ink);display:flex;flex-direction:column}
.w .wh{display:flex;align-items:center;gap:var(--s3);padding:var(--s3) var(--s4);border-bottom:1px solid var(--color-line)}
.w .wh h2,.w .wh h3{margin:0;font-size:13px;font-weight:600;letter-spacing:-0.01em;color:var(--color-ink)}
.w .wh .tag{margin-left:auto;font-family:var(--font-display);font-size:11.5px;color:var(--color-muted)}
.w .wb{padding:var(--s4);flex:1}
.c3{grid-column:span 3}.c4{grid-column:span 4}.c5{grid-column:span 5}.c6{grid-column:span 6}.c7{grid-column:span 7}.c8{grid-column:span 8}.c12{grid-column:span 12}

/* nvps */
.nvps{display:flex;flex-direction:column;align-items:flex-start;gap:var(--s2)}
.nvps .big{font-family:var(--font-mono);font-weight:500;font-size:3.4rem;line-height:0.9;color:var(--color-cyan);letter-spacing:-0.02em}
.nvps .u{font-family:var(--font-mono);font-size:12px;color:var(--color-muted)}
.spark{width:100%;height:46px;margin-top:var(--s2)}

/* availability tiles */
.tiles{display:grid;grid-template-columns:1fr 1fr 1fr;gap:var(--s2)}
.tile{background:var(--color-panel-2);border:1px solid var(--color-line);padding:var(--s3);text-align:center}
.tile .n{font-family:var(--font-mono);font-size:1.8rem;font-weight:500;line-height:1}
.tile .l{font-family:var(--font-mono);font-size:11px;color:var(--color-muted);margin-top:var(--s2)}
.tile.up .n{color:var(--color-up)}
.tile.prob .n{color:var(--color-high)}
.tile.unk .n{color:var(--color-muted)}

/* severity row */
.sev{display:grid;grid-template-columns:repeat(6,1fr);gap:var(--s2)}
.sc{background:var(--color-panel-2);border:1px solid var(--color-line);padding:var(--s3);text-align:center;border-top:2px solid}
.sc.disaster{border-top-color:var(--color-disaster)}.sc.high{border-top-color:var(--color-high)}
.sc.avg{border-top-color:var(--color-avg)}.sc.warn{border-top-color:var(--color-warn)}
.sc.info{border-top-color:var(--color-info)}.sc.none{border-top-color:var(--color-none)}
.sc .n{font-family:var(--font-mono);font-size:1.5rem;font-weight:500;color:var(--color-ink)}
.sc.hot .n{color:var(--color-high)}
.sc .l{font-family:var(--font-mono);font-size:10.5px;color:var(--color-muted);margin-top:var(--s1)}

/* system info */
.kv{display:grid;grid-template-columns:1fr auto;gap:var(--s2) var(--s4);font-family:var(--font-mono);font-size:12.5px}
.kv dt{color:var(--color-muted)}
.kv dd{margin:0;color:var(--color-ink);text-align:right}
.kv dd.ok{color:var(--color-up)}
.kv dd b{color:var(--color-cyan);font-weight:500}

/* hosts table */
.hosts{width:100%;border-collapse:collapse;font-size:13px}
.hosts th{text-align:left;font-family:var(--font-display);font-size:11.5px;font-weight:500;color:var(--color-muted);
  padding:var(--s2) var(--s3);border-bottom:1px solid var(--color-line)}
.hosts td{padding:var(--s3);border-bottom:1px solid var(--color-line);font-family:var(--font-mono);font-size:12.5px;color:var(--color-ink-2)}
.hosts tr:last-child td{border-bottom:0}
.hosts .hn{color:var(--color-ink);font-weight:500}
.hosts .st{display:inline-flex;align-items:center;gap:var(--s2)}
.hosts .st::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--color-up)}
.hosts tr.problem .st{color:var(--color-high)}
.hosts tr.problem .st::before{background:var(--color-high)}

/* current problems */
.prob-list{font-family:var(--font-mono);font-size:12.5px}
.empty{display:flex;align-items:center;justify-content:center;color:var(--color-muted);padding:var(--s6) 0;gap:var(--s2);flex-direction:column}
.empty .big{font-size:1.1rem;color:var(--color-up)}
.prow{display:grid;grid-template-columns:auto 1fr auto auto;gap:var(--s3);align-items:center;
  padding:var(--s3) 0;border-bottom:1px solid var(--color-line)}
.prow:last-child{border-bottom:0}
.prow .sb{width:8px;height:8px;border-radius:50%;background:var(--color-high)}
.prow .pt{color:var(--color-ink)}.prow .pt small{color:var(--color-muted);display:block;font-size:11px}
.prow .dur{color:var(--color-warn)}
.prow .ack{font-family:var(--font-display);font-size:12px;padding:var(--s1) var(--s3);border:1px solid var(--color-rail);
  background:transparent;color:var(--color-ink-2);cursor:pointer}
.prow .ack:hover{border-color:var(--color-up);color:var(--color-up)}
.prow .ack:focus-visible{outline:2px solid var(--color-up);outline-offset:2px}
.prow.ackd .ack{color:var(--color-up);border-color:var(--color-up-soft)}

/* telemetry wide */
.telh{display:flex;align-items:baseline;gap:var(--s4);flex-wrap:wrap;margin-bottom:var(--s3);font-family:var(--font-mono);font-size:12px;color:var(--color-muted)}
.telh b{font-size:1.4rem;color:var(--color-ink);font-weight:500}
.telh b.hot{color:var(--color-high)}
.bigspark{width:100%;height:130px}

@media(max-width:1000px){.c3{grid-column:span 6}.c4{grid-column:span 6}.c5{grid-column:span 6}.c7{grid-column:span 12}.c8{grid-column:span 12}}
@media(max-width:620px){.c3,.c4,.c5,.c6{grid-column:span 12}.sev{grid-template-columns:repeat(3,1fr)}}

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
.gboot .p{color:var(--color-muted)}.gboot .g{color:var(--color-up)}.gboot .c{color:var(--color-cyan)}
.gbar{height:2px;background:var(--color-rail);margin-top:var(--s4);overflow:hidden}
.gbar i{display:block;height:100%;background:var(--color-up);transform:scaleX(0);transform-origin:left}
.gskip{margin-top:var(--s3);font-size:11px;color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){.js .reveal{opacity:1;transform:none}#gate{display:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">

<div class="topbar">
  <div class="in">
    <div class="brand"><span class="z">Zx</span>SecureBank SOC<span class="sub">Zabbix 7.0.26</span></div>
    <div class="tp">
      <span class="tpill"><span class="dot"></span>server <b>running</b></span>
      <span class="tpill nvps">nvps <b id="nvps">1.63</b></span>
      <span class="tpill">hosts <b>2</b></span>
      <span class="tpill">items <b>121</b></span>
    </div>
  </div>
</div>

<main>
  <div class="wrap">
    <div class="hero">
      <h1 class="reveal">Two hosts, watched every second.</h1>
      <p class="reveal">The server collects 121 items at 1.63 values a second. Nothing is firing. Trip a threshold to watch a problem open and clear.</p>
      <div class="row reveal">
        <button class="btn primary" id="spike" type="button">Simulate a spike</button>
        <button class="btn" id="resolve" type="button" disabled>Resolve</button>
        <span class="note">a CPU trigger on dvwa-web raises a High problem</span>
      </div>
    </div>

    <div class="grid">

      <div class="w c3 reveal">
        <div class="wh"><h2>Values per second</h2></div>
        <div class="wb nvps">
          <div class="big" id="nvps-big">1.63</div>
          <div class="u">new values / sec</div>
          <canvas class="spark" id="spark-nvps" aria-hidden="true"></canvas>
        </div>
      </div>

      <div class="w c4 reveal">
        <div class="wh"><h2>Host availability</h2><span class="tag">ZBX agent</span></div>
        <div class="wb">
          <div class="tiles">
            <div class="tile up"><div class="n" id="t-up">2</div><div class="l">available</div></div>
            <div class="tile prob"><div class="n" id="t-prob">0</div><div class="l">problem</div></div>
            <div class="tile unk"><div class="n">0</div><div class="l">unknown</div></div>
          </div>
        </div>
      </div>

      <div class="w c5 reveal">
        <div class="wh"><h2>System information</h2></div>
        <div class="wb">
          <dl class="kv">
            <dt>Zabbix server</dt><dd class="ok">running · :10051</dd>
            <dt>Server / frontend</dt><dd>7.0.26</dd>
            <dt>Hosts (enabled)</dt><dd>2</dd>
            <dt>Templates</dt><dd><b>356</b></dd>
            <dt>Items (enabled / unsupported)</dt><dd>110 / 11</dd>
          </dl>
        </div>
      </div>

      <div class="w c12 reveal">
        <div class="wh"><h3>Problems by severity</h3><span class="tag" id="prob-count">0 problems</span></div>
        <div class="wb">
          <div class="sev">
            <div class="sc disaster"><div class="n" id="s-disaster">0</div><div class="l">Disaster</div></div>
            <div class="sc high" id="sc-high"><div class="n" id="s-high">0</div><div class="l">High</div></div>
            <div class="sc avg"><div class="n" id="s-avg">0</div><div class="l">Average</div></div>
            <div class="sc warn"><div class="n">0</div><div class="l">Warning</div></div>
            <div class="sc info"><div class="n">0</div><div class="l">Information</div></div>
            <div class="sc none"><div class="n">0</div><div class="l">Not classified</div></div>
          </div>
        </div>
      </div>

      <div class="w c7 reveal">
        <div class="wh"><h3>dvwa-web · CPU utilization</h3><span class="tag">system.cpu.util</span></div>
        <div class="wb">
          <div class="telh">current <b id="cpu-now">2.9</b><span>%</span><span style="margin-left:auto">load 1m 0.20&nbsp;&nbsp; 5m 0.18&nbsp;&nbsp; 15m 0.15</span></div>
          <canvas class="bigspark" id="spark-cpu" aria-hidden="true"></canvas>
        </div>
      </div>

      <div class="w c5 reveal">
        <div class="wh"><h3>Current problems</h3></div>
        <div class="wb">
          <div class="prob-list" id="problems">
            <div class="empty"><span class="big">No problems</span><span>all triggers in OK state</span></div>
          </div>
        </div>
      </div>

      <div class="w c12 reveal">
        <div class="wh"><h3>Monitored hosts</h3><span class="tag">2 of 2</span></div>
        <div class="wb" style="padding:0;overflow-x:auto">
          <table class="hosts" style="min-width:420px">
            <thead><tr><th>Host</th><th>Interface</th><th>Class</th><th>Latest data</th><th>Graphs</th><th>Status</th></tr></thead>
            <tbody>
              <tr id="host-zbx"><td class="hn">Zabbix server</td><td>127.0.0.1:10050</td><td>os · software</td><td>121 items</td><td>8</td><td><span class="st">OK</span></td></tr>
              <tr id="host-dvwa"><td class="hn">dvwa-web</td><td>172.17.0.3:10050</td><td>os · linux</td><td>43 items</td><td>8</td><td><span class="st" id="dvwa-st">OK</span></td></tr>
            </tbody>
          </table>
        </div>
      </div>

    </div>
  </div>
</main>

<footer>
  <div class="wrap"><b>SecureBank SOC</b><span>Zabbix 7.0.26</span><span>2 hosts, 356 templates, 121 items</span><span>1.63 values/s</span></div>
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

/* ---------- background: radar sweep (rotating beam) ---------- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,cx,cy,R;
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);
    cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";cx=W*0.5;cy=H*0.42;R=Math.sqrt(W*W+H*H);}
  resize();addEventListener("resize",resize,{passive:true});var raf=null,ang=0;
  function frame(){
    ctx.clearRect(0,0,W,H);
    var up=col("--color-up"),cyan=col("--color-cyan");
    // rotating beam via conic gradient trailing from the leading edge
    if(ctx.createConicGradient){
      var g=ctx.createConicGradient(ang,cx,cy);
      g.addColorStop(0.0,up);
      g.addColorStop(0.10,"transparent");
      g.addColorStop(0.95,"transparent");
      g.addColorStop(1.0,up);
      ctx.globalAlpha=0.24;ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
    }
    // soft center bloom + faint far edge
    var rg=ctx.createRadialGradient(cx,cy,0,cx,cy,R*0.6);
    rg.addColorStop(0,cyan);rg.addColorStop(0.55,"transparent");rg.addColorStop(1,"transparent");
    ctx.globalAlpha=0.08;ctx.fillStyle=rg;ctx.fillRect(0,0,W,H);
    ctx.globalAlpha=1;
    ang+=0.008;if(!reduce)raf=requestAnimationFrame(frame);
  }
  if(reduce)frame();else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---------- reveal ---------- */
(function(){var els=$$(".reveal");
  if(reduce||!("IntersectionObserver" in window)){els.forEach(function(e){e.classList.add("in")});return;}
  var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{threshold:0.1});
  els.forEach(function(e){io.observe(e)});})();

/* ---------- live telemetry sparklines ---------- */
function Spark(id,opts){
  var cv=$(id);if(!cv)return null;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H;
  var data=[],N=opts.n||60;for(var i=0;i<N;i++)data.push(opts.base);
  function resize(){var r=cv.getBoundingClientRect();W=cv.width=Math.round(r.width*DPR);H=cv.height=Math.round(r.height*DPR);}
  resize();addEventListener("resize",resize,{passive:true});
  return {push:function(v){data.push(v);if(data.length>N)data.shift();},
    draw:function(colr,maxv){if(!W)resize();ctx.clearRect(0,0,W,H);
      var mx=maxv||Math.max.apply(null,data)*1.15||1,pad=3*DPR;
      ctx.beginPath();for(var i=0;i<data.length;i++){var x=i/(data.length-1)*W,y=H-pad-(data[i]/mx)*(H-2*pad);
        if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);}
      ctx.strokeStyle=colr;ctx.lineWidth=1.6*DPR;ctx.stroke();
      ctx.lineTo(W,H);ctx.lineTo(0,H);ctx.closePath();
      var gr=ctx.createLinearGradient(0,0,0,H);gr.addColorStop(0,colr);gr.addColorStop(1,"transparent");
      ctx.globalAlpha=0.14;ctx.fillStyle=gr;ctx.fill();ctx.globalAlpha=1;},
    data:data};
}
var sN=Spark("#spark-nvps",{base:1.63,n:50}),sC=Spark("#spark-cpu",{base:2.9,n:70});

/* ---------- monitoring state + spike interaction ---------- */
(function(){
  var cpu=2.9,nvps=1.63,active=false,ackd=false,started=Date.now(),spikeT=0;
  var cpuNow=$("#cpu-now"),nvpsBig=$("#nvps-big"),nvpsPill=$("#nvps");
  function tick(){
    var tgtC=active?(78+Math.random()*14):(2.3+Math.random()*1.4);
    cpu+=(tgtC-cpu)*0.14;
    var tgtN=active?(2.6+Math.random()*0.5):(1.5+Math.random()*0.3);
    nvps+=(tgtN-nvps)*0.12;
    if(sC){sC.push(cpu);sC.draw(active?col("--color-high"):col("--color-up"),100);}
    if(sN){sN.push(nvps);sN.draw(col("--color-cyan"),3.2);}
    cpuNow.textContent=cpu.toFixed(1);cpuNow.className=active?"hot":"";
    nvpsBig.textContent=nvps.toFixed(2);nvpsPill.textContent=nvps.toFixed(2);
    if(active){var d=Math.floor((Date.now()-spikeT)/1000);var du=$("#pdur");if(du)du.textContent="PT"+d+"s";}
  }
  setInterval(tick,900);tick();

  function setProblem(on){
    active=on;
    $("#s-high").textContent=on?"1":"0";$("#sc-high").classList.toggle("hot",on);
    $("#t-up").textContent=on?"1":"2";$("#t-prob").textContent=on?"1":"0";
    $("#prob-count").textContent=on?"1 problem":"0 problems";
    $("#host-dvwa").classList.toggle("problem",on);$("#dvwa-st").textContent=on?"Problem":"OK";
    var box=$("#problems");
    if(on){spikeT=Date.now();ackd=false;
      box.innerHTML='<div class="prow" id="prow"><span class="sb"></span>'+
        '<span class="pt">High CPU utilization<small>dvwa-web · system.cpu.util &gt; 90</small></span>'+
        '<span class="dur" id="pdur">PT0s</span>'+
        '<button class="ack" id="ackbtn" type="button">Ack</button></div>';
      $("#ackbtn").addEventListener("click",function(){ackd=true;$("#prow").classList.add("ackd");$("#ackbtn").textContent="Acked"});
    }else{
      box.innerHTML='<div class="empty"><span class="big">No problems</span><span>all triggers in OK state</span></div>';
    }
    $("#spike").disabled=on;$("#resolve").disabled=!on;
  }
  $("#spike").addEventListener("click",function(){setProblem(true)});
  $("#resolve").addEventListener("click",function(){setProblem(false)});
})();

/* ---------- launch gate ---------- */
(function(){
  var gate=$("#gate");if(!gate)return;
  if(reduce){gate.classList.add("gone");setTimeout(function(){gate.remove()},50);return;}
  var boot=$("#boot"),bar=$("#gbar"),done=false;
  var lines=['<span class="p">$</span> systemctl start zabbix-server',
   'zabbix_server  <span class="g">active</span>  :10051',
   'agents  <span class="c">2 hosts</span>  passive :10050',
   'templates linked  <span class="c">356</span>',
   'items collecting  <span class="c">121</span>',
   'housekeeper ok  <span class="g">1.63 values/s</span>'];
  var i=0;function next(){if(i<lines.length){boot.innerHTML+=lines[i]+"<br>";i++;setTimeout(next,230)}}
  setTimeout(next,220);
  var start=null,DUR=1850;
  function finish(){if(done)return;done=true;gate.classList.add("gone");setTimeout(function(){gate.remove()},520);}
  function prog(ts){if(start===null)start=ts;var k=Math.min(1,(ts-start)/DUR);bar.style.transform="scaleX("+k+")";
    if(k<1&&!done)requestAnimationFrame(prog);else if(!done)setTimeout(finish,260);}
  requestAnimationFrame(prog);
  addEventListener("keydown",function(e){if(e.key==="Enter")finish()});gate.addEventListener("click",finish);
})();
</script>
</body>
</html>
"""
HTML = HTML.replace("__IN__", IN).replace("__PM__", PM)
out = pathlib.Path("/home/claude/dev/projects/tp6-zabbix.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
