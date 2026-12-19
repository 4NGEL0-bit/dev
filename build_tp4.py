#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
SG = b64("space-grotesk.woff2")
JB = b64("jetbrains-mono.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>marksync control plane</title>
<meta name="description" content="A Kubernetes control plane for marksync: a two-replica Deployment that self-heals, with probes, service exposure and the delivery pipeline.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep flow visible but under opaque instrument panels */
@font-face{font-family:"Space Grotesk";src:url(data:font/woff2;base64,__SG__) format("woff2");font-weight:300 700;font-display:swap;font-style:normal}
@font-face{font-family:"JetBrains Mono";src:url(data:font/woff2;base64,__JB__) format("woff2");font-weight:100 800;font-display:swap;font-style:normal}

:root{
  --color-void:oklch(15% 0.028 264);
  --color-panel:oklch(20% 0.03 264);
  --color-panel-2:oklch(23% 0.032 263);
  --color-rail:oklch(26% 0.035 263);
  --color-line:oklch(32% 0.035 262);
  --color-ink:oklch(95% 0.01 255);
  --color-ink-2:oklch(74% 0.02 258);
  --color-muted:oklch(60% 0.025 260);
  --color-blue:oklch(64% 0.17 256);
  --color-blue-2:oklch(72% 0.15 250);
  --color-cyan:oklch(80% 0.13 208);
  --color-ok:oklch(76% 0.16 155);
  --color-warn:oklch(80% 0.14 72);
  --color-on-blue:oklch(17% 0.03 264);
  --color-blue-soft:oklch(64% 0.17 256 / 0.14);
  --color-ok-soft:oklch(76% 0.16 155 / 0.14);
  --color-warn-soft:oklch(80% 0.14 72 / 0.16);
  --font-display:"Space Grotesk",system-ui,sans-serif;
  --font-mono:"JetBrains Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;--s9:96px;
  --maxw:1320px;
}
*{box-sizing:border-box}
html,body{overflow-x:clip}
html{background:var(--color-void)}
body{margin:0;background:var(--color-void);color:var(--color-ink);
  font-family:var(--font-display);font-weight:400;font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased}
::selection{background:var(--color-blue);color:var(--color-on-blue)}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:var(--color-rail);border:3px solid var(--color-void)}
::-webkit-scrollbar-track{background:var(--color-void)}

#bg{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 var(--s6)}
@media(max-width:620px){.wrap{padding:0 var(--s4)}}

/* ---- top status bar ---- */
.status{position:sticky;top:0;z-index:8;background:var(--color-void);border-bottom:1px solid var(--color-line)}
.status .in{max-width:var(--maxw);margin:0 auto;padding:var(--s3) var(--s6);display:flex;align-items:center;gap:var(--s4)}
.logo{display:flex;align-items:center;gap:var(--s3);font-weight:600;letter-spacing:-0.01em}
.hex{width:26px;height:26px;position:relative;display:grid;place-items:center}
.hex svg{width:26px;height:26px}
.pills{margin-left:auto;display:flex;gap:var(--s2);align-items:center}
.pill{font-family:var(--font-mono);font-size:12px;padding:var(--s1) var(--s3);border:1px solid var(--color-line);
  color:var(--color-ink-2);display:flex;gap:var(--s2);align-items:center;white-space:nowrap}
.pill b{color:var(--color-ink);font-weight:500}
.pill .dot{width:7px;height:7px;border-radius:50%;background:var(--color-ok)}
.pill .dot.b{background:var(--color-blue)}
@media(max-width:900px){.pills .pill:nth-child(n+4){display:none}}
@media(max-width:560px){.pills .pill:nth-child(n+2){display:none}}

/* ---- hero band ---- */
.hero{padding:var(--s8) 0 var(--s6)}
.hero h1{font-size:clamp(2.2rem,4.6vw,3.6rem);font-weight:600;line-height:1.02;letter-spacing:-0.025em;
  margin:0;max-width:16ch;text-wrap:balance}
.hero p{margin:var(--s4) 0 0;max-width:54ch;color:var(--color-ink-2);font-size:1.08rem}
.hero .row{display:flex;gap:var(--s3);margin-top:var(--s5);flex-wrap:wrap;align-items:center}
.btn{font-family:var(--font-display);font-size:14.5px;font-weight:500;padding:12px 20px;cursor:pointer;
  border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);letter-spacing:-0.01em}
