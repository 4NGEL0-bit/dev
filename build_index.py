#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
CP6 = b64("chakra-petch-600.woff2")
CP7 = b64("chakra-petch-700.woff2")
JB  = b64("jetbrains-mono.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>dev: DevOps &amp; DevSecOps · G.M.I</title>
<meta name="description" content="An interactive DevOps and DevSecOps portfolio: two full courses and seven lab project pages covering CI/CD, containers, infrastructure as code, Kubernetes, monitoring, SAST and application security.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep the dual-track glow in the gutters, cards stay opaque */
@font-face{font-family:"Chakra Petch";src:url(data:font/woff2;base64,__CP6__) format("woff2");font-weight:600;font-display:swap;font-style:normal}
@font-face{font-family:"Chakra Petch";src:url(data:font/woff2;base64,__CP7__) format("woff2");font-weight:700;font-display:swap;font-style:normal}
@font-face{font-family:"JetBrains Mono";src:url(data:font/woff2;base64,__JB__) format("woff2");font-weight:100 800;font-display:swap;font-style:normal}
:root{
  --color-void:oklch(15% 0.015 265);
  --color-panel:oklch(19% 0.017 265);
  --color-panel-2:oklch(23% 0.02 265);
  --color-line:oklch(31% 0.022 265);
  --color-line-2:oklch(38% 0.026 265);
  --color-ink:oklch(96% 0.006 265);
  --color-ink-2:oklch(80% 0.013 265);
  --color-muted:oklch(63% 0.016 265);
  --color-ops:oklch(80% 0.14 75);
  --color-sec:oklch(71% 0.19 22);
  --color-ops-soft:oklch(80% 0.14 75 / 0.14);
  --color-sec-soft:oklch(71% 0.19 22 / 0.14);
  --color-code-bg:oklch(12% 0.013 265);
  --color-shadow:oklch(0% 0 0 / 0.5);
  --font-display:"Chakra Petch",system-ui,sans-serif;
  --font-mono:"JetBrains Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;
}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;overflow-x:clip}
html{background:var(--color-void)}
body{background:var(--color-void);color:var(--color-ink);font:16px/1.6 var(--font-display);-webkit-font-smoothing:antialiased}
#bg{position:fixed;inset:0;z-index:0;pointer-events:none}
.wrap{position:relative;z-index:1;max-width:1080px;margin:0 auto;padding:0 var(--s5)}
::selection{background:var(--color-sec);color:var(--color-void)}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:var(--color-line);border:3px solid var(--color-void)}
svg.ic{width:1em;height:1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.12em}

/* topbar */
.top{position:relative;z-index:1;border-bottom:1px solid var(--color-line);background:var(--color-void)}
.topin{max-width:1080px;margin:0 auto;padding:var(--s4) var(--s5);display:flex;align-items:center;gap:var(--s3)}
.brand{display:flex;align-items:center;gap:var(--s3)}
.badge{width:34px;height:34px;border-radius:8px;display:grid;place-items:center;font:700 13px/1 var(--font-display);color:var(--color-void);background:linear-gradient(135deg,var(--color-ops),var(--color-sec))}
.bt{font:700 16px/1 var(--font-display)}
.bt small{display:block;font:500 11px/1.3 var(--font-display);color:var(--color-muted);margin-top:var(--s1)}
.spacer{flex:1}
.ghlink{display:inline-flex;align-items:center;gap:var(--s2);color:var(--color-ink-2);text-decoration:none;border:1px solid var(--color-line);border-radius:8px;padding:var(--s2) var(--s3);font:600 13px/1 var(--font-display);transition:border-color .15s,color .15s}
.ghlink:hover{border-color:var(--color-line-2);color:var(--color-ink)}
.ghlink:focus-visible{outline:2px solid var(--color-sec);outline-offset:2px}

/* hero */
.hero{padding:var(--s8) 0 var(--s6)}
.kick{font:600 12px/1 var(--font-mono);color:var(--color-muted);margin-bottom:var(--s4)}
.h1{font:700 clamp(42px,8vw,82px)/0.98 var(--font-display);letter-spacing:-.02em;margin:0;text-wrap:balance}
.h1 .o{color:var(--color-ops)}.h1 .s{color:var(--color-sec)}
.lede{max-width:60ch;margin:var(--s5) 0 0;font:500 clamp(16px,2.2vw,19px)/1.55 var(--font-display);color:var(--color-ink-2)}
.rule{height:3px;margin:var(--s6) 0 0;border-radius:2px;background:linear-gradient(90deg,var(--color-ops),var(--color-sec));background-size:220% 100%;animation:slide 7s linear infinite}
@keyframes slide{to{background-position:220% 0}}

