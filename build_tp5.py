#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
GE = b64("geist.woff2")
GM = b64("geist-mono.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ecommerce, static analysis</title>
<meta name="description" content="A SonarQube static-analysis gate on a vulnerable e-commerce service: five findings, their CWEs, and the vulnerable-to-fixed diff that turns the gate green.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep scan streaks diagonal and off the code panels */
@font-face{font-family:"Geist";src:url(data:font/woff2;base64,__GE__) format("woff2");font-weight:100 900;font-display:swap;font-style:normal}
@font-face{font-family:"Geist Mono";src:url(data:font/woff2;base64,__GM__) format("woff2");font-weight:100 900;font-display:swap;font-style:normal}

:root{
  --color-void:oklch(17% 0.012 243);
  --color-panel:oklch(21% 0.014 243);
  --color-panel-2:oklch(24% 0.016 243);
  --color-rail:oklch(28% 0.018 243);
  --color-line:oklch(32% 0.02 243);
  --color-ink:oklch(95% 0.008 240);
  --color-ink-2:oklch(74% 0.015 242);
  --color-muted:oklch(60% 0.018 243);
  --color-cyan:oklch(81% 0.12 202);
  --color-cyan-2:oklch(72% 0.13 215);
  --color-crit:oklch(64% 0.2 22);
  --color-high:oklch(74% 0.16 52);
  --color-med:oklch(83% 0.13 92);
  --color-pass:oklch(77% 0.15 153);
  --color-on-cyan:oklch(18% 0.02 240);
  --color-del:oklch(64% 0.2 22 / 0.16);
  --color-add:oklch(77% 0.15 153 / 0.15);
  --color-cyan-soft:oklch(81% 0.12 202 / 0.14);
  --color-crit-soft:oklch(64% 0.2 22 / 0.16);
  --color-pass-soft:oklch(77% 0.15 153 / 0.16);
  --font-display:"Geist",system-ui,sans-serif;
  --font-mono:"Geist Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;--s9:96px;
  --maxw:1340px;
}
*{box-sizing:border-box}
html,body{overflow-x:clip}
html{background:var(--color-void)}
body{margin:0;background:var(--color-void);color:var(--color-ink);
  font-family:var(--font-display);font-weight:400;font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased}
::selection{background:var(--color-cyan);color:var(--color-on-cyan)}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:var(--color-rail);border:3px solid var(--color-void)}
::-webkit-scrollbar-track{background:var(--color-void)}

#bg{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 var(--s6)}
@media(max-width:620px){.wrap{padding:0 var(--s4)}}

/* gate bar */
.gatebar{position:sticky;top:0;z-index:8;background:var(--color-void);border-bottom:1px solid var(--color-line)}
.gatebar .in{max-width:var(--maxw);margin:0 auto;padding:var(--s3) var(--s6);display:flex;align-items:center;gap:var(--s4)}
.proj{display:flex;align-items:center;gap:var(--s3);font-weight:600;letter-spacing:-0.01em}
.proj .sq{width:24px;height:24px;border:2px solid var(--color-cyan);transform:rotate(45deg)}
.metrics{margin-left:auto;display:flex;gap:var(--s2);align-items:center}
.gpill{font-family:var(--font-mono);font-size:12px;padding:var(--s1) var(--s3);border:1px solid var(--color-line);
  color:var(--color-ink-2);display:flex;gap:var(--s2);align-items:center;white-space:nowrap}
.gpill b{color:var(--color-ink);font-weight:500}
.gpill.gate{border-color:var(--color-crit);color:var(--color-crit)}
.gpill.gate b{color:var(--color-crit)}
.gpill.gate.ok{border-color:var(--color-pass);color:var(--color-pass)}
.gpill.gate.ok b{color:var(--color-pass)}
.rating{width:18px;height:18px;display:grid;place-items:center;font-family:var(--font-mono);font-size:11px;font-weight:600;
  background:var(--color-crit);color:var(--color-on-cyan)}
.rating.a{background:var(--color-pass)}
@media(max-width:920px){.metrics .gpill:nth-child(n+3){display:none}}
@media(max-width:560px){.metrics .gpill:nth-child(n+2){display:none}}