.btn:hover{border-color:var(--color-blue);color:var(--color-blue-2)}
.btn:focus-visible{outline:2px solid var(--color-blue);outline-offset:3px}
.btn:active{transform:translateY(1px)}
.btn:disabled{opacity:0.5;cursor:not-allowed}
.btn.primary{background:var(--color-blue);border-color:var(--color-blue);color:var(--color-on-blue);font-weight:600}
.btn.primary:hover{background:var(--color-blue-2);border-color:var(--color-blue-2);color:var(--color-on-blue)}
.spec-inline{font-family:var(--font-mono);font-size:12.5px;color:var(--color-muted);display:flex;gap:var(--s4);flex-wrap:wrap}
.spec-inline b{color:var(--color-cyan);font-weight:500}

/* ---- console grid ---- */
.console{display:grid;grid-template-columns:300px 1fr 320px;gap:var(--s4);margin-top:var(--s6);align-items:start}
.panel{background:var(--color-panel);border:1px solid var(--color-line);color:var(--color-ink)}
.phead{display:flex;align-items:center;gap:var(--s3);padding:var(--s3) var(--s4);border-bottom:1px solid var(--color-line)}
.phead h2,.phead h3{margin:0;font-size:13.5px;font-weight:500;letter-spacing:-0.01em;color:var(--color-ink);
  font-family:var(--font-display)}
.phead .tag{margin-left:auto;font-family:var(--font-display);font-size:11.5px;color:var(--color-muted)}
.pbody{padding:var(--s4)}

/* spec panel */
.kv{display:grid;grid-template-columns:auto 1fr;gap:var(--s2) var(--s4);font-family:var(--font-mono);font-size:12.5px}
.kv dt{color:var(--color-muted)}
.kv dd{margin:0;color:var(--color-ink);text-align:right}
.kv dd b{color:var(--color-cyan);font-weight:500}
.specsplit{border-top:1px solid var(--color-line);margin-top:var(--s4);padding-top:var(--s4)}
.specsplit .lab{font-family:var(--font-mono);font-size:11px;color:var(--color-muted);margin-bottom:var(--s2)}

/* cluster canvas (center) */
.stage{position:relative;overflow:hidden}
.stage .phead .st{margin-left:auto;display:flex;gap:var(--s4);font-family:var(--font-mono);font-size:12px}
.stage .st b{color:var(--color-ink);font-weight:600}
.stage .st .rn{color:var(--color-blue-2)}
.canvaswrap{position:relative;min-height:330px;padding:var(--s4)}
#mesh{position:absolute;inset:0;width:100%;height:100%}
.nodes{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s3)}
.node{background:var(--color-panel-2);border:1px solid var(--color-rail);padding:var(--s3);min-height:260px;
  display:flex;flex-direction:column}
.node-h{display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--s3);
  padding-bottom:var(--s2);border-bottom:1px solid var(--color-line)}
.node-h span{font-family:var(--font-mono);font-size:12px;color:var(--color-ink-2)}
.node-h em{font-style:normal;font-family:var(--font-mono);font-size:10.5px;color:var(--color-ok);
  display:flex;align-items:center;gap:var(--s1)}
.node-h em::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--color-ok)}
.pods{display:flex;flex-direction:column;gap:var(--s2);flex:1}
.pod{border:1px solid var(--color-blue);background:var(--color-blue-soft);padding:var(--s2) var(--s3);
  cursor:pointer;transition:opacity .3s,transform .3s,background .2s;text-align:left}
.pod:hover{background:var(--color-blue);color:var(--color-on-blue)}
.pod:hover .pid,.pod:hover .ps{color:var(--color-on-blue)}
.pod:focus-visible{outline:2px solid var(--color-blue);outline-offset:2px}
.pod:disabled{opacity:0.5;cursor:default}
.pod .pid{font-family:var(--font-mono);font-size:11.5px;color:var(--color-blue-2);display:block}
.pod .ps{font-family:var(--font-mono);font-size:10.5px;color:var(--color-ok);display:block;margin-top:var(--s1)}
.js .pod.dying{opacity:0;transform:scale(0.92)}
.pod.booting{border-style:dashed;border-color:var(--color-warn)}
.pod.booting .ps{color:var(--color-warn)}
.canvasfoot{position:relative;z-index:1;display:flex;align-items:center;gap:var(--s3);
  padding:var(--s3) var(--s4);border-top:1px solid var(--color-line);flex-wrap:wrap}