/* section */
.sec{padding:var(--s7) 0 0}
.sechead{display:flex;align-items:baseline;gap:var(--s3);margin-bottom:var(--s5)}
.sechead h2{margin:0;font:700 22px/1 var(--font-display);letter-spacing:-.01em;text-wrap:balance}
.sechead .n{font:600 12px/1 var(--font-mono);color:var(--color-muted)}

/* course cards */
.courses{display:grid;grid-template-columns:1fr 1fr;gap:var(--s4)}
.course{position:relative;display:block;background:var(--color-panel);border:1px solid var(--color-line);border-radius:12px;padding:var(--s6);text-decoration:none;color:inherit;overflow:clip;transition:border-color .18s,transform .18s}
.course::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--acc)}
.course:hover{transform:translateY(-3px);border-color:var(--color-line-2)}
.course:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.course:active,.lab:active,.ghlink:active{transform:translateY(0)}
.course.ops{--acc:var(--color-ops)}.course.sec{--acc:var(--color-sec)}
.ctag{font:600 12px/1 var(--font-display);color:var(--acc);margin-bottom:var(--s3)}
.course h3{margin:0;font:700 26px/1.05 var(--font-display);letter-spacing:-.01em;text-wrap:balance}
.course p{margin:var(--s3) 0 var(--s5);color:var(--color-ink-2);font-size:15px;line-height:1.55}
.chips{display:flex;flex-wrap:wrap;gap:var(--s2)}
.chip{font:600 11.5px/1 var(--font-display);color:var(--color-ink-2);background:var(--color-code-bg);border:1px solid var(--color-line);border-radius:6px;padding:var(--s1) var(--s2)}
.go{display:inline-flex;align-items:center;gap:var(--s2);margin-top:var(--s5);font:600 14px/1 var(--font-display);color:var(--acc)}
.go svg{transition:transform .18s}
.course:hover .go svg{transform:translateX(4px)}

/* lab grid */
.labs{display:grid;grid-template-columns:repeat(auto-fill,minmax(258px,1fr));gap:var(--s4)}
.lab{position:relative;display:block;background:var(--color-panel);border:1px solid var(--color-line);border-radius:10px;padding:var(--s5);text-decoration:none;color:inherit;transition:border-color .18s,transform .18s,background .18s}
.lab:hover{transform:translateY(-3px);border-color:var(--color-line-2);background:var(--color-panel-2)}
.lab:focus-visible{outline:2px solid var(--color-ops);outline-offset:2px}
.labtop{display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--s3)}
.labn{font:600 12px/1 var(--font-mono);color:var(--color-ops)}
.labk{font:500 11px/1 var(--font-mono);color:var(--color-muted)}
.lab h3{margin:0 0 var(--s2);font:700 18px/1.1 var(--font-display);letter-spacing:-.01em;text-wrap:balance}
.lab p{margin:0 0 var(--s4);color:var(--color-ink-2);font-size:13.5px;line-height:1.5}
.lab .chips .chip{font-size:10.5px;padding:var(--s1) var(--s2)}

/* footer */
.foot{margin-top:var(--s8);padding:var(--s6) 0;border-top:1px solid var(--color-line);display:flex;flex-wrap:wrap;gap:var(--s3);align-items:center;color:var(--color-muted);font:500 13px/1.5 var(--font-mono)}
.foot .sig{color:var(--color-ink-2)}
.foot .sep{width:4px;height:4px;border-radius:50%;background:var(--color-line-2)}
.foot a{color:var(--color-ink-2);text-decoration:none;border-bottom:1px solid var(--color-line)}
.foot a:hover{color:var(--color-ink)}

@media(max-width:760px){.courses{grid-template-columns:1fr}.bt small{display:none}}