/* hero */
.hero{padding:var(--s8) 0 var(--s5)}
.hero h1{font-size:clamp(2.1rem,4.4vw,3.4rem);font-weight:600;line-height:1.03;letter-spacing:-0.025em;margin:0;max-width:17ch;text-wrap:balance}
.hero p{margin:var(--s4) 0 0;max-width:56ch;color:var(--color-ink-2);font-size:1.06rem}
.hero .row{display:flex;gap:var(--s3);margin-top:var(--s5);flex-wrap:wrap;align-items:center}
.btn{font-family:var(--font-display);font-size:14.5px;font-weight:500;padding:12px 20px;cursor:pointer;
  border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);letter-spacing:-0.01em}
.btn:hover{border-color:var(--color-cyan);color:var(--color-cyan)}
.btn:focus-visible{outline:2px solid var(--color-cyan);outline-offset:3px}
.btn:active{transform:translateY(1px)}
.btn:disabled{opacity:0.45;cursor:not-allowed}
.btn.primary{background:var(--color-cyan);border-color:var(--color-cyan);color:var(--color-on-cyan);font-weight:600}
.btn.primary:hover{background:var(--color-cyan-2);border-color:var(--color-cyan-2);color:var(--color-on-cyan)}
.hero .note{font-family:var(--font-display);font-size:13px;color:var(--color-muted)}
.hero .note b{color:var(--color-cyan);font-weight:500}

/* inspector grid */
.insp{display:grid;grid-template-columns:320px 1fr 300px;gap:var(--s4);margin-top:var(--s6);align-items:start}
.panel{background:var(--color-panel);border:1px solid var(--color-line);color:var(--color-ink)}
.phead{display:flex;align-items:center;gap:var(--s3);padding:var(--s3) var(--s4);border-bottom:1px solid var(--color-line)}
.phead h2,.phead h3{margin:0;font-size:13.5px;font-weight:500;letter-spacing:-0.01em;color:var(--color-ink)}
.phead .cnt{margin-left:auto;font-family:var(--font-mono);font-size:12px;color:var(--color-muted)}

/* findings rail */
.finds{display:flex;flex-direction:column}
.find{display:grid;grid-template-columns:auto 1fr;gap:var(--s3);padding:var(--s3) var(--s4);
  border-bottom:1px solid var(--color-line);cursor:pointer;text-align:left;background:transparent;border-left:2px solid transparent;width:100%;font-family:inherit}
.find:last-child{border-bottom:0}
.find:hover{background:var(--color-panel-2)}
.find:focus-visible{outline:2px solid var(--color-cyan);outline-offset:-2px}
.find.sel{background:var(--color-panel-2);border-left-color:var(--color-cyan)}
.sev{width:9px;height:9px;border-radius:50%;margin-top:var(--s1)}
.sev.crit{background:var(--color-crit)}.sev.high{background:var(--color-high)}.sev.med{background:var(--color-med)}
.find .ft{font-size:14px;font-weight:500;color:var(--color-ink);line-height:1.25}
.find .fm{font-family:var(--font-mono);font-size:11.5px;color:var(--color-muted);margin-top:var(--s1);display:flex;gap:var(--s2);flex-wrap:wrap}
.find .fm .cwe{color:var(--color-cyan-2)}
.find.fixed .ft{color:var(--color-muted)}
.find.fixed .sev{background:var(--color-pass)}
.find .res{display:none;font-family:var(--font-mono);font-size:11px;color:var(--color-pass);margin-top:var(--s1)}
.find.fixed .res{display:block}

/* code panel */
.codewrap .phead .fn{font-family:var(--font-mono);font-size:12.5px;color:var(--color-ink-2)}
.toggle{margin-left:auto;display:flex;border:1px solid var(--color-line)}
.toggle button{font-family:var(--font-mono);font-size:11.5px;padding:var(--s1) var(--s3);background:transparent;color:var(--color-muted);
  border:0;cursor:pointer}