.canvasfoot .hint{font-size:12.5px;color:var(--color-muted);margin:0}
.canvasfoot .btn{margin-left:auto}

/* event stream (right) */
.stream{font-family:var(--font-mono);font-size:12px;display:flex;flex-direction:column;gap:0;
  max-height:330px;overflow-y:auto}
.ev{padding:var(--s2) 0;border-bottom:1px solid var(--color-line);display:flex;gap:var(--s3);align-items:baseline}
.ev:last-child{border-bottom:0}
.ev time{color:var(--color-muted);flex-shrink:0;font-size:11px}
.ev .msg{color:var(--color-ink-2);min-width:0}
.ev.hl .msg{color:var(--color-ink)}
.ev .k{color:var(--color-blue-2)}
.ev .g{color:var(--color-ok)}
.ev .w{color:var(--color-warn)}
@media(max-width:1040px){.console{grid-template-columns:1fr 1fr}.stage{grid-column:span 2}}
@media(max-width:720px){.console{grid-template-columns:1fr}.stage{grid-column:auto}.nodes{grid-template-columns:1fr}.node{min-height:0}}

/* ---- lower deck ---- */
.deck{display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);margin-top:var(--s4)}
.deck h2{margin:0 0 var(--s2);font-size:1.15rem;font-weight:600;letter-spacing:-0.015em}
.deck p{margin:0 0 var(--s4);color:var(--color-ink-2);font-size:0.96rem;max-width:52ch}
.gauges{display:grid;grid-template-columns:1fr 1fr;gap:var(--s3)}
.gauge{background:var(--color-panel-2);border:1px solid var(--color-line);padding:var(--s4)}
.gauge h3{margin:0 0 var(--s3);font-size:12.5px;font-family:var(--font-mono);color:var(--color-blue-2);font-weight:500}
.gauge dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:var(--s2) var(--s3);font-family:var(--font-mono);font-size:12px}
.gauge dt{color:var(--color-muted)}
.gauge dd{margin:0;text-align:right;color:var(--color-ink)}
.topo{display:flex;flex-direction:column;gap:var(--s3)}
.hop{display:flex;align-items:center;gap:var(--s3);font-family:var(--font-mono);font-size:13px}
.hop .b{background:var(--color-panel-2);border:1px solid var(--color-rail);padding:var(--s2) var(--s3);color:var(--color-ink)}
.hop .b.a{border-color:var(--color-blue);color:var(--color-blue-2)}
.hop .arr{flex:1;height:1px;background:linear-gradient(90deg,var(--color-rail),var(--color-blue))}
.hop .port{color:var(--color-cyan)}
@media(max-width:900px){.deck{grid-template-columns:1fr}}

/* pipeline runner */
.runner{margin-top:var(--s4)}
.runner h2{margin:0 0 var(--s4);font-size:1.15rem;font-weight:600;letter-spacing:-0.015em}
.track{display:grid;grid-template-columns:repeat(6,1fr);gap:0;border:1px solid var(--color-line)}
.step{padding:var(--s4);border-right:1px solid var(--color-line);background:var(--color-panel)}
.step:last-child{border-right:0}
.step .sn{font-family:var(--font-mono);font-size:11px;color:var(--color-muted)}
.step .st{font-weight:500;font-size:14px;margin-top:var(--s2)}
.step .sd{font-family:var(--font-mono);font-size:10.5px;color:var(--color-ink-2);margin-top:var(--s2)}
.step.k{background:var(--color-blue-soft);border-top:2px solid var(--color-blue)}
.step.k .st{color:var(--color-blue-2)}
@media(max-width:860px){.track{grid-template-columns:repeat(3,1fr)}.step:nth-child(3n){border-right:0}}
@media(max-width:480px){.track{grid-template-columns:repeat(2,1fr)}.step:nth-child(2n){border-right:0}}

section{padding:var(--s7) 0;border-top:1px solid var(--color-line)}
section.lead h2{margin:0 0 var(--s2);font-size:1.6rem;font-weight:600;letter-spacing:-0.02em;text-wrap:balance}
section.lead p{margin:0;color:var(--color-ink-2);max-width:60ch}