/* launch gate */
.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:60;background:var(--color-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transition:opacity .5s ease;pointer-events:none}
.gatewrap{display:flex;flex-direction:column;align-items:center;text-align:center}
.gword{margin:0;font:700 clamp(68px,18vw,150px)/0.9 var(--font-display);letter-spacing:-.02em;min-height:1.1em}
.gword .o{color:var(--color-ops)}.gword .s{color:var(--color-sec)}
.gword .car{color:var(--color-ink-2);font-weight:600;animation:gcar 1s steps(2) infinite}
@keyframes gcar{50%{opacity:0}}
.gbar{height:2px;width:min(340px,70vw);background:var(--color-line);margin-top:var(--s6);overflow:clip}
.gbar i{display:block;height:100%;width:100%;background:linear-gradient(90deg,var(--color-ops),var(--color-sec));transform:scaleX(0);transform-origin:left}
.gskip{margin-top:var(--s4);font:500 11px/1 var(--font-mono);color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){.rule{animation:none}.gword .car{animation:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>

<header class="top">
  <div class="topin">
    <div class="brand"><span class="badge">dev</span><div class="bt">dev<small>DevOps and DevSecOps</small></div></div>
    <div class="spacer"></div>
    <a class="ghlink" href="https://github.com/4NGEL0-bit/dev" target="_blank" rel="noopener"><svg class="ic" aria-hidden="true" viewBox="0 0 24 24"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.3 4.3 0 0 0-.1-3.2s-1-.3-3.4 1.3a11.7 11.7 0 0 0-6 0C7.3 2.3 6.3 2.6 6.3 2.6a4.3 4.3 0 0 0-.1 3.2A4.6 4.6 0 0 0 5 9c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/></svg>Repository</a>
  </div>
</header>

<div class="wrap">
  <section class="hero">
    <div class="kick">one application, carried from a commit to a hardened release</div>
    <h1 class="h1"><span class="o">DevOps</span> &amp; <span class="s">DevSecOps</span></h1>
    <p class="lede">Two interactive courses and seven lab pages, tracing one delivery chain from commit to hardened release.</p>
    <div class="rule"></div>
  </section>

  <section class="sec">
    <div class="sechead"><h2>Courses</h2><span class="n">02</span></div>
    <div class="courses">
      <a class="course ops" href="projects/devops-course.html">
        <div class="ctag">interactive course</div>
        <h3>DevOps</h3>
        <p>CI/CD, containers, infrastructure as code, orchestration and observability, taught through concept lessons, hands-on exercises and a tiered quiz.</p>
        <div class="chips"><span class="chip">CI/CD</span><span class="chip">Docker</span><span class="chip">Terraform</span><span class="chip">Kubernetes</span><span class="chip">Observability</span></div>
        <span class="go">Open course <svg class="ic" aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>
      </a>
      <a class="course sec" href="projects/devsecops-course.html">
        <div class="ctag">interactive course</div>
        <h3>DevSecOps</h3>
        <p>Security built into the pipeline: shift-left, SAST and SCA, secrets, supply-chain and secure coding, with the same hands-on practice and assessment.</p>
        <div class="chips"><span class="chip">Shift-left</span><span class="chip">SAST</span><span class="chip">SCA</span><span class="chip">Secrets</span><span class="chip">Supply chain</span><span class="chip">OWASP</span></div>
        <span class="go">Open course <svg class="ic" aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>
      </a>
    </div>
  </section>

  <section class="sec">
    <div class="sechead"><h2>Labs</h2><span class="n">07</span></div>
    <div class="labs">
      <a class="lab" href="projects/tp1-pipeline.html"><div class="labtop"><span class="labn">TP1</span><span class="labk">CI pipeline</span></div><h3>Build, test, package</h3><p>A GitLab pipeline that installs, syntax-checks, tests and packages the app on every push.</p><div class="chips"><span class="chip">GitLab CI</span><span class="chip">Docker</span><span class="chip">Node</span></div></a>
      <a class="lab" href="projects/tp2-terraform.html"><div class="labtop"><span class="labn">TP2</span><span class="labk">infrastructure as code</span></div><h3>Terraform on AWS</h3><p>Terraform provisions the server on AWS from four files, drawn as a dimensioned plan.</p><div class="chips"><span class="chip">Terraform</span><span class="chip">AWS</span><span class="chip">EC2</span></div></a>
      <a class="lab" href="projects/tp3-ci-aws.html"><div class="labtop"><span class="labn">TP3</span><span class="labk">continuous delivery</span></div><h3>A commit deployed to AWS</h3><p>A pipeline that deploys through Terraform, shown as an audit trail with a manual gate.</p><div class="chips"><span class="chip">GitLab CI</span><span class="chip">Terraform</span><span class="chip">S3 state</span></div></a>
      <a class="lab" href="projects/tp4-k8s.html"><div class="labtop"><span class="labn">TP4</span><span class="labk">orchestration</span></div><h3>Kubernetes control plane</h3><p>A two-replica Deployment that self-heals, with probes and service exposure.</p><div class="chips"><span class="chip">Kubernetes</span><span class="chip">kind</span><span class="chip">probes</span></div></a>
      <a class="lab" href="projects/tp5-sast.html"><div class="labtop"><span class="labn">TP5</span><span class="labk">static analysis</span></div><h3>SAST gate</h3><p>A SonarQube gate on a vulnerable service: five findings, their CWEs, and the fix diff.</p><div class="chips"><span class="chip">SonarQube</span><span class="chip">SAST</span><span class="chip">CWE</span></div></a>
      <a class="lab" href="projects/tp6-zabbix.html"><div class="labtop"><span class="labn">TP6</span><span class="labk">monitoring</span></div><h3>A monitored lab</h3><p>A Zabbix wall: live values, host availability, and a trigger firing and clearing.</p><div class="chips"><span class="chip">Zabbix</span><span class="chip">SNMP</span><span class="chip">triggers</span></div></a>
      <a class="lab" href="projects/marksync.html"><div class="labtop"><span class="labn">APP</span><span class="labk">product page</span></div><h3>marksync</h3><p>A real-time collaborative markdown editor: shared document, live preview and presence over WebSockets.</p><div class="chips"><span class="chip">WebSockets</span><span class="chip">Express</span><span class="chip">CI</span></div></a>
    </div>
  </section>

  <footer class="foot">
    <span class="sig">G.M.I</span><span class="sep"></span><span>2026</span><span class="sep"></span><a href="https://github.com/4NGEL0-bit/dev" target="_blank" rel="noopener">github.com/4NGEL0-bit/dev</a>
  </footer>
</div>

<div id="gate" aria-hidden="true">
  <div class="gatewrap"><h1 class="gword" id="gword" aria-label="dev"></h1><div class="gbar"><i id="gbar"></i></div><div class="gskip">press enter to skip</div></div>
</div>

<script>
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s){return document.querySelector(s)};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}