.toggle button:focus-visible{outline:2px solid var(--color-cyan);outline-offset:-2px}
.toggle button.on{color:var(--color-ink)}
.toggle button.on.vuln{color:var(--color-crit);box-shadow:inset 0 -2px 0 var(--color-crit)}
.toggle button.on.fix{color:var(--color-pass);box-shadow:inset 0 -2px 0 var(--color-pass)}
.code{font-family:var(--font-mono);font-size:12.5px;line-height:1.7;padding:var(--s3) 0;overflow-x:auto}
.cl{display:grid;grid-template-columns:38px 16px 1fr;white-space:pre}
.cl .ln{color:var(--color-muted);text-align:right;padding-right:var(--s3);-webkit-user-select:none;user-select:none}
.cl .gut{color:var(--color-muted);text-align:center}
.cl .tx{color:var(--color-ink-2)}
.cl.del{background:var(--color-del)}
.cl.del .gut{color:var(--color-crit)}
.cl.del .tx{color:var(--color-ink)}
.cl.add{background:var(--color-add)}
.cl.add .gut{color:var(--color-pass)}
.cl.add .tx{color:var(--color-ink)}
.cl .kw{color:var(--color-cyan-2)}
.cl .str{color:var(--color-med)}
.codefoot{padding:var(--s3) var(--s4);border-top:1px solid var(--color-line);font-family:var(--font-mono);
  font-size:11.5px;color:var(--color-muted);display:flex;gap:var(--s3);align-items:center;flex-wrap:wrap}

/* detail panel */
.detail .pbody{padding:var(--s4)}
.detail .cweid{font-family:var(--font-mono);font-size:12px;color:var(--color-cyan-2)}
.detail h3.dt{font-size:1.05rem;font-weight:600;margin:var(--s2) 0 var(--s3);letter-spacing:-0.015em}
.detail .sevrow{display:flex;align-items:center;gap:var(--s2);font-family:var(--font-mono);font-size:12px;margin-bottom:var(--s4)}
.detail p{margin:0 0 var(--s4);color:var(--color-ink-2);font-size:0.94rem}
.detail .fixbox{border-top:1px solid var(--color-line);padding-top:var(--s4)}
.detail .fixbox .lab{font-family:var(--font-mono);font-size:11px;color:var(--color-pass);margin-bottom:var(--s2)}
.detail .fixbox p{margin:0;font-size:0.92rem;color:var(--color-ink)}
@media(max-width:1060px){.insp{grid-template-columns:1fr 1fr}.codewrap{grid-column:span 2}}
@media(max-width:760px){.insp{grid-template-columns:1fr}.codewrap{grid-column:auto}}

/* lower deck */
.deck{display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);margin-top:var(--s4)}
.deck h2{margin:0 0 var(--s4);font-size:1.15rem;font-weight:600;letter-spacing:-0.015em}
.bars{display:flex;flex-direction:column;gap:var(--s3)}
.bar{display:grid;grid-template-columns:72px 1fr 28px;gap:var(--s3);align-items:center;font-family:var(--font-mono);font-size:12px}
.bar .nm{color:var(--color-ink-2)}
.bar .track{height:8px;background:var(--color-panel-2);border:1px solid var(--color-line);overflow:hidden}
.bar .fill{height:100%;transform-origin:left;transition:transform .6s ease}
.bar .fill.crit{background:var(--color-crit)}.bar .fill.high{background:var(--color-high)}.bar .fill.med{background:var(--color-med)}
.bar .vv{text-align:right;color:var(--color-ink)}
.scan{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--color-line)}
.sc{padding:var(--s4);border-right:1px solid var(--color-line);background:var(--color-panel)}
.sc:last-child{border-right:0}
.sc .sn{font-family:var(--font-mono);font-size:11px;color:var(--color-muted)}
.sc .st{font-weight:500;font-size:14px;margin-top:var(--s2)}
.sc .sd{font-family:var(--font-mono);font-size:10.5px;color:var(--color-ink-2);margin-top:var(--s2)}
.sc.gated{opacity:0.5}
.sc.gated .st::after{content:" locked";color:var(--color-crit);font-family:var(--font-mono);font-size:11px}
.sc.open .st::after{content:" ready";color:var(--color-pass);font-family:var(--font-mono);font-size:11px}
@media(max-width:900px){.deck{grid-template-columns:1fr}}