footer{padding:var(--s7) 0;border-top:1px solid var(--color-line);color:var(--color-muted);
  font-family:var(--font-mono);font-size:12px}
footer .wrap{display:flex;gap:var(--s4);flex-wrap:wrap;align-items:baseline}
footer b{color:var(--color-ink-2);font-weight:400}

/* reveal */
.no-js .reveal{opacity:1;transform:none}
.js .reveal{opacity:0;transform:translateY(12px)}
.js .reveal.in{opacity:1;transform:none;transition:opacity .55s ease,transform .55s ease}

/* launch gate */
.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:50;background:var(--color-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transition:opacity .5s ease;pointer-events:none}
.gatewrap{width:min(540px,88vw);font-family:var(--font-mono)}
.gboot{font-size:13px;line-height:1.9;color:var(--color-ink-2);min-height:150px}
.gboot .p{color:var(--color-muted)}
.gboot .ok{color:var(--color-ok)}
.gboot .b{color:var(--color-blue-2)}
.gbar{height:2px;background:var(--color-rail);margin-top:var(--s4);overflow:hidden}
.gbar i{display:block;height:100%;background:var(--color-blue);transform:scaleX(0);transform-origin:left}
.gskip{margin-top:var(--s3);font-size:11px;color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){.js .reveal{opacity:1;transform:none}#gate{display:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">

<div class="status">
  <div class="in">
    <div class="logo">
      <span class="hex"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.6 3 6.2v11.6l9 4.6 9-4.6V6.2z" fill="none" stroke="var(--color-blue)" stroke-width="1.4"/><path d="M12 7.2 7.5 9.6v4.8L12 16.8l4.5-2.4V9.6z" fill="none" stroke="var(--color-cyan)" stroke-width="1.2"/></svg></span>
      marksync
    </div>
    <div class="pills">
      <span class="pill"><span class="dot"></span>cluster <b>Ready</b></span>
      <span class="pill">nodes <b>3/3</b></span>
      <span class="pill"><span class="dot b"></span>pods <b id="pillpods">2/2</b></span>
      <span class="pill">ns <b>marksync</b></span>
      <span class="pill">ctx <b>gitlab-runner</b></span>
    </div>
  </div>
</div>

<main>
  <div class="wrap">
    <div class="hero">
      <h1 class="reveal">The cluster holds the line.</h1>
      <p class="reveal">Two replicas are declared. The control plane keeps exactly that many running.</p>
      <div class="row reveal">
        <button class="btn primary" id="run" type="button">Evict a pod</button>
        <div class="spec-inline">
          <span>desired <b>2</b></span>
          <span>image <b>node:22-alpine</b></span>
          <span>svc <b>:80 to :3000</b></span>
        </div>
      </div>
    </div>

    <div class="console">

      <div class="panel reveal" id="manifest">
        <div class="phead"><h2>desired state</h2><span class="tag">deployment.yml</span></div>
        <div class="pbody">
          <dl class="kv">
            <dt>kind</dt><dd>Deployment</dd>
            <dt>replicas</dt><dd><b>2</b></dd>
            <dt>namespace</dt><dd>marksync</dd>
            <dt>image</dt><dd>node:22-alpine</dd>
            <dt>user</dt><dd>non-root</dd>
          </dl>
          <div class="specsplit">
            <div class="lab">resources.requests</div>
            <dl class="kv"><dt>memory</dt><dd>128Mi</dd><dt>cpu</dt><dd>100m</dd></dl>
          </div>
          <div class="specsplit">
            <div class="lab">resources.limits</div>
            <dl class="kv"><dt>memory</dt><dd>256Mi</dd><dt>cpu</dt><dd>500m</dd></dl>
          </div>
        </div>
      </div>

      <div class="panel stage reveal" id="cluster">
        <div class="phead"><h3>deployment/marksync</h3>
          <div class="st"><span>desired <b>2</b></span><span>ready <b class="rn" id="ready">2</b></span></div>
        </div>
        <div class="canvaswrap">
          <canvas id="mesh" aria-hidden="true"></canvas>
          <div class="nodes" id="nodes">
            <div class="node" data-node="0"><div class="node-h"><span>node-1</span><em>Ready</em></div><div class="pods"></div></div>
            <div class="node" data-node="1"><div class="node-h"><span>node-2</span><em>Ready</em></div><div class="pods"></div></div>
            <div class="node" data-node="2"><div class="node-h"><span>node-3</span><em>Ready</em></div><div class="pods"></div></div>
          </div>
        </div>
        <div class="canvasfoot">
          <p class="hint">Click a pod to evict it. The ReplicaSet reschedules to hold replicas at two.</p>
          <button class="btn" id="reset" type="button">Reset</button>
        </div>
      </div>

      <div class="panel reveal">
        <div class="phead"><h3>events</h3><span class="tag">kubectl get events</span></div>
        <div class="pbody">
          <div class="stream" id="stream" aria-live="polite">
            <div class="ev"><time>t+0s</time><div class="msg"><span class="g">Scheduled</span> pod on node-1</div></div>
            <div class="ev"><time>t+0s</time><div class="msg"><span class="g">Scheduled</span> pod on node-2</div></div>
            <div class="ev"><time>t+1s</time><div class="msg"><span class="k">Pulled</span> image node:22-alpine</div></div>
            <div class="ev"><time>t+3s</time><div class="msg"><span class="g">Started</span> container marksync</div></div>
            <div class="ev hl"><time>t+8s</time><div class="msg">deployment <span class="k">marksync</span> 2/2 ready</div></div>
          </div>
        </div>
      </div>

    </div>
  </div>

  <div class="wrap">
    <section class="deck-wrap" id="probes" style="border:0;padding:var(--s8) 0 0">
      <div class="deck">
        <div>
          <h2 class="reveal">Health, asked on a clock</h2>
          <p class="reveal">The kubelet polls one endpoint for two decisions. Readiness gates traffic; liveness restarts a wedged container.</p>
          <div class="gauges reveal">
            <div class="gauge"><h3>livenessProbe</h3>
              <dl><dt>GET</dt><dd>/health : 3000</dd><dt>delay</dt><dd>30s</dd><dt>period</dt><dd>10s</dd></dl></div>
            <div class="gauge"><h3>readinessProbe</h3>
              <dl><dt>GET</dt><dd>/health : 3000</dd><dt>delay</dt><dd>5s</dd><dt>period</dt><dd>5s</dd></dl></div>
          </div>
        </div>
        <div id="service">
          <h2 class="reveal">One address, two replicas</h2>
          <p class="reveal">A LoadBalancer service selects every pod labelled app: marksync and balances across them.</p>
          <div class="topo reveal">
            <div class="hop"><span class="b">client</span><span class="arr"></span><span class="b a">Service :80</span></div>
            <div class="hop"><span class="b a">Service</span><span class="arr"></span><span class="b">pod <span class="port">:3000</span></span></div>
            <div class="hop"><span class="b">pullSecret</span><span class="arr"></span><span class="b">gitlab-registry-secret</span></div>
          </div>
        </div>
      </div>
    </section>

    <div class="runner reveal">
      <h2>Commit to cluster</h2>
      <div class="track">
        <div class="step"><div class="sn">01</div><div class="st">build</div><div class="sd">npm install</div></div>
        <div class="step"><div class="sn">02</div><div class="st">test</div><div class="sd">npm test</div></div>
        <div class="step"><div class="sn">03</div><div class="st">security</div><div class="sd">gitleaks, audit</div></div>
        <div class="step"><div class="sn">04</div><div class="st">image</div><div class="sd">docker push</div></div>
        <div class="step"><div class="sn">05</div><div class="st">staging</div><div class="sd">terraform</div></div>
        <div class="step k"><div class="sn">06</div><div class="st">kubernetes</div><div class="sd">kubectl apply</div></div>
      </div>
    </div>
  </div>
</main>

<footer>
  <div class="wrap">
    <b>marksync</b><span>real-time collaborative markdown editor</span><span>express, socket.io</span><span>Kubernetes, 2 replicas</span>
  </div>
</footer>

</div><!-- /shell -->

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
var cs=getComputedStyle(document.documentElement);
function col(n){return cs.getPropertyValue(n).trim()}

/* ---------- background: vertical light streams flowing downward ---------- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,lanes=[];
  function build(){var n=Math.max(6,Math.round(W/(118*DPR)));lanes=[];
    for(var i=0;i<n;i++){var x=(i+0.5)/n;lanes.push({x:x,amp:(16+Math.random()*34)*DPR,k:0.7+Math.random()*1.7,
      ph:Math.random()*6.28,pulses:[]});
      var np=2+(Math.random()*2|0);for(var j=0;j<np;j++)lanes[i].pulses.push({s:Math.random(),sp:0.00008+Math.random()*0.00013,c:Math.random()<0.4});
    }}
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);
    cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";build();}
  resize();addEventListener("resize",resize,{passive:true});var raf=null;
  function px(ln,s,t){return ln.x*W;}
  function frame(t){
    ctx.clearRect(0,0,W,H);
    var blue=col("--color-blue"),cyan=col("--color-cyan"),rail=col("--color-rail");
    ctx.lineWidth=1*DPR;ctx.strokeStyle=rail;ctx.globalAlpha=0.5;
    for(var i=0;i<lanes.length;i++){var ln=lanes[i];ctx.beginPath();
      for(var s=0;s<=1.0001;s+=0.03){var y=s*H,x=px(ln,s,t);if(s===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);}ctx.stroke();}
    for(i=0;i<lanes.length;i++){ln=lanes[i];
      for(var p=0;p<ln.pulses.length;p++){var pu=ln.pulses[p];pu.s+=pu.sp*16;if(pu.s>1.12)pu.s=-0.12;
        var col0=pu.c?cyan:blue,len=0.11;
        for(var k=0;k<10;k++){var s0=pu.s-(k/9)*len;if(s0<0||s0>1)continue;
          var a=(1-k/9);ctx.globalAlpha=a*a*0.9;ctx.strokeStyle=col0;ctx.lineWidth=(1.6-k*0.08)*DPR;
          var y1=s0*H,x1=px(ln,s0,t),s1=s0+0.012,y2=s1*H,x2=px(ln,s1,t);
          ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();}
        ctx.globalAlpha=0.95;ctx.fillStyle=col0;var hy=pu.s*H,hx=px(ln,pu.s,t);
        ctx.beginPath();ctx.arc(hx,hy,1.8*DPR,0,6.283);ctx.fill();
      }}
    ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);
  }
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---------- cluster canvas inner mesh (subtle, inside the stage) ---------- */
(function(){
  var cv=$("#mesh");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,pts=[];
  function resize(){var r=cv.getBoundingClientRect();W=cv.width=Math.round(r.width*DPR);H=cv.height=Math.round(r.height*DPR);
    cv.style.width=r.width+"px";cv.style.height=r.height+"px";
    pts=[];var n=14;for(var i=0;i<n;i++)pts.push({x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.15*DPR,vy:(Math.random()-.5)*.15*DPR});}
  resize();addEventListener("resize",resize,{passive:true});var raf=null;
  function frame(){
    ctx.clearRect(0,0,W,H);var blue=col("--color-blue");
    for(var i=0;i<pts.length;i++){var a=pts[i];a.x+=a.vx;a.y+=a.vy;
      if(a.x<0||a.x>W)a.vx*=-1;if(a.y<0||a.y>H)a.vy*=-1;}
    ctx.strokeStyle=blue;ctx.lineWidth=1*DPR;
    for(i=0;i<pts.length;i++)for(var j=i+1;j<pts.length;j++){var dx=pts[i].x-pts[j].x,dy=pts[i].y-pts[j].y,d=dx*dx+dy*dy,md=150*DPR;
      if(d<md*md){ctx.globalAlpha=(1-d/(md*md))*0.14;ctx.beginPath();ctx.moveTo(pts[i].x,pts[i].y);ctx.lineTo(pts[j].x,pts[j].y);ctx.stroke();}}
    ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);
  }
  if(reduce)frame();else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---------- reveal ---------- */
(function(){var els=$$(".reveal");
  if(reduce||!("IntersectionObserver" in window)){els.forEach(function(e){e.classList.add("in")});return;}
  var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{threshold:0.12});
  els.forEach(function(e){io.observe(e)});})();

/* ---------- cluster self-heal ---------- */
(function(){
  var DESIRED=2,seq=0,pods=[],nodes=$$("#nodes .node"),readyEl=$("#ready"),pillEl=$("#pillpods"),streamEl=$("#stream"),clock=8;
  function id(){seq++;return "marksync-7d"+(0x40+seq).toString(16)+Math.random().toString(16).slice(2,5)}
  function least(){var c=nodes.map(function(n){return $(".pods",n).children.length});var m=0;for(var i=1;i<c.length;i++)if(c[i]<c[m])m=i;return m;}
  function ready(){return pods.filter(function(p){return p.state==="Running"}).length}
  function paint(){var r=ready();readyEl.textContent=r;readyEl.style.color=r<DESIRED?"var(--color-warn)":"var(--color-blue-2)";
    pillEl.textContent=r+"/"+DESIRED;}
  function ev(cls,tag,rest){clock+=2;var d=document.createElement("div");d.className="ev"+(cls?" "+cls:"");
    d.innerHTML='<time>t+'+clock+'s</time><div class="msg"><span class="'+(tag.c||"")+'">'+tag.t+'</span> '+rest+'</div>';
    streamEl.insertBefore(d,streamEl.firstChild);while(streamEl.children.length>9)streamEl.removeChild(streamEl.lastChild);}
  function render(){nodes.forEach(function(n){$(".pods",n).innerHTML=""});
    pods.forEach(function(p){var el=document.createElement("button");el.type="button";
      el.className="pod"+(p.state==="Pending"?" booting":"");
      el.innerHTML='<span class="pid">'+p.id.slice(0,17)+'</span><span class="ps">'+p.state+'</span>';
      el.addEventListener("click",function(){evict(p)});p.el=el;$(".pods",nodes[p.node]).appendChild(el);});paint();}
  function schedule(){var node=least();var p={id:id(),node:node,state:"Pending"};pods.push(p);render();
    ev("", {t:"Scheduled",c:"g"}, 'replacement on node-'+(node+1));
    setTimeout(function(){p.state="Running";if(p.el){p.el.classList.remove("booting");var ps=$(".ps",p.el);ps.textContent="Running";ps.style.color="var(--color-ok)";}
      paint();ev("hl",{t:"Ready",c:"g"},'deployment '+ready()+'/'+DESIRED+' ready');},1150);}
  function evict(p){if(p.state==="terminating")return;p.state="terminating";if(p.el)p.el.classList.add("dying");
    ev("",{t:"Killing",c:"w"},'pod '+p.id.slice(0,17));paint();
    setTimeout(function(){pods=pods.filter(function(x){return x!==p});render();
      if(pods.filter(function(x){return x.state!=="terminating"}).length<DESIRED){
        ev("",{t:"ReplicaSet",c:"k"},'current 1, desired 2');schedule();}},340);}
  function reset(){pods=[{id:id(),node:0,state:"Running"},{id:id(),node:1,state:"Running"}];render();}
  $("#reset").addEventListener("click",reset);
  $("#run").addEventListener("click",function(){document.getElementById("cluster").scrollIntoView({behavior:reduce?"auto":"smooth",block:"center"});
    setTimeout(function(){var p=pods.filter(function(x){return x.state==="Running"})[0];if(p)evict(p)},reduce?0:600);});
  reset();
})();

/* ---------- launch gate (control-plane boot) ---------- */
(function(){
  var gate=$("#gate");if(!gate)return;
  if(reduce){gate.classList.add("gone");setTimeout(function(){gate.remove()},50);return;}
  var boot=$("#boot"),bar=$("#gbar"),done=false;
  var lines=[
    '<span class="p">$</span> kubectl cluster-info',
    '<span class="b">control plane</span> running',
    '<span class="p">$</span> kubectl get nodes',
    'node-1 node-2 node-3  <span class="ok">Ready</span>',
    '<span class="p">$</span> kubectl apply -f deployment.yml',
    'deployment/marksync <span class="ok">created</span>',
    'waiting for rollout  <span class="ok">2/2 ready</span>'
  ];
  var i=0;function next(){if(i<lines.length){boot.innerHTML+=lines[i]+"<br>";i++;setTimeout(next,230)}}
  setTimeout(next,220);
  var start=null,DUR=1950;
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
HTML = HTML.replace("__SG__", SG).replace("__JB__", JB)
out = pathlib.Path("/home/claude/dev/projects/tp4-k8s.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