/* dual-track glow drift (amber + crimson), behind opaque cards */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,blobs=[];
  function build(){blobs=[
    {x:0.14,y:0.22,r:0.5,c:"--color-ops",ph:0.4,vx:7e-4,vy:5e-4},
    {x:0.86,y:0.72,r:0.52,c:"--color-sec",ph:2.1,vx:-6e-4,vy:-7e-4},
    {x:0.5,y:0.5,r:0.42,c:"--color-sec",ph:4.0,vx:5e-4,vy:-5e-4}];}
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}
  resize();build();addEventListener("resize",resize,{passive:true});var raf=null;
  function frame(t){ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation="lighter";var rb=Math.max(W,H),tt=t*0.001;
    for(var i=0;i<blobs.length;i++){var b=blobs[i];b.x+=b.vx;b.y+=b.vy;if(b.x<-.1||b.x>1.1)b.vx*=-1;if(b.y<-.1||b.y>1.1)b.vy*=-1;
      var cx=b.x*W,cy=b.y*H,r=b.r*rb*(1+0.12*Math.sin(tt*0.6+b.ph));
      var g=ctx.createRadialGradient(cx,cy,0,cx,cy,r);g.addColorStop(0,col(b.c));g.addColorStop(0.5,"transparent");g.addColorStop(1,"transparent");
      ctx.globalAlpha=0.1+0.04*Math.sin(tt*0.8+b.ph);ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,r,0,6.283);ctx.fill();}
    ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);}
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* animated accent rule fill-in on the loading bar + launch gate */
(function(){
  var gate=$("#gate");if(!gate)return;
  if(reduce){gate.classList.add("gone");setTimeout(function(){gate.remove()},50);return;}
  var b=$("#gword"),bar=$("#gbar"),done=false,word="dev",i=0;
  function paint(n){var out="";for(var k=0;k<n;k++){var ch=word[k];out+='<span class="'+(k===0?"":(k===1?"o":"s"))+'">'+ch+'</span>';}b.innerHTML=out+'<span class="car">|</span>';}
  function nx(){if(i<=word.length){paint(i);i++;setTimeout(nx,150);}else{paint(word.length);}}
  setTimeout(nx,180);
  var start=null,DUR=1500;
  function finish(){if(done)return;done=true;gate.classList.add("gone");setTimeout(function(){gate.remove()},520);}
  function prog(ts){if(start===null)start=ts;var k=Math.min(1,(ts-start)/DUR);bar.style.transform="scaleX("+k+")";if(k<1&&!done)requestAnimationFrame(prog);else if(!done)setTimeout(finish,240);}
  requestAnimationFrame(prog);
  addEventListener("keydown",function(e){if(e.key==="Enter")finish()});gate.addEventListener("click",finish);
})();
</script>
</body>
</html>
"""
HTML = HTML.replace("__CP6__", CP6).replace("__CP7__", CP7).replace("__JB__", JB)
out = pathlib.Path("/home/claude/dev/index.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