footer{padding:var(--s7) 0;border-top:1px solid var(--color-line);color:var(--color-muted);font-family:var(--font-mono);font-size:12px;margin-top:var(--s7)}
footer .wrap{display:flex;gap:var(--s4);flex-wrap:wrap;align-items:baseline}
footer b{color:var(--color-ink-2);font-weight:400}

.no-js .reveal{opacity:1;transform:none}
.js .reveal{opacity:0;transform:translateY(12px)}
.js .reveal.in{opacity:1;transform:none;transition:opacity .55s ease,transform .55s ease}

.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:50;background:var(--color-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transition:opacity .5s ease;pointer-events:none}
.gatewrap{width:min(560px,88vw);font-family:var(--font-mono)}
.gboot{font-size:13px;line-height:1.9;color:var(--color-ink-2);min-height:150px}
.gboot .p{color:var(--color-muted)}.gboot .r{color:var(--color-crit)}.gboot .c{color:var(--color-cyan)}
.gbar{height:2px;background:var(--color-rail);margin-top:var(--s4);overflow:hidden}
.gbar i{display:block;height:100%;background:var(--color-cyan);transform:scaleX(0);transform-origin:left}
.gskip{margin-top:var(--s3);font-size:11px;color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){.js .reveal{opacity:1;transform:none}#gate{display:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">

<div class="gatebar">
  <div class="in">
    <div class="proj"><span class="sq"></span>ecommerce</div>
    <div class="metrics">
      <span class="gpill gate" id="gate-pill"><span>Quality Gate</span><b id="gate-state">FAILED</b></span>
      <span class="gpill">Vulnerabilities <b id="vuln-n">5</b></span>
      <span class="gpill">Security <span class="rating" id="rating">E</span></span>
      <span class="gpill">scanner <b>SonarQube</b></span>
    </div>
  </div>
</div>

<main>
  <div class="wrap">
    <div class="hero">
      <h1 class="reveal">Five flaws between commit and deploy.</h1>
      <p class="reveal">A static scan reads the e-commerce service and blocks the gate. Each finding carries a CWE and a one-line fix.</p>
      <div class="row reveal">
        <button class="btn primary" id="applyfix" type="button">Apply the fixes</button>
        <button class="btn" id="revert" type="button" disabled>Revert</button>
        <span class="note">on fix, the gate turns <b>green</b> and the deploy stage runs</span>
      </div>
    </div>

    <div class="insp">

      <div class="panel finds reveal" id="findpanel">
        <div class="phead"><h2>Findings</h2><span class="cnt" id="findcnt">5 open</span></div>
        <div id="findlist"></div>
      </div>

      <div class="panel codewrap reveal" id="cluster">
        <div class="phead"><h3 class="fn" id="codefile">server.js</h3>
          <div class="toggle" role="group" aria-label="code view">
            <button id="tv" class="on vuln" type="button">vulnerable</button>
            <button id="tf" type="button">fixed</button>
          </div>
        </div>
        <div class="code" id="code"></div>
        <div class="codefoot"><span id="codemeta">CWE</span></div>
      </div>

      <div class="panel detail reveal">
        <div class="phead"><h3>Finding</h3></div>
        <div class="pbody">
          <div class="cweid" id="d-cwe">CWE-89</div>
          <h3 class="dt" id="d-title">SQL Injection</h3>
          <div class="sevrow"><span class="sev crit" id="d-sevdot"></span><span id="d-sev">Critical</span></div>
          <p id="d-desc"></p>
          <div class="fixbox"><div class="lab">the fix</div><p id="d-fix"></p></div>
        </div>
      </div>

    </div>

    <div class="deck">
      <div>
        <h2 class="reveal">Severity, before and after</h2>
        <div class="bars reveal">
          <div class="bar"><span class="nm">Critical</span><span class="track"><span class="fill crit" id="b-crit"></span></span><span class="vv" id="v-crit">2</span></div>
          <div class="bar"><span class="nm">High</span><span class="track"><span class="fill high" id="b-high"></span></span><span class="vv" id="v-high">2</span></div>
          <div class="bar"><span class="nm">Medium</span><span class="track"><span class="fill med" id="b-med"></span></span><span class="vv" id="v-med">1</span></div>
        </div>
      </div>
      <div>
        <h2 class="reveal">Scan pipeline</h2>
        <div class="scan reveal">
          <div class="sc open"><div class="sn">01</div><div class="st">test</div><div class="sd">node -c server.js</div></div>
          <div class="sc open"><div class="sn">02</div><div class="st">sonarqube-check</div><div class="sd">quality gate wait</div></div>
          <div class="sc gated" id="deploystage"><div class="sn">03</div><div class="st">deploy</div><div class="sd">on gate pass</div></div>
        </div>
      </div>
    </div>
  </div>
</main>

<footer>
  <div class="wrap"><b>ecommerce-vuln</b><span>express, mysql2, bcrypt</span><span>SonarQube static analysis</span><span>5 CWE findings</span></div>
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

/* ---------- background: scanner glow sweeping down (soft bands, no lines) ---------- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H;
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);
    cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}
  resize();addEventListener("resize",resize,{passive:true});var raf=null;
  var bands=[{off:0.00,sp:0.9,h:0.34,c:"--color-cyan",a:0.26},
             {off:0.26,sp:0.62,h:0.42,c:"--color-cyan-2",a:0.18},
             {off:0.50,sp:1.15,h:0.30,c:"--color-cyan",a:0.22},
             {off:0.72,sp:0.78,h:0.40,c:"--color-cyan-2",a:0.16},
             {off:0.90,sp:1.35,h:0.26,c:"--color-cyan",a:0.20}];
  function band(b,t){
    var span=1.5,y=(((t*0.00006*b.sp)+b.off)%span)-0.25;
    var cy=y*H,bh=b.h*H,top=cy-bh/2;
    var g=ctx.createLinearGradient(0,top,0,top+bh),c=col(b.c);
    g.addColorStop(0,"transparent");g.addColorStop(0.5,c);g.addColorStop(1,"transparent");
    ctx.globalAlpha=b.a;ctx.fillStyle=g;ctx.fillRect(0,top,W,bh);
  }
  function frame(t){
    ctx.clearRect(0,0,W,H);
    for(var i=0;i<bands.length;i++)band(bands[i],t);
    ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);
  }
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---------- reveal ---------- */
(function(){var els=$$(".reveal");
  if(reduce||!("IntersectionObserver" in window)){els.forEach(function(e){e.classList.add("in")});return;}
  var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{threshold:0.1});
  els.forEach(function(e){io.observe(e)});})();

/* ---------- findings data (real server.js) ---------- */
var F=[
 {cwe:"CWE-798",title:"Hardcoded credentials",sev:"crit",sevl:"Critical",file:"server.js",line:13,
  desc:"The database password is committed in source. Anyone with repository access reads it, and it cannot be rotated without a code change.",
  fix:"Read the password from process.env.DB_PASSWORD; keep secrets out of the tree.",
  start:13,
  code:[
   {k:"ctx",t:"const db = mysql.createConnection({"},
   {k:"ctx",t:"  host: 'localhost',"},
   {k:"del",t:"  password: 'password123',"},
   {k:"add",t:"  host: process.env.DB_HOST || 'localhost',"},
   {k:"add",t:"  password: process.env.DB_PASSWORD,"},
   {k:"ctx",t:"  database: 'ecommerce'"},
   {k:"ctx",t:"});"}
  ]},
 {cwe:"CWE-89",title:"SQL injection",sev:"crit",sevl:"Critical",file:"server.js",line:25,
  desc:"User input is concatenated straight into the SQL string, so a crafted username or password rewrites the query and bypasses the login.",
  fix:"Use a parameterized query with ? placeholders; verify the password with bcrypt.compare.",
  start:25,
  code:[
   {k:"del",t:"const query = \"SELECT * FROM users WHERE username='\" + username +"},
   {k:"del",t:"              \"' AND password='\" + password + \"'\";"},
   {k:"del",t:"db.execute(query, (err, results) => {"},
   {k:"add",t:"const query = \"SELECT * FROM users WHERE username=?\";"},
   {k:"add",t:"db.execute(query, [username], async (err, results) => {"},
   {k:"add",t:"  const match = await bcrypt.compare(password, results[0].password);"}
  ]},
 {cwe:"CWE-22",title:"Path traversal",sev:"high",sevl:"High",file:"server.js",line:40,
  desc:"The requested filename is joined to the uploads path with no checks, so ../ segments reach files outside the folder.",
  fix:"Whitelist the filename, resolve the absolute path, and confirm it stays inside the uploads directory.",
  start:40,
  code:[
   {k:"ctx",t:"const filename = req.query.name;"},
   {k:"del",t:"const filepath = path.join(__dirname, 'uploads', filename);"},
   {k:"add",t:"if (!/^[a-zA-Z0-9._-]+$/.test(filename))"},
   {k:"add",t:"  return res.status(400).json({ error: 'Invalid filename' });"},
   {k:"add",t:"const uploadsDir = path.resolve(path.join(__dirname, 'uploads'));"},
   {k:"add",t:"const filepath = path.resolve(path.join(uploadsDir, filename));"},
   {k:"add",t:"if (!filepath.startsWith(uploadsDir))"},
   {k:"add",t:"  return res.status(403).json({ error: 'Access denied' });"}
  ]},
 {cwe:"CWE-327",title:"Weak password hashing (MD5)",sev:"high",sevl:"High",file:"server.js",line:53,
  desc:"Passwords are hashed with MD5, which is fast and unsalted. A leaked table is cracked with commodity hardware in minutes.",
  fix:"Hash with bcrypt (work factor 10) and enforce a minimum password length.",
  start:53,
  code:[
   {k:"del",t:"const hashedPassword = crypto.createHash('md5')"},
   {k:"del",t:"                             .update(password)"},
   {k:"del",t:"                             .digest('hex');"},
   {k:"add",t:"if (!password || password.length < 8)"},
   {k:"add",t:"  return res.status(400).json({ error: 'min 8 characters' });"},
   {k:"add",t:"const hashedPassword = await bcrypt.hash(password, 10);"}
  ]},
 {cwe:"CWE-20",title:"Missing input validation",sev:"med",sevl:"Medium",file:"server.js",line:68,
  desc:"The price-update route trusts the body as-is, so a negative or non-numeric price, or a bad product id, reaches the database.",
  fix:"Validate that the id is a positive integer and the price is a number within an accepted range.",
  start:68,
  code:[
   {k:"ctx",t:"const productId = req.body.productId;"},
   {k:"ctx",t:"const newPrice = req.body.price;"},
   {k:"add",t:"if (!Number.isInteger(productId) || productId <= 0)"},
   {k:"add",t:"  return res.status(400).json({ error: 'Invalid product ID' });"},
   {k:"add",t:"if (typeof newPrice !== 'number' || newPrice < 0)"},
   {k:"add",t:"  return res.status(400).json({ error: 'Invalid price' });"},
   {k:"ctx",t:"const query = \"UPDATE products SET price=? WHERE id=?\";"}
  ]}
];

var state={sel:0,mode:"vuln",fixed:false};
function esc(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function hi(s){return esc(s).replace(/('[^']*'|"[^"]*")|\b(const|await|async|return|if|typeof|new|function|require)\b/g,function(m,str,kw){return str?'<span class="str">'+str+'</span>':'<span class="kw">'+kw+'</span>'})}

function renderList(){
  var box=$("#findlist");box.innerHTML="";
  F.forEach(function(f,i){
    var b=document.createElement("button");b.type="button";
    b.className="find"+(i===state.sel?" sel":"")+(state.fixed?" fixed":"");
    b.innerHTML='<span class="sev '+f.sev+'"></span><span><span class="ft">'+f.title+'</span>'+
      '<span class="fm"><span class="cwe">'+f.cwe+'</span><span>'+f.file+':'+f.line+'</span><span>'+f.sevl+'</span></span>'+
      '<span class="res">resolved</span></span>';
    b.addEventListener("click",function(){state.sel=i;render()});
    box.appendChild(b);
  });
}
function renderCode(){
  var f=F[state.sel],box=$("#code"),mode=state.fixed?"fix":state.mode;box.innerHTML="";
  var n=f.start;
  f.code.forEach(function(l){
    if(mode==="vuln"&&l.k==="add")return;
    if(mode==="fix"&&l.k==="del")return;
    var cls=l.k==="del"?"del":l.k==="add"?"add":"";
    var g=l.k==="del"?"-":l.k==="add"?"+":"";
    var row=document.createElement("div");row.className="cl"+(cls?" "+cls:"");
    row.innerHTML='<span class="ln">'+(n++)+'</span><span class="gut">'+g+'</span><span class="tx">'+hi(l.t)+'</span>';
    box.appendChild(row);
  });
  $("#codefile").textContent=f.file;
  $("#codemeta").textContent=f.cwe+"  ·  line "+f.line;
  $("#tv").classList.toggle("on",mode==="vuln");$("#tf").classList.toggle("on",mode==="fix");
}
function renderDetail(){
  var f=F[state.sel];
  $("#d-cwe").textContent=f.cwe;$("#d-title").textContent=f.title;
  $("#d-sev").textContent=f.sevl;$("#d-sevdot").className="sev "+f.sev;
  $("#d-desc").textContent=f.desc;$("#d-fix").textContent=f.fix;
}
function renderGate(){
  var g=state.fixed;
  $("#gate-state").textContent=g?"PASSED":"FAILED";
  $("#gate-pill").classList.toggle("ok",g);
  $("#vuln-n").textContent=g?"0":"5";
  var r=$("#rating");r.textContent=g?"A":"E";r.classList.toggle("a",g);
  $("#findcnt").textContent=g?"0 open":"5 open";
  var sc=g?0:1;
  $("#b-crit").style.transform="scaleX("+(g?0:1)+")";
  $("#b-high").style.transform="scaleX("+(g?0:1)+")";
  $("#b-med").style.transform="scaleX("+(g?0:0.5)+")";
  $("#v-crit").textContent=g?"0":"2";$("#v-high").textContent=g?"0":"2";$("#v-med").textContent=g?"0":"1";
  $("#deploystage").className="sc "+(g?"open":"gated");
  $("#applyfix").disabled=g;$("#revert").disabled=!g;
}
function render(){renderList();renderCode();renderDetail();renderGate();}

$("#tv").addEventListener("click",function(){state.mode="vuln";if(!state.fixed)renderCode()});
$("#tf").addEventListener("click",function(){state.mode="fix";if(!state.fixed)renderCode()});
$("#applyfix").addEventListener("click",function(){state.fixed=true;state.mode="fix";render();});
$("#revert").addEventListener("click",function(){state.fixed=false;state.mode="vuln";render();});
render();

/* ---------- launch gate (scan boot) ---------- */
(function(){
  var gate=$("#gate");if(!gate)return;
  if(reduce){gate.classList.add("gone");setTimeout(function(){gate.remove()},50);return;}
  var boot=$("#boot"),bar=$("#gbar"),done=false;
  var lines=['<span class="p">$</span> sonar-scanner -Dsonar.projectKey=ecommerce-vuln',
   'indexing <span class="c">1 file</span>, 86 lines',
   'running rules  java/js security profile',
   'analysis report uploaded',
   'quality gate  <span class="r">FAILED</span>',
   '<span class="r">5 vulnerabilities</span>  security rating E'];
  var i=0;function next(){if(i<lines.length){boot.innerHTML+=lines[i]+"<br>";i++;setTimeout(next,240)}}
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
HTML = HTML.replace("__GE__", GE).replace("__GM__", GM)
out = pathlib.Path("/home/claude/dev/projects/tp5-sast.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
