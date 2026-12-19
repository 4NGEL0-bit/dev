#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
SO = b64("space-grotesk.woff2")
JB = b64("ibm-plex-mono-500.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DevSecOps Lab: Secure the Pipeline</title>
<meta name="description" content="A hands-on DevSecOps course: learn shift-left security, SAST/SCA scanning, secrets management, supply-chain security, secure coding and security observability through concept lessons and interactive practice with real commands.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep the warm drift behind opaque reading panels */
@font-face{font-family:"Space Grotesk";src:url(data:font/woff2;base64,__SO__) format("woff2");font-weight:300 700;font-display:swap;font-style:normal}
@font-face{font-family:"IBM Plex Mono";src:url(data:font/woff2;base64,__JB__) format("woff2");font-weight:400 600;font-display:swap;font-style:normal}
:root{
  --color-void:oklch(15% 0.016 265);
  --color-panel:oklch(19% 0.018 265);
  --color-panel-2:oklch(23% 0.02 265);
  --color-rail:oklch(28% 0.022 265);
  --color-line:oklch(32% 0.024 265);
  --color-ink:oklch(96% 0.006 265);
  --color-ink-2:oklch(77% 0.013 265);
  --color-muted:oklch(62% 0.016 265);
  --color-amber:oklch(74% 0.19 22);
  --color-gold:oklch(80% 0.13 60);
  --color-teal:oklch(80% 0.1 220);
  --color-good:oklch(77% 0.15 150);
  --color-bad:oklch(70% 0.19 36);
  --color-on-amber:oklch(24% 0.06 22);
  --color-amber-soft:oklch(74% 0.19 22 / 0.15);
  --color-good-soft:oklch(77% 0.15 150 / 0.16);
  --color-bad-soft:oklch(70% 0.19 36 / 0.15);
  --color-code-bg:oklch(12% 0.014 265);
  --color-shadow:oklch(0% 0 0 / 0.5);
  --color-scrim:oklch(0% 0 0 / 0.5);
  --color-shadow2:oklch(0% 0 0 / 0.42);
  --tok-key:var(--color-gold);--tok-str:var(--color-good);--tok-num:var(--color-teal);--tok-com:var(--color-muted);
  --font-display:"Space Grotesk",system-ui,sans-serif;
  --font-mono:"IBM Plex Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;
  --topbar:60px;
}
*{box-sizing:border-box}
html,body{margin:0;height:100%;overflow:clip}
html{background:var(--color-void)}
body{background:var(--color-void);color:var(--color-ink);font:15.5px/1.65 var(--font-display);-webkit-font-smoothing:antialiased;letter-spacing:-0.01em}
#bg{position:fixed;inset:0;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1;height:100%;display:flex;flex-direction:column}
::selection{background:var(--color-amber);color:var(--color-on-amber)}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-thumb{background:var(--color-rail);border:3px solid var(--color-void)}
::-webkit-scrollbar-track{background:transparent}
svg.ic{width:1em;height:1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.12em}
code,pre,.mono{font-family:var(--font-mono)}

/* topbar */
.topbar{height:var(--topbar);display:flex;align-items:center;gap:var(--s3);padding:0 var(--s4);flex-shrink:0;
  background:var(--color-void);border-bottom:1px solid var(--color-line);position:relative;z-index:30;box-shadow:0 8px 24px -14px var(--color-shadow2)}
.railtoggle{width:34px;height:34px;display:grid;place-items:center;border-radius:8px;border:1px solid var(--color-line);background:transparent;color:var(--color-ink-2);cursor:pointer;flex-shrink:0}
.railtoggle:hover{color:var(--color-amber);border-color:var(--color-amber)}
.brand{display:flex;align-items:center;gap:var(--s3);font-weight:600;letter-spacing:-0.02em;flex-shrink:0}
.brand .m{width:30px;height:30px;background:var(--color-amber);color:var(--color-on-amber);display:grid;place-items:center;font:700 12px/1 var(--font-mono);border-radius:7px}
.brand .wm small{display:block;font:500 11px/1.3 var(--font-display);color:var(--color-muted);margin-top:2px}
.partnav{display:flex;gap:var(--s2);align-items:center;overflow-x:auto;flex:1;padding:0 var(--s2)}
.partnav::-webkit-scrollbar{display:none}
.pill{flex-shrink:0;padding:var(--s2) var(--s3);border-radius:8px;border:1px solid transparent;background:transparent;color:var(--color-muted);cursor:pointer;font:600 12.5px/1 var(--font-display);white-space:nowrap}
.pill:hover{color:var(--color-ink);background:var(--color-panel-2)}
.pill.active{color:var(--color-on-amber);background:var(--color-amber);font-weight:700}
.pill:focus-visible{outline:2px solid var(--color-amber);outline-offset:2px}
.tright{display:flex;align-items:center;gap:var(--s3);flex-shrink:0;position:relative}
.progresswrap{cursor:pointer}
.no-js .guide{display:none}
.guide{position:absolute;top:46px;right:0;z-index:35;width:min(280px,82vw);background:var(--color-panel);border:1px solid var(--color-line);border-radius:10px;box-shadow:0 20px 52px -18px var(--color-shadow2);padding:var(--s3);transition:opacity .18s,transform .18s}
.js .guide{opacity:0;visibility:hidden;transform:translateY(-6px)}
.js .guide.show{opacity:1;visibility:visible;transform:none}
.guide h4{margin:0 0 var(--s2);font:600 11px/1 var(--font-display);color:var(--color-amber)}
.guide .gi{display:flex;align-items:center;gap:var(--s2);width:100%;text-align:left;background:transparent;border:0;padding:var(--s2);border-radius:7px;cursor:pointer;font:500 12.5px/1.3 var(--font-display);color:var(--color-ink-2)}
.guide .gi:hover{background:var(--color-panel-2);color:var(--color-ink)}
.guide .gi .d{width:7px;height:7px;border-radius:50%;background:var(--color-amber);flex-shrink:0}
.guide .gi:focus-visible{outline:2px solid var(--color-amber);outline-offset:-2px}
.guide .empty{color:var(--color-good);font:500 12.5px/1.4 var(--font-display);text-align:center;padding:var(--s3)}
.progresswrap{display:flex;align-items:center;gap:var(--s2);min-width:120px}
.progressbar{flex:1;height:6px;background:var(--color-rail);border-radius:6px;overflow:hidden}
.progressbar>span{display:block;height:100%;width:100%;background:var(--color-amber);transform:scaleX(0);transform-origin:left;transition:transform .4s ease}
.progresswrap small{font:600 11px/1 var(--font-display);color:var(--color-muted);min-width:30px;text-align:right}
.iconbtn{width:34px;height:34px;display:grid;place-items:center;border-radius:8px;border:1px solid var(--color-line);background:transparent;color:var(--color-ink-2);cursor:pointer;flex-shrink:0;text-decoration:none}
.iconbtn:hover{color:var(--color-amber);border-color:var(--color-amber)}
@media(max-width:900px){.partnav{display:none}.brand .wm{display:none}}

/* stage */
.stage{flex:1;position:relative;min-height:0}
.rail{position:fixed;top:var(--topbar);left:0;bottom:0;width:min(320px,86vw);z-index:40;overflow-y:auto;padding:var(--s4) var(--s3) var(--s7);
  background:var(--color-panel);border-right:1px solid var(--color-line);overscroll-behavior:contain;-webkit-overflow-scrolling:touch;transform:translateX(-102%);transition:transform .32s cubic-bezier(.4,0,.2,1)}
.rail.open{transform:none;box-shadow:24px 0 60px var(--color-shadow)}
.rail .part{font:600 11px/1 var(--font-display);color:var(--color-amber);margin:var(--s5) var(--s3) var(--s2);display:flex;align-items:center;gap:var(--s2)}
.rail .part:first-child{margin-top:var(--s2)}
.rail .part::before{content:"";width:5px;height:5px;border-radius:50%;background:var(--color-amber)}
.rail .mod{font:600 11px/1 var(--font-display);color:var(--color-muted);margin:var(--s3) var(--s3) var(--s1)}
.rail .lesson{display:flex;align-items:center;gap:var(--s3);padding:var(--s2) var(--s3);border-radius:8px;color:var(--color-ink-2);cursor:pointer;font:500 13px/1.3 var(--font-display);width:100%;border:0;background:transparent;text-align:left}
.rail .lesson:hover{color:var(--color-ink);background:var(--color-panel-2)}
.rail .lesson.active{color:var(--color-ink);background:var(--color-amber-soft);box-shadow:inset 2px 0 0 var(--color-amber)}
.rail .lesson:focus-visible{outline:2px solid var(--color-amber);outline-offset:-2px}
.rail .lesson .tick{flex-shrink:0;width:18px;height:18px;border-radius:6px;display:grid;place-items:center;border:1px solid var(--color-rail);color:transparent;font-size:10px}
.rail .lesson.done .tick{background:var(--color-good);border-color:var(--color-good);color:var(--color-on-amber)}
.rail .lesson.active .tick{border-color:var(--color-amber)}
.rail .lesson .num{font:600 10px/1 var(--font-mono);color:var(--color-muted);margin-left:auto}
.rail .lesson.ref .tick{border:0;color:var(--color-amber)}

.reading{height:100%;overflow-y:auto;padding:var(--s7) var(--s6) 112px}
.cinner{max-width:860px;margin:0 auto}
.lhead{position:relative;margin-bottom:var(--s6);padding-left:var(--s4);border-left:2px solid var(--color-amber)}
.lstep{font:600 12px/1 var(--font-mono);color:var(--color-amber);margin-bottom:var(--s3)}
.ghostnum{position:absolute;right:0;top:-28px;font:800 clamp(70px,12vw,130px)/.8 var(--font-mono);color:var(--color-amber-soft);pointer-events:none;z-index:0}
.crumb{position:relative;z-index:1;display:flex;align-items:center;gap:var(--s2);font:600 12px/1 var(--font-mono);color:var(--color-muted);margin-bottom:var(--s3)}
.crumb .d{width:3px;height:3px;border-radius:50%;background:var(--color-muted)}
.lhead h1{position:relative;z-index:1;font:650 clamp(30px,4.4vw,46px)/1.05 var(--font-display);letter-spacing:-.03em;margin:0;text-wrap:balance}
.lbody{font-size:16px}
.lbody h2{font:650 22px/1.25 var(--font-display);letter-spacing:-.02em;margin:var(--s6) 0 var(--s3)}
.lbody h3{font:600 13px/1.2 var(--font-display);color:var(--color-amber);margin:var(--s5) 0 var(--s2)}
.lbody p{margin:var(--s3) 0;color:var(--color-ink-2)}
.lbody b{color:var(--color-ink);font-weight:600}
.lbody ul,.lbody ol{margin:var(--s3) 0 var(--s3) var(--s5);padding:0;color:var(--color-ink-2)}
.lbody li{margin:var(--s1) 0}.lbody li::marker{color:var(--color-amber)}
.lbody code{background:var(--color-amber-soft);color:var(--color-gold);padding:0.1em 0.4em;border-radius:5px;font-size:13.5px}
.note{border-left:2px solid var(--color-amber);background:var(--color-amber-soft);padding:var(--s3) var(--s4);border-radius:0 6px 6px 0;margin:var(--s4) 0}
.note.bad{border-color:var(--color-bad);background:var(--color-bad-soft)}
.note b{color:var(--color-ink)}
table.tbl{border-collapse:collapse;width:100%;margin:var(--s4) 0;font-size:14px;border:1px solid var(--color-line);box-shadow:0 10px 26px -16px var(--color-shadow2)}
table.tbl th,table.tbl td{border-bottom:1px solid var(--color-line);border-right:1px solid var(--color-line);padding:var(--s2) var(--s3);text-align:left}
table.tbl tr:last-child td{border-bottom:0}table.tbl th:last-child,table.tbl td:last-child{border-right:0}
table.tbl th{background:var(--color-amber-soft);font:600 12.5px/1.3 var(--font-display);color:var(--color-amber)}
table.tbl td code{font-size:12.5px}

.codeblock{background:var(--color-code-bg);color:var(--color-ink);border:1px solid var(--color-line);border-radius:6px;margin:var(--s4) 0;overflow:hidden;box-shadow:0 12px 30px -16px var(--color-shadow2)}
.codeblock .cbhead{display:flex;align-items:center;gap:var(--s2);padding:var(--s2) var(--s4);border-bottom:1px solid var(--color-line)}
.codeblock .cbhead .t{color:var(--color-muted);font:600 12px/1 var(--font-display)}
.codeblock pre{margin:0;padding:var(--s4);color:var(--color-ink-2);font:13px/1.7 var(--font-mono);overflow:auto;white-space:pre}
.tok-key{color:var(--tok-key);font-weight:600}.tok-str{color:var(--tok-str)}.tok-num{color:var(--tok-num)}.tok-com{color:var(--tok-com);font-style:italic}

/* exercise */
.exercise{border:1px solid var(--color-amber-soft);border-radius:6px;padding:var(--s5);margin:var(--s6) 0;background:var(--color-amber-soft);box-shadow:0 16px 42px -18px var(--color-shadow2)}
.exercise.solved{border-color:var(--color-good)}
.exercise h3{margin:0 0 var(--s2);color:var(--color-amber);text-transform:none;letter-spacing:-.01em;font:650 16px/1.3 var(--font-display);display:flex;align-items:center;gap:var(--s2)}
.exercise p{margin:0 0 var(--s3);color:var(--color-ink-2);font-size:14.5px}
.exercise textarea{width:100%;min-height:68px;background:var(--color-code-bg);color:var(--color-ink);border:1px solid var(--color-line);border-radius:6px;padding:var(--s3);font:13.5px/1.6 var(--font-mono);resize:vertical;outline:none}
.exercise textarea:focus{outline:2px solid var(--color-amber);outline-offset:-1px}
.exq{margin:var(--s4) 0 0}
.exq:first-of-type{margin-top:var(--s2)}
.exq p{margin:0 0 var(--s2)}
.exqh{display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--s2)}
.exlbl{display:inline-block;font:600 11px/1 var(--font-display);color:var(--color-amber)}

.exq .exhint{margin:var(--s4) 0 var(--s2);padding:var(--s3);border-left:2px solid var(--color-amber);background:var(--color-amber-soft);border-radius:0 7px 7px 0;font:400 13px/1.5 var(--font-display);color:var(--color-ink-2)}
.exrow-main{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--color-line)}
.exrow{display:flex;gap:var(--s2);margin-top:var(--s3);flex-wrap:wrap;align-items:center}
.verdict{font:700 13px/1.4 var(--font-display);margin-left:var(--s2)}
.verdict.ok{color:var(--color-good)}.verdict.no{color:var(--color-bad)}
.exout{margin-top:var(--s3);font:12.5px/1.6 var(--font-mono);color:var(--color-ink-2)}

/* demos */
.demo{border:1px solid var(--color-line);border-radius:6px;margin:var(--s4) 0;overflow:hidden;background:var(--color-panel);box-shadow:0 12px 30px -16px var(--color-shadow2)}
.demo .dh{padding:var(--s2) var(--s4);border-bottom:1px solid var(--color-line);font:600 12px/1 var(--font-display);color:var(--color-muted)}
.demo .db{padding:var(--s4)}
.pl{display:flex;gap:var(--s2);flex-wrap:wrap}
.pl .st{flex:1;min-width:80px;border:1px solid var(--color-line);background:var(--color-panel-2);padding:var(--s3);text-align:center;font:12px/1 var(--font-mono);color:var(--color-muted);transition:border-color .3s,color .3s,background .3s}
.pl .st.ok{border-color:var(--color-good);color:var(--color-good)}
.pl .st.fail{border-color:var(--color-bad);color:var(--color-bad);background:var(--color-bad-soft)}
.pl .st.gate{border-color:var(--color-amber);color:var(--color-amber)}
.drow{display:flex;align-items:center;gap:var(--s3);margin-top:var(--s3);flex-wrap:wrap}
.dmsg{font:12.5px/1 var(--font-mono);color:var(--color-muted);margin-left:auto}
.dmsg.ok{color:var(--color-good)}.dmsg.bad{color:var(--color-bad)}
.knodes{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s2)}
.knode{border:1px solid var(--color-line);background:var(--color-panel-2);padding:var(--s3);min-height:92px}
.knode .kh{font:11px/1 var(--font-mono);color:var(--color-muted);margin-bottom:var(--s2);padding-bottom:var(--s2);border-bottom:1px solid var(--color-line)}
.kpod{display:block;width:100%;text-align:left;border:1px solid var(--color-amber);background:var(--color-amber-soft);padding:var(--s2);margin-bottom:var(--s2);font:10.5px/1 var(--font-mono);color:var(--color-gold);cursor:pointer;transition:opacity .3s,transform .3s}
.kpod:hover{background:var(--color-amber);color:var(--color-on-amber)}
.kpod:focus-visible{outline:2px solid var(--color-amber);outline-offset:2px}
.js .kpod.dying{opacity:0;transform:scale(.9)}
.kpod.booting{border-style:dashed;color:var(--color-muted)}
.kstate{margin-top:var(--s3);font:12.5px/1 var(--font-mono);color:var(--color-muted)}
.kstate b{color:var(--color-amber)}
@media(max-width:560px){.knodes{grid-template-columns:1fr}.knode{min-height:0}}
.gauge-bar{height:24px;background:var(--color-panel-2);border:1px solid var(--color-line);overflow:hidden;position:relative}
.gauge-bar i{display:block;height:100%;width:100%;background:var(--color-good);transform:scaleX(.04);transform-origin:left;transition:transform .8s ease,background .4s}
.gauge-bar i.hot{background:var(--color-bad)}
.gwrap{position:relative}.thr{position:absolute;top:-4px;bottom:-4px;left:90%;width:2px;background:var(--color-amber)}
.gtop{display:flex;align-items:baseline;gap:var(--s3);margin-bottom:var(--s3);font:12px/1 var(--font-mono);color:var(--color-muted)}
.gtop b{font:500 1.4rem/1 var(--font-mono);color:var(--color-ink)}.gtop b.hot{color:var(--color-bad)}
.gprob{margin-top:var(--s3);font:12.5px/1 var(--font-mono);color:var(--color-muted)}.gprob.on{color:var(--color-bad)}
.reslist{display:flex;flex-direction:column;gap:var(--s2)}
.res{display:grid;grid-template-columns:auto 1fr auto;gap:var(--s3);align-items:center;padding:var(--s2) var(--s3);border:1px dashed var(--color-rail);font:12.5px/1 var(--font-mono);color:var(--color-muted);opacity:.5;transition:opacity .3s,border-color .3s,color .3s}
.res .mk{width:8px;height:8px;border-radius:50%;background:var(--color-rail)}
.res.plan{opacity:1;color:var(--color-ink-2)}.res.plan .st2{color:var(--color-gold)}
.res.applied{opacity:1;border-style:solid;border-color:var(--color-line);color:var(--color-ink)}
.res.applied .mk{background:var(--color-good)}.res.applied .st2{color:var(--color-good)}
.res.vuln{opacity:1;border-style:solid;border-color:var(--color-bad-soft);color:var(--color-ink)}
.res.vuln .mk{background:var(--color-bad)}.res.vuln .st2{color:var(--color-bad)}

/* buttons */
.btn{display:inline-flex;align-items:center;gap:var(--s2);border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);padding:var(--s2) var(--s4);border-radius:6px;cursor:pointer;font:600 13px/1 var(--font-display);transition:border-color .15s,color .15s}
.btn:hover{border-color:var(--color-amber);color:var(--color-amber)}
.btn:focus-visible{outline:2px solid var(--color-amber);outline-offset:2px}
.btn:active{transform:translateY(1px)}
.btn:disabled{opacity:.5;cursor:not-allowed;background:transparent;color:var(--color-muted)}
.btn.primary{background:var(--color-amber);border-color:var(--color-amber);color:var(--color-on-amber);font-weight:700}
.btn.primary:hover{background:var(--color-gold);border-color:var(--color-gold);color:var(--color-on-amber)}
.btn.sm{padding:var(--s2) var(--s3);font-size:12px}
.lnav{display:flex;justify-content:space-between;align-items:center;margin-top:var(--s7);padding-top:var(--s5);border-top:1px solid var(--color-line);gap:var(--s3)}
.lnav .g{display:flex;gap:var(--s2);align-items:center}

/* quiz */
.qmeta{display:flex;align-items:center;gap:var(--s3);margin-bottom:var(--s2);flex-wrap:wrap}
.qmeta small{color:var(--color-muted);font:700 12px/1 var(--font-mono)}
.qtag{font:11.5px/1 var(--font-display);border:1px solid var(--color-line);border-radius:20px;padding:var(--s1) var(--s3)}
.qbar{height:6px;background:var(--color-rail);border-radius:6px;overflow:hidden;margin-bottom:var(--s5)}
.qbar>span{display:block;height:100%;background:var(--color-amber)}
.qcard{border:1px solid var(--color-amber-soft);border-radius:6px;padding:var(--s5);background:var(--color-amber-soft);box-shadow:0 16px 42px -18px var(--color-shadow2)}
.qq{font:600 16px/1.4 var(--font-display);margin-bottom:var(--s4)}
.qopt{display:block;width:100%;text-align:left;padding:var(--s3) var(--s4);margin-bottom:var(--s2);border:1px solid var(--color-line);background:var(--color-panel);color:var(--color-ink-2);cursor:pointer;font:500 14px/1.4 var(--font-display);border-radius:9px}
.qopt:hover:not(:disabled){border-color:var(--color-amber);color:var(--color-ink)}
.qopt:focus-visible{outline:2px solid var(--color-amber);outline-offset:2px}
.qopt:disabled{cursor:default}
.qopt.ok{border-color:var(--color-good);background:var(--color-good-soft);color:var(--color-ink)}
.qopt.no{border-color:var(--color-bad);background:var(--color-bad-soft);color:var(--color-ink)}
.qfb{margin-top:var(--s3);min-height:18px;font:13px/1.5 var(--font-display);color:var(--color-ink-2)}
.qdone{text-align:center;padding:var(--s5)}
.qdone .big{font:700 1.3rem/1.2 var(--font-display);color:var(--color-good);margin:var(--s3) 0}

/* proof of work chain */
.chain{border:1px solid var(--color-line);border-radius:10px;overflow:hidden;background:var(--color-panel);margin:var(--s4) 0}
.chain .ct{padding:var(--s3) var(--s4);border-bottom:1px solid var(--color-line);font:600 12px/1 var(--font-mono);color:var(--color-muted)}
.steps{position:relative;display:grid;grid-template-columns:repeat(5,1fr);padding:var(--s5) var(--s4) var(--s4)}
.track{position:absolute;top:calc(var(--s5) + 18px);left:10%;right:10%;height:2px;background:var(--color-rail);overflow:hidden}
.track i{display:block;height:100%;background:var(--color-amber);transform:scaleX(0);transform-origin:left;transition:transform .5s ease}
.step{display:flex;flex-direction:column;align-items:center;gap:var(--s2);background:transparent;border:0;cursor:pointer;font-family:inherit}
.step .dot{width:38px;height:38px;border-radius:50%;border:1px solid var(--color-rail);background:var(--color-panel);display:grid;place-items:center;font:13px/1 var(--font-mono);color:var(--color-muted);transition:background .3s,color .3s,border-color .3s}
.step .lb{font:12px/1.2 var(--font-display);color:var(--color-muted);text-align:center}
.step.active .dot{background:var(--color-amber);color:var(--color-on-amber);border-color:var(--color-amber)}
.step.active .lb{color:var(--color-ink)}
.step.done2 .dot{border-color:var(--color-amber);color:var(--color-amber)}
.step:focus-visible .dot{outline:2px solid var(--color-amber);outline-offset:2px}
.powl{border-top:1px solid var(--color-line);padding:var(--s4);display:grid;grid-template-columns:1.4fr 1fr;gap:var(--s4)}
.powl .num{font:12px/1 var(--font-mono);color:var(--color-amber);margin-bottom:var(--s2)}
.powl h4{margin:0 0 var(--s2);font:600 18px/1.2 var(--font-display)}
.powl p{margin:0 0 var(--s3);color:var(--color-ink-2);font-size:14px}
.powl .lk{font:500 13px/1 var(--font-display);color:var(--color-amber);text-decoration:none;border-bottom:1px solid var(--color-amber-soft)}
.powl .lk:hover{border-bottom-color:var(--color-amber)}
.powres{background:var(--color-panel-2);border:1px solid var(--color-line);padding:var(--s4);align-self:start;font:12.5px/1 var(--font-mono)}
.powres .rl{color:var(--color-muted);margin-bottom:var(--s3)}
.powres span{display:block;color:var(--color-ink-2);margin:var(--s2) 0}.powres span b{color:var(--color-gold);font-weight:500}
@media(max-width:640px){.steps{grid-template-columns:1fr;gap:var(--s2);padding:var(--s4)}.track{display:none}.step{flex-direction:row;gap:var(--s3)}.powl{grid-template-columns:1fr}}

.scrim{position:fixed;inset:0;background:var(--color-scrim);z-index:38;opacity:0;visibility:hidden;transition:opacity .3s}
.scrim.show{opacity:1;visibility:visible}

.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:60;background:var(--color-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transition:opacity .5s ease;pointer-events:none}
.gatewrap{width:min(620px,90vw);display:flex;flex-direction:column;align-items:center;text-align:center}
.gword{margin:0;font:800 clamp(64px,16vw,168px)/0.9 var(--font-display);letter-spacing:-.04em;color:var(--color-amber);min-height:1.1em;white-space:nowrap}
.gword .cx{color:var(--color-ink);opacity:.9}
.gword .car{color:var(--color-ink-2);font-weight:300;animation:gcar 1s steps(2) infinite}
@keyframes gcar{50%{opacity:0}}
.gbar{height:2px;width:min(360px,70vw);background:var(--color-rail);margin-top:var(--s6);overflow:hidden}
.gbar i{display:block;height:100%;background:var(--color-amber);transform:scaleX(0);transform-origin:left}
.gskip{margin-top:var(--s3);font:11px/1 var(--font-mono);color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){#gate{display:none}}

@media(min-width:1000px){.stage{display:flex}.rail{position:static;transform:none;width:300px;z-index:1;box-shadow:none;flex-shrink:0;top:auto}.rail.open{box-shadow:none}.reading{flex:1;min-width:0}.railtoggle{display:none}.scrim{display:none}.partnav{display:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">
<div class="scrim" id="scrim"></div>

<div class="topbar">
  <button class="railtoggle" id="railtoggle" type="button" aria-label="Lessons"><svg class="ic" viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
  <div class="brand"><span class="m">sec</span><div class="wm">DevSecOps Lab<small>secure the pipeline · G.M.I</small></div></div>
  <div class="partnav" id="partnav"></div>
  <div class="tright">
    <div class="progresswrap" id="guidebtn" tabindex="0" role="button" aria-label="What is still to finish"><div class="progressbar"><span id="progfill"></span></div><small id="progtxt">0%</small></div>
    <a class="iconbtn" href="devops-course.html" title="DevOps track" aria-label="DevOps track"><svg class="ic" viewBox="0 0 24 24"><path d="M12 3l7 4v5c0 4-3 7-7 9-4-2-7-5-7-9V7z"/></svg></a>
    <div class="guide" id="guide" role="tooltip"></div>
  </div>
</div>

<div class="stage">
  <nav class="rail" id="rail" aria-label="lessons"><div id="side"></div></nav>
  <main class="reading" id="reading"><div class="cinner" id="cinner"></div></main>
</div>

</div>

<div id="gate" aria-hidden="true">
  <div class="gatewrap"><h1 class="gword" id="gword" aria-label="DevSecOps"></h1><div class="gbar"><i id="gbar"></i></div><div class="gskip">press enter to skip</div></div>
</div>

<script>
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}

/* ---- background: security scan sweep ---- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H;
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}
  resize();addEventListener("resize",resize,{passive:true});var raf=null;
  function band(y,h,c,a){var g=ctx.createLinearGradient(0,y-h,0,y+h);g.addColorStop(0,"transparent");g.addColorStop(0.5,col(c));g.addColorStop(1,"transparent");ctx.globalAlpha=a;ctx.fillStyle=g;ctx.fillRect(0,y-h,W,h*2);}
  function frame(t){ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation="lighter";var tt=t*0.001,span=H*1.5,h=H*0.26;
    band(((tt/9)%1)*span-H*0.25,h,"--color-amber",0.08);
    band(((tt/14+0.5)%1)*span-H*0.25,h*0.8,"--color-gold",0.05);
    ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);}
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---- helpers ---- */
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function escA(s){return esc(s).replace(/"/g,"&quot;")}
var KW=/\b(FROM|RUN|CMD|COPY|WORKDIR|EXPOSE|ENV|ENTRYPOINT|USER|resource|provider|terraform|plan|apply|kubectl|npm|docker|build|push|pull|git|clone|commit|image|stages|script|only|when|node|semgrep|trivy|gitleaks|audit|scan|fix|snyk|bandit|cosign|sign|verify|sbom|ci|config|rules|severity|HIGH|CRITICAL|fs)\b/g;
function hlWords(s){return esc(s).replace(KW,'<span class="tok-key">$1</span>')}
function hl(code){var re=/(#[^\n]*|\/\/[^\n]*)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(\b\d+\.?\d*\b)/g,out="",last=0,m;
  while((m=re.exec(code))){out+=hlWords(code.slice(last,m.index));
    if(m[1])out+='<span class="tok-com">'+esc(m[1])+'</span>';
    else if(m[2])out+='<span class="tok-str">'+esc(m[2])+'</span>';
    else if(m[3])out+='<span class="tok-num">'+esc(m[3])+'</span>';last=re.lastIndex;}
  out+=hlWords(code.slice(last));return out;}
function codeblock(code,title){return '<div class="codeblock"><div class="cbhead"><span class="t">'+(title||"shell")+'</span></div><pre>'+hl(code)+'</pre></div>'}
function norm(s){return String(s).toLowerCase().replace(/\s+/g," ").replace(/[;.\s]+$/,"").trim()}

/* ===================== LESSONS ===================== */
var DEMO={};
var LESSONS=[
{id:'c-intro',part:'Part 1: Concepts',module:'Foundations',title:'What DevSecOps is',
 body:'<p><b>DevSecOps</b> builds security into the delivery pipeline instead of bolting it on at the end. Security becomes a shared responsibility of everyone who writes and ships code, automated and continuous like the rest of DevOps.</p>'
 +'<p>The old model ran a security review once, just before release, where findings were expensive and late. DevSecOps moves checks into every stage: the editor, the commit, the pull request, the build, and production.</p>'
 +'<h3>Why it matters</h3><ul><li><b>Cheaper</b>, a bug caught at commit costs a fraction of one caught in production.</li><li><b>Faster</b>, automated scans replace a manual gate that blocked releases.</li><li><b>Safer</b>, every change is checked the same way, every time.</li></ul>'
 +'<div class="note"><b>Mental model:</b> security is not a stage at the end, it is a property of every stage, enforced by automation that fails the build when something is wrong.</div>'
 +'<p>Part 1 teaches the ideas. Part 2 is hands-on practice where you run the real scanners and commands.</p>',
 exercise:{q:'DevSecOps makes security a ____ responsibility, not a final gate (one word).',qre:/shared/i,qsol:'shared',code:'Type the Git subcommand that shows what changed before you commit.',starter:'git ',re:/git\s+diff/i,solution:'git diff',qhint:'Not one person\u2019s job: it belongs to the whole team.',chint:'The subcommand that prints line-by-line changes in your working tree.'}},

{id:'c-shift',part:'Part 1: Concepts',module:'Principle',title:'Shift-left security',
 body:'<p><b>Shift-left</b> means moving security activities earlier in the lifecycle, toward the left of the pipeline diagram. The earlier a flaw is found, the cheaper and simpler it is to fix.</p>'
 +'<p>In practice that is linters and secret scanners in the editor, a <b>pre-commit</b> hook that blocks bad commits, scans on every pull request, and gates in CI before anything is packaged.</p>'
 +'<div class="note"><b>Cost curve:</b> a vulnerability fixed while typing costs minutes; the same flaw found in production costs an incident, a patch, and a release.</div>'
 +'<p>Shift-left does not remove production security, it adds many cheaper checks before it so fewer problems ever reach production.</p>',
 exercise:{q:'Moving security earlier so issues are caught sooner is called shift-____ (one word).',qre:/\bleft\b/i,qsol:'left',code:'Install the local Git hooks managed by the pre-commit tool.',starter:'pre-commit ',re:/pre-?commit\s+install/i,solution:'pre-commit install',qhint:'The opposite of right: the start of the pipeline diagram.',chint:'The tool is called pre-commit; the subcommand wires it into your repo.'}},

{id:'c-scan',part:'Part 1: Concepts',module:'Tools',title:'SAST, DAST and SCA',
 body:'<p>Automated security testing comes in families, each catching different flaws:</p>'
 +'<ul><li><b>SAST</b> (static): reads your source code without running it, finding injection, unsafe calls and bad patterns.</li>'
 +'<li><b>DAST</b> (dynamic): attacks the running application from the outside, finding issues only visible at runtime.</li>'
 +'<li><b>SCA</b> (software composition analysis): checks your third-party dependencies for known CVEs.</li></ul>'
 +'<p>Alongside them sit <b>secret scanning</b> (credentials in code), <b>IaC scanning</b> (insecure cloud config), and <b>container scanning</b> (vulnerable image layers).</p>'
 +'<div class="note"><b>Key idea:</b> no single scanner is enough. Layering static, dynamic and dependency analysis covers flaws that any one of them would miss.</div>',
 exercise:{q:'A scanner that tests the running app from the outside does ____ analysis (one word).',qre:/dynamic/i,qsol:'dynamic',code:'Scan the current filesystem for vulnerabilities with trivy.',starter:'trivy ',re:/trivy\s+fs/i,solution:'trivy fs .',qhint:'The opposite of static: the app is actually executing.',chint:'trivy, then the subcommand for a filesystem scan, then the path.'}},

{id:'c-secrets',part:'Part 1: Concepts',module:'Data',title:'Secrets management',
 body:'<p>A <b>secret</b> is any credential: an API key, a password, a token, a private key. The first rule is simple: secrets never live in the repository.</p>'
 +'<p>Once a secret is committed, it stays in Git <b>history</b> even after you delete the line, so it must be treated as leaked and rotated. Instead, secrets live in a <b>vault</b> or the platform secret store and are injected at runtime as environment variables.</p>'
 +codeblock('# never this\nconst KEY = "sk_live_9f8a...";\n# instead\nconst KEY = process.env.STRIPE_KEY;','in code, not in git')
 +'<div class="note"><b>Key idea:</b> commit a reference to a secret, never the secret itself. Add sensitive files to .gitignore and scan every commit to be sure.</div>',
 exercise:{q:'A committed credential remains recoverable from the repo\u2019s ____ even after deletion (one word).',qre:/histor/i,qsol:'history',code:'Stop a secrets file being committed: add it to the ignore file with echo \u2019.env\u2019 >> .____',starter:'echo \u2019.env\u2019 >> .',re:/gitignore/i,solution:'echo \u2019.env\u2019 >> .gitignore',qhint:'Git keeps every past commit: the record of changes over time.',chint:'The dotfile that lists paths Git must never track.'}},

{id:'c-supply',part:'Part 1: Concepts',module:'Supply chain',title:'Supply-chain security',
 body:'<p>Most of your code is not yours: it is dependencies, base images and build tools. The <b>software supply chain</b> is everything that goes into your artifact, and attackers target it because one poisoned package reaches everyone downstream.</p>'
 +'<p>Defences: <b>pin</b> dependencies to exact versions (and images to a digest, not a moving tag), generate an <b>SBOM</b> (software bill of materials) listing everything inside, and <b>sign</b> artifacts so consumers can verify provenance.</p>'
 +'<div class="note"><b>Key idea:</b> you are only as secure as the weakest thing you pull in. Know exactly what is in your build, lock it down, and prove it has not been tampered with.</div>',
 exercise:{q:'SBOM stands for software ____ of materials (one word).',qre:/\bbill\b/i,qsol:'bill',code:'Sign an artifact with the sigstore signing tool.',starter:'cosign ',re:/cosign\s+sign/i,solution:'cosign sign',qhint:'Like an itemised invoice of every component in the build.',chint:'The sigstore CLI is cosign; the subcommand attaches a signature.'}},

{id:'c-vulns',part:'Part 1: Concepts',module:'Code',title:'Secure coding & OWASP',
 body:'<p>Most breaches exploit a handful of recurring coding mistakes. The <b>OWASP Top 10</b> catalogues the most critical web risks, led for years by <b>injection</b> and broken access control.</p>'
 +'<p><b>Injection</b> happens when untrusted input is mixed into a command or query. Building SQL by string concatenation lets an attacker rewrite the query; the fix is <b>parameterised queries</b> that keep data and code separate.</p>'
 +codeblock('// vulnerable: input becomes part of the query\ndb.query("SELECT * FROM users WHERE id = " + req.params.id);\n// safe: input is bound as a parameter\ndb.query("SELECT * FROM users WHERE id = ?", [req.params.id]);','sql injection, and the fix')
 +'<div class="note"><b>Key idea:</b> never trust input. Validate it, and keep untrusted data out of the structure of queries, commands and markup.</div>',
 exercise:{q:'Mixing untrusted input into a SQL query enables SQL ____ (one word).',qre:/injection/i,qsol:'injection',code:'Search the codebase for risky eval() calls with grep.',starter:'grep ',re:/grep\b.*eval/i,solution:'grep -r eval .',qhint:'The OWASP risk where input is injected into a query or command.',chint:'grep, a recursive flag, the pattern eval, and a path.'}},

{id:'h-sast',part:'Part 2: Hands-on',module:'Practice',title:'Run a SAST scan',
 body:'<p>A static scanner reads your code and flags dangerous patterns. Run the scan to surface findings, then apply the fixes and watch the gate clear.</p>'
 +'<div class="demo" id="demo-sast"><div class="dh">semgrep scan .</div><div class="db">'
 +'<div class="reslist" id="sastlist"><div class="res" data-f><span class="mk"></span><span>SQL injection &middot; db.js:42</span><span class="st2">HIGH</span></div>'
 +'<div class="res" data-f><span class="mk"></span><span>reflected XSS &middot; render.js:18</span><span class="st2">MEDIUM</span></div>'
 +'<div class="res" data-f><span class="mk"></span><span>use of eval &middot; util.js:7</span><span class="st2">HIGH</span></div></div>'
 +'<div class="drow"><button class="btn sm" id="sast-scan" type="button">Scan</button><button class="btn sm" id="sast-fix" type="button" disabled>Apply fixes</button><span class="dmsg" id="sastmsg">idle</span></div></div></div>'
 +'<p>In CI the same scan runs on every pull request, and a finding above your severity threshold fails the build.</p>',
 onRender:function(){DEMO.sast()},
 exercise:{q:'A scanner that analyses source code without running it does ____ analysis (one word).',qre:/static/i,qsol:'static',code:'Run a semgrep scan over the current folder.',starter:'semgrep ',re:/semgrep\s+scan/i,solution:'semgrep scan .',qhint:'The opposite of dynamic: the code is read, not executed.',chint:'semgrep, then its scan subcommand, then the path.'}},

{id:'h-sca',part:'Part 2: Hands-on',module:'Practice',title:'Audit dependencies',
 body:'<p>Your dependencies carry their own vulnerabilities. Add a known-vulnerable package and the risk score crosses the threshold; upgrade it to clear the alert.</p>'
 +'<div class="demo" id="demo-gauge"><div class="dh">dependency risk</div><div class="db">'
 +'<div class="gtop">Risk <b id="cpuval">8</b><span>/ 100</span></div><div class="gwrap"><div class="gauge-bar"><i id="gfill"></i></div><div class="thr"></div></div>'
 +'<div class="drow"><button class="btn sm" id="spikebtn" type="button">Add vulnerable dep</button><button class="btn sm" id="calmbtn" type="button" disabled>Upgrade</button><span class="dmsg" id="gmsg">clean</span></div>'
 +'<div class="gprob" id="gprob">no advisories</div></div></div>'
 +'<p>SCA tools map each installed version against public advisory databases and fail the build on high severity.</p>',
 onRender:function(){DEMO.gauge()},
 exercise:{q:'Checking third-party libraries for known CVEs is software ____ analysis (one word).',qre:/compositio/i,qsol:'composition',code:'Run npm\u2019s built-in dependency vulnerability audit.',starter:'npm ',re:/npm\s+audit/i,solution:'npm audit',qhint:'The C in SCA: what your app is composed of.',chint:'npm, then the subcommand that reports vulnerable packages.'}},

{id:'h-secrets',part:'Part 2: Hands-on',module:'Practice',title:'Catch a hardcoded secret',
 body:'<p>Secret scanners read diffs and history for things that look like credentials. The commit below plants a live key; a scanner blocks it before it lands.</p>'
 +codeblock('+ const stripe = require("stripe")(\n+   "sk_live_51H8xQk2eZvKYlo2C..."   // flagged: hardcoded secret\n+ );','a diff a scanner rejects')
 +'<div class="note"><b>If it is already committed</b> it is in history: rotate the key immediately, then purge it. Deleting the line is not enough.</div>'
 +'<p>Wire the same scan into a pre-commit hook and into CI so a secret can never reach the remote.</p>',
 exercise:{q:'A leaked key must be ____ immediately, because deleting the line does not remove it from history (one word).',qre:/rotat/i,qsol:'rotated',code:'Scan the repository for committed secrets with gitleaks.',starter:'gitleaks ',re:/gitleaks\s+detect/i,solution:'gitleaks detect',qhint:'You cannot un-leak it: you replace it with a new one.',chint:'gitleaks, then the subcommand that searches for secrets.'}},

{id:'h-gate',part:'Part 2: Hands-on',module:'Practice',title:'Fail the build on a critical finding',
 body:'<p>A security gate is just a pipeline stage that scans and returns non-zero on findings above your threshold. Tick \u201ca critical CVE\u201d and run it: the pipeline stops at the scan stage before packaging.</p>'
 +'<div class="demo" id="demo-ci"><div class="dh">pipeline</div><div class="db">'
 +'<div class="pl"><div class="st" data-s="build">build</div><div class="st" data-s="scan">scan</div><div class="st" data-s="package">package</div><div class="st gate" data-s="deploy">deploy</div></div>'
 +'<div class="drow"><label style="display:flex;gap:8px;align-items:center;font-size:13.5px;color:var(--color-ink-2);cursor:pointer"><input type="checkbox" id="failtest" style="accent-color:var(--color-amber)">a critical CVE</label>'
 +'<button class="btn sm" id="runpl" type="button">Run pipeline</button><span class="dmsg" id="plmsg">ready</span></div></div></div>'
 +'<p>Tune the threshold so the gate fails on high and critical, not on every low-severity note, or the team learns to ignore it.</p>',
 onRender:function(){DEMO.ci()},
 exercise:{q:'A pipeline stage that blocks the build when a scan finds a critical issue is a security ____ (one word).',qre:/\bgate\b/i,qsol:'gate',code:'Make trivy fail only on the two worst levels: trivy fs --severity ____,CRITICAL .',starter:'trivy fs --severity ',re:/HIGH\s*,?\s*CRITICAL/i,solution:'trivy fs --severity HIGH,CRITICAL .',qhint:'The checkpoint that decides pass or fail, like a toll barrier.',chint:'The severity just below CRITICAL.'}},

{id:'h-image',part:'Part 2: Hands-on',module:'Practice',title:'Scan a container image',
 body:'<p>An image inherits every vulnerability in its base layers. The sequence below pulls an image, scans its layers, and rebuilds on a patched base. Run it, then approve the patch.</p>'
 +'<div class="demo" id="demo-dep"><div class="dh">image scan</div><div class="db">'
 +'<div class="reslist" id="dsteps"><div class="res" data-d="0"><span class="mk"></span><span>pull image</span><span class="st2">docker pull</span></div><div class="res" data-d="1"><span class="mk"></span><span>scan layers</span><span class="st2">trivy image</span></div><div class="res" data-d="2"><span class="mk"></span><span>await patch approval</span><span class="st2">manual gate</span></div><div class="res" data-d="3"><span class="mk"></span><span>rebuilt on patched base</span><span class="st2">0 critical</span></div></div>'
 +'<div class="drow"><button class="btn sm" id="dep-run" type="button">Run scan</button><button class="btn sm" id="dep-approve" type="button" disabled>Apply patch</button><span class="dmsg" id="depmsg">idle</span></div></div></div>'
 +'<div class="note"><b>Pin the base image</b> to a digest, not a moving tag, so a rebuild is reproducible and cannot silently pull a changed layer.</div>',
 onRender:function(){DEMO.dep()},
 exercise:{q:'Pinning a base image by digest instead of a moving tag makes a rebuild ____ (one word).',qre:/reproducib/i,qsol:'reproducible',code:'Scan a built image named app:1.0 with trivy.',starter:'trivy ',re:/trivy\s+image\s+app/i,solution:'trivy image app:1.0',qhint:'You can rebuild and get exactly the same result every time.',chint:'trivy, the subcommand for an image, then the image name and tag.'}},

{id:'h-iac',part:'Part 2: Hands-on',module:'Practice',title:'Scan IaC for misconfig',
 body:'<p>Infrastructure as code can ship insecure defaults: a bucket open to the world, a security group allowing 0.0.0.0/0, logging switched off. Config scanners catch these before apply.</p>'
 +codeblock('# flagged by the scanner\nresource "aws_s3_bucket" "data" {\n  acl = "public-read"   # world-readable bucket\n}','an IaC misconfiguration')
 +'<div class="note"><b>Shift-left for infra:</b> the same files you apply with Terraform are scanned in CI, so a misconfiguration is caught at the pull request, not after it is live.</div>'
 +'<p>Run the scan in CI and fail on high-severity misconfigurations, exactly like SAST for application code.</p>',
 exercise:{q:'A bucket left open to the world is a ____ in your IaC (one word).',qre:/misconfig/i,qsol:'misconfiguration',code:'Scan the current Terraform folder with trivy\u2019s config scanner.',starter:'trivy ',re:/trivy\s+config/i,solution:'trivy config .',qhint:'Not a code bug: an insecure setting or default.',chint:'trivy, the subcommand for configuration files, then the path.'}},

{id:'cheatsheet',part:'Reference',module:'Reference',title:'Cheat sheet',ref:true,
 body:'<p>One-screen command reference for securing the pipeline.</p>'
 +'<h2>Static &amp; dependency scanning</h2><table class="tbl"><tr><th>Command</th><th>Does</th></tr>'
 +'<tr><td><code>semgrep scan .</code></td><td>static analysis of source code (SAST)</td></tr><tr><td><code>npm audit</code></td><td>flag vulnerable dependencies (SCA)</td></tr>'
 +'<tr><td><code>trivy fs .</code></td><td>scan a filesystem for vulns and secrets</td></tr><tr><td><code>trivy fs --severity HIGH,CRITICAL .</code></td><td>fail only on the worst levels</td></tr></table>'
 +'<h2>Secrets &amp; supply chain</h2><table class="tbl"><tr><th>Command</th><th>Does</th></tr>'
 +'<tr><td><code>gitleaks detect</code></td><td>find committed secrets</td></tr><tr><td><code>pre-commit install</code></td><td>run scanners before each commit</td></tr>'
 +'<tr><td><code>cosign sign</code></td><td>sign an artifact (provenance)</td></tr><tr><td><code>cosign verify</code></td><td>verify a signature before use</td></tr></table>'
 +'<h2>Containers &amp; IaC</h2><table class="tbl"><tr><th>Command</th><th>Does</th></tr>'
 +'<tr><td><code>trivy image app:1.0</code></td><td>scan image layers for CVEs</td></tr><tr><td><code>trivy config .</code></td><td>scan IaC for misconfigurations</td></tr>'
 +'<tr><td><code>docker scout cves</code></td><td>list CVEs in a built image</td></tr><tr><td><code>hadolint Dockerfile</code></td><td>lint a Dockerfile for bad practice</td></tr></table>'},

{id:'quiz',part:'Reference',module:'Assessment',title:'Quiz',ref:true,
 body:'<p>Shuffled questions across DevSecOps fundamentals and the tooling, easy to hard. Each must be answered correctly to advance; your first-try score is tracked.</p><div id="quizbox"></div>',
 onRender:function(){buildQuizSeq();renderQuizStep()}}
];

/* ===================== QUIZ DATA ===================== */
var QUIZ=[
 {s:"F",d:"Easy",q:"What does shift-left security mean?",o:["moving security checks earlier in the pipeline","deploying only on the left region","left-aligning logs","a type of firewall"],c:"moving security checks earlier in the pipeline",e:"Earlier checks are cheaper and faster to fix."},
 {s:"F",d:"Easy",q:"In DevSecOps, security is...",o:["a shared responsibility across the team","only the security team\u2019s job","a final manual gate","optional"],c:"a shared responsibility across the team",e:"Everyone who ships code owns security."},
 {s:"F",d:"Easy",q:"SAST analyses...",o:["source code without running it","the running app from outside","network traffic","user behaviour"],c:"source code without running it",e:"Static analysis reads code for dangerous patterns."},
 {s:"F",d:"Medium",q:"DAST tests...",o:["the running application from the outside","dependencies only","the Dockerfile syntax","commit messages"],c:"the running application from the outside",e:"Dynamic analysis attacks the live app."},
 {s:"F",d:"Medium",q:"SCA is concerned with...",o:["known CVEs in dependencies","code style","image size","log volume"],c:"known CVEs in dependencies",e:"Software composition analysis checks third-party libs."},
 {s:"F",d:"Medium",q:"A good security gate fails the build on...",o:["high and critical findings","every low-severity note","nothing, it only warns","style issues"],c:"high and critical findings",e:"Tune thresholds or the team ignores the gate."},
 {s:"F",d:"Hard",q:"The OWASP Top 10 is...",o:["a list of the most critical web risks","a scanner","a container runtime","a CI system"],c:"a list of the most critical web risks",e:"It catalogues recurring, high-impact web flaws."},
 {s:"S",d:"Easy",q:"A secret committed to Git...",o:["stays in history and must be rotated","is safe once the line is deleted","cannot be recovered","is encrypted automatically"],c:"stays in history and must be rotated",e:"History keeps it; rotate the credential."},
 {s:"S",d:"Easy",q:"Where should secrets live?",o:["a vault or secret store, injected at runtime","in the repository","in the Dockerfile","in code comments"],c:"a vault or secret store, injected at runtime",e:"Reference secrets, never commit them."},
 {s:"S",d:"Medium",q:"An SBOM is...",o:["an inventory of everything in your build","a signing key","a scan report","a base image"],c:"an inventory of everything in your build",e:"Software bill of materials lists all components."},
 {s:"S",d:"Medium",q:"Why pin a base image to a digest?",o:["so rebuilds are reproducible","to make it smaller","to skip scanning","to add layers"],c:"so rebuilds are reproducible",e:"A digest cannot silently change like a tag."},
 {s:"S",d:"Medium",q:"The fix for SQL injection is...",o:["parameterised queries","longer passwords","a bigger database","more logging"],c:"parameterised queries",e:"Bind input as data, never build SQL by concatenation."},
 {s:"S",d:"Hard",q:"Signing artifacts with cosign provides...",o:["provenance you can verify before use","faster builds","smaller images","test coverage"],c:"provenance you can verify before use",e:"Signatures prove an artifact was not tampered with."},
 {s:"S",d:"Hard",q:"trivy config scans for...",o:["IaC misconfigurations","failing unit tests","slow queries","large files"],c:"IaC misconfigurations",e:"It flags insecure infrastructure settings before apply."},
 {s:"F",d:"Easy",q:"A pre-commit hook runs...",o:["before a commit is created","after deploy","once a week","only in production"],c:"before a commit is created",e:"It blocks bad changes at the earliest point."},
 {s:"F",d:"Easy",q:"The software supply chain includes...",o:["dependencies, base images and build tools","only your own code","just the database","only the frontend"],c:"dependencies, base images and build tools",e:"Everything that goes into the artifact."},
 {s:"F",d:"Medium",q:"Why run multiple scanner types?",o:["each catches flaws the others miss","to slow the build","to use more disk","for nicer reports"],c:"each catches flaws the others miss",e:"Static, dynamic and dependency analysis overlap little."},
 {s:"F",d:"Medium",q:"Least privilege means...",o:["granting only the access actually needed","giving admin to everyone","disabling auth","one shared account"],c:"granting only the access actually needed",e:"Minimise blast radius if credentials leak."},
 {s:"F",d:"Hard",q:"A container should run as...",o:["a non-root user","root always","no user","the build user"],c:"a non-root user",e:"Dropping root limits what a compromised container can do."},
 {s:"S",d:"Easy",q:"gitleaks is used to...",o:["find committed secrets","build images","run tests","deploy apps"],c:"find committed secrets",e:"It scans diffs and history for credentials."},
 {s:"S",d:"Easy",q:"npm audit reports...",o:["vulnerable dependencies","code style","image CVEs","secrets"],c:"vulnerable dependencies",e:"It maps installed versions to advisories."},
 {s:"S",d:"Medium",q:"A vulnerability found at commit vs in production is...",o:["far cheaper to fix","the same cost","more expensive","impossible to fix"],c:"far cheaper to fix",e:"This is the economic case for shift-left."},
 {s:"S",d:"Medium",q:"Container images inherit vulnerabilities from...",o:["their base layers","the registry name","the tag length","the CI runner"],c:"their base layers",e:"Scan images and patch the base."},
 {s:"S",d:"Hard",q:"Defence in depth means...",o:["multiple overlapping controls","one strong control","no controls","only a firewall"],c:"multiple overlapping controls",e:"If one layer fails, others still protect you."},
 {s:"S",d:"Hard",q:"Verifying a signature before deploy protects against...",o:["tampered or substituted artifacts","slow networks","large logs","flaky tests"],c:"tampered or substituted artifacts",e:"Only run what you can prove is authentic."}
];
var SNAME={F:"Fundamentals",S:"Tooling"};
var DCOL={Easy:"var(--color-good)",Medium:"var(--color-amber)",Hard:"var(--color-bad)"};
var TIERS=[["F","Easy"],["F","Medium"],["F","Hard"],["S","Easy"],["S","Medium"],["S","Hard"]];
var QSEQ=[],QI=0,QFIRST=0,QTRIED=false;
function qshuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function buildQuizSeq(){QSEQ=[];TIERS.forEach(function(t){var g=QUIZ.filter(function(q){return q.s===t[0]&&q.d===t[1]});qshuffle(g);g.forEach(function(q){QSEQ.push(q)});});QI=0;QFIRST=0;}
function renderQuizStep(){
  var host=$("#quizbox");if(!host)return;
  if(QI>=QSEQ.length){var pct=Math.round(100*QFIRST/QSEQ.length);
    host.innerHTML='<div class="qdone"><div style="font-size:38px">\u2714</div><div class="big">Complete \u2014 all '+QSEQ.length+' solved.</div><div style="color:var(--color-muted);font-family:var(--font-mono);font-size:13px">first-try correct '+QFIRST+' / '+QSEQ.length+' ('+pct+'%)</div><div style="margin-top:16px"><button class="btn" onclick="buildQuizSeq();renderQuizStep()" type="button">Restart quiz</button></div></div>';
    setDone('quiz');renderSide();return;}
  var q=QSEQ[QI];QTRIED=false;var opts=qshuffle(q.o.slice());var pct=Math.round(100*QI/QSEQ.length);
  host.innerHTML='<div class="qmeta"><small>Question '+(QI+1)+' of '+QSEQ.length+'</small><span class="qtag" style="border-color:'+DCOL[q.d]+';color:'+DCOL[q.d]+'">'+SNAME[q.s]+' \u00b7 '+q.d+'</span></div>'
    +'<div class="qbar"><span style="width:'+pct+'%"></span></div>'
    +'<div class="qcard"><div class="qq">'+esc(q.q)+'</div><div id="qopts">'
    +opts.map(function(o){return '<button class="qopt" type="button" onclick="answerQuiz(this)" data-v="'+escA(o)+'">'+esc(o)+'</button>'}).join("")
    +'</div><div class="qfb" id="qfb"></div><div id="qnext" style="margin-top:12px"></div></div>';
}
function answerQuiz(btn){var q=QSEQ[QI],chosen=btn.getAttribute("data-v"),fb=$("#qfb");
  if(chosen===q.c){btn.classList.add("ok");$$("#qopts button").forEach(function(b){b.disabled=true});if(!QTRIED)QFIRST++;
    fb.innerHTML='<b style="color:var(--color-good)">\u2713 Correct'+(QTRIED?"":" \u2014 first try")+'.</b> '+esc(q.e);
    $("#qnext").innerHTML='<button class="btn primary" type="button" onclick="QI++;renderQuizStep()">'+(QI===QSEQ.length-1?"Finish":"Next question")+'</button>';}
  else{QTRIED=true;btn.classList.add("no");btn.disabled=true;fb.innerHTML='<b style="color:var(--color-bad)">\u2717 Not quite \u2014 try another.</b>';}
}

/* ===================== ENGINE ===================== */
var CUR=0;var CHECK='<svg class="ic" viewBox="0 0 24 24" style="stroke-width:3"><path d="M5 13l4 4L19 7"/></svg>';
var BOOK='<svg class="ic" viewBox="0 0 24 24"><path d="M4 5.5A2 2 0 0 1 6 4h12v15H6a2 2 0 0 0-2 2z"/></svg>';
var doneSet={};
function loadDone(){try{(JSON.parse(localStorage.getItem("devsecops_done")||"[]")).forEach(function(id){doneSet[id]=1})}catch(e){}}
function saveDone(){try{localStorage.setItem("devsecops_done",JSON.stringify(Object.keys(doneSet)))}catch(e){}}
function isDone(i){return !!doneSet[LESSONS[i].id]}
function setDone(id){doneSet[id]=1;saveDone();updateProgress();renderSide();}
function updateProgress(){if(window.renderGuide)renderGuide();var total=LESSONS.filter(function(l){return !l.ref}).length;
  var d=LESSONS.filter(function(l){return !l.ref&&doneSet[l.id]}).length;var p=Math.round(100*d/Math.max(1,total));
  $("#progfill").style.transform="scaleX("+(p/100)+")";$("#progtxt").textContent=p+"%";}
function renderSide(){
  var el=$("#side"),h="",part=null,mod=null,n=0;
  LESSONS.forEach(function(L,i){
    if(L.part!==part){part=L.part;h+='<div class="part">'+esc(part)+'</div>';mod=null;}
    if(L.module!==mod){mod=L.module;h+='<div class="mod">'+esc(mod)+'</div>';}
    var cls="lesson"+(isDone(i)?" done":"")+(i===CUR?" active":"")+(L.ref?" ref":"");
    var num=L.ref?"":'<span class="num">'+String(++n).padStart(2,"0")+'</span>';
    h+='<button class="'+cls+'" type="button" onclick="go('+i+')"><span class="tick">'+(L.ref?BOOK:(isDone(i)?CHECK:""))+'</span>'+esc(L.title)+num+'</button>';
  });
  el.innerHTML=h;
}
function renderLesson(){
  var L=LESSONS[CUR],lnum=0;for(var k=0;k<=CUR;k++)if(!LESSONS[k].ref)lnum++;
  var tot=LESSONS.filter(function(l){return !l.ref}).length;
  var gn=L.ref?"":'<div class="lstep">'+String(lnum).padStart(2,"0")+' / '+String(tot).padStart(2,"0")+'</div>';
  var h='<div class="lhead">'+gn+'<div class="crumb">'+esc(L.part)+'<span class="d"></span>'+esc(L.module)+'</div><h1>'+esc(L.title)+'</h1></div>';
  h+='<div class="lbody">'+L.body+'</div>';
  if(L.exercise){var ex=L.exercise;
    h+='<div class="exercise" id="exbox"><h3><svg class="ic" viewBox="0 0 24 24"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg> Your turn</h3>'
      +'<div class="exq"><div class="exqh"><span class="exlbl">Concept</span><span class="verdict" id="exv1"></span></div><p>'+ex.q+'</p>'
        +'<textarea id="exin1" spellcheck="false" placeholder="type your answer"></textarea>'
        +'<div class="exrow"><button class="btn sm" type="button" onclick="hintOne(1)">Hint</button><button class="btn sm" type="button" onclick="revealOne(1)">Reveal</button></div>'
        +'<p class="exhint" id="exhint1" style="display:none">'+ex.qhint+'</p></div>'
      +'<div class="exq"><div class="exqh"><span class="exlbl">Command</span><span class="verdict" id="exv2"></span></div><p>'+ex.code+'</p>'
        +'<textarea id="exin2" spellcheck="false">'+esc(ex.starter||"")+'</textarea>'
        +'<div class="exrow"><button class="btn sm" type="button" onclick="hintOne(2)">Hint</button><button class="btn sm" type="button" onclick="revealOne(2)">Reveal</button></div>'
        +'<p class="exhint" id="exhint2" style="display:none">'+ex.chint+'</p></div>'
      +'<div class="exrow exrow-main"><button class="btn primary sm" type="button" onclick="checkExercise()">Check answer</button><span class="verdict" id="exv"></span></div></div>';
  }
  var isLast=CUR===LESSONS.length-1;
  var next=isLast?"":'<button class="btn" type="button" onclick="go('+(CUR+1)+')">Next</button>';
  var right;
  if(L.ref||L.exercise){right=next;}
  else{right=(isDone(CUR)?'<button class="btn" disabled>Completed</button>':'<button class="btn primary" type="button" onclick="markRead()">Mark as done</button>')+(next?" "+next:"");}
  h+='<div class="lnav"><button class="btn" type="button" onclick="go('+(CUR-1)+')" '+(CUR===0?"disabled":"")+'>Previous</button><div class="g">'+right+'</div></div>';
  $("#cinner").innerHTML=h;$("#reading").scrollTop=0;
  if(L.onRender)L.onRender();
  if(window.updatePartNav)updatePartNav();
}
function go(i){if(i<0||i>=LESSONS.length)return;CUR=i;renderSide();renderLesson();$("#rail").classList.remove("open");syncScrim();}
function markRead(){setDone(LESSONS[CUR].id);renderLesson();}
function setV(id,has,ok){var e=$("#"+id);if(!e)return;if(!has){e.className="verdict";e.textContent="";}else{e.className="verdict "+(ok?"ok":"no");e.textContent=ok?"\u2713":"\u2717";}}
function checkExercise(){var ex=LESSONS[CUR].exercise,a=$("#exin1").value,b=$("#exin2").value,v=$("#exv");
  if(!a.trim()&&!b.trim()){v.className="verdict no";v.textContent="fill in both fields";return;}
  var okA=a.trim()&&(ex.qre?ex.qre.test(a):norm(a).indexOf(norm(ex.qsol))>=0);
  var okB=b.trim()&&(ex.re?ex.re.test(b):norm(b).indexOf(norm(ex.solution))>=0);
  setV("exv1",a.trim(),okA);setV("exv2",b.trim(),okB);
  if(okA&&okB){v.className="verdict ok";v.textContent="\u2713 Both correct";var box=$("#exbox");if(box)box.classList.add("solved");setDone(LESSONS[CUR].id);}
  else{v.className="verdict no";v.textContent="\u2717 not yet \u2014 fix the one marked \u2717";}
}
function hintOne(n){var el=$("#exhint"+n);if(el)el.style.display="block";}
function revealOne(n){var ex=LESSONS[CUR].exercise;if(n===1)$("#exin1").value=ex.qsol;else $("#exin2").value=ex.solution;}
function syncScrim(){var o=$("#rail").classList.contains("open");$("#scrim").classList.toggle("show",o);}
$("#railtoggle").addEventListener("click",function(){$("#rail").classList.toggle("open");syncScrim();});
$("#scrim").addEventListener("click",function(){$("#rail").classList.remove("open");syncScrim();});
document.addEventListener("keydown",function(e){if(e.key==="Escape"){$("#rail").classList.remove("open");syncScrim();}});

/* ---- part nav ---- */
function partLabel(p){var m=String(p).split(":");return (m.length>1?m[m.length-1]:p).trim();}
function partList(){var out=[],seen={};LESSONS.forEach(function(L){if(!seen[L.part]){seen[L.part]=1;out.push(L.part)}});return out;}
function firstIndexOfPart(p){for(var i=0;i<LESSONS.length;i++)if(LESSONS[i].part===p)return i;return 0;}
function renderPartNav(){var el=$("#partnav");el.innerHTML=partList().map(function(p){return '<button class="pill" type="button" data-part="'+escA(p)+'" onclick="goPart(this.getAttribute(\'data-part\'))">'+esc(partLabel(p))+'</button>'}).join("");}
function goPart(p){go(firstIndexOfPart(p))}
function updatePartNav(){var cur=LESSONS[CUR]?LESSONS[CUR].part:null;$$("#partnav .pill").forEach(function(b){b.classList.toggle("active",b.getAttribute("data-part")===cur)});}
window.go=go;window.goPart=goPart;window.markRead=markRead;window.checkExercise=checkExercise;window.hintOne=hintOne;window.revealOne=revealOne;window.answerQuiz=answerQuiz;window.buildQuizSeq=buildQuizSeq;window.renderQuizStep=renderQuizStep;window.setDone=setDone;window.renderSide=renderSide;window.DEMO=DEMO;window.updatePartNav=updatePartNav;window.$=$;window.QI=QI;

/* ===================== DEMOS ===================== */
DEMO.ci=function(){
  var sts=$$("#demo-ci .st"),msg=$("#plmsg"),run=$("#runpl"),fail=$("#failtest");if(!run)return;
  run.addEventListener("click",function(){
    sts.forEach(function(s){s.classList.remove("ok","fail")});msg.textContent="running";msg.className="dmsg";run.disabled=true;
    var order=["build","scan","package","deploy"],i=0,bad=fail.checked;
    (function step(){if(i>=order.length){run.disabled=false;return;}
      var s=sts[i];
      if(order[i]==="scan"&&bad){s.classList.add("fail");msg.textContent="blocked at scan: critical CVE";msg.className="dmsg bad";run.disabled=false;return;}
      if(order[i]==="deploy"){s.classList.add("gate");msg.textContent="shipped: scan clean";msg.className="dmsg ok";run.disabled=false;return;}
      s.classList.add("ok");i++;setTimeout(step,420);})();
  });
};
DEMO.tf=function(){var res=$$("#demo-tf .res"),msg=$("#tfmsg");if(!msg)return;
  function set(c,m){res.forEach(function(r){r.className="res"+(c?" "+c:"")});msg.textContent=m;}
  $("#tf-plan").addEventListener("click",function(){set("plan","plan: + 2 to add")});
  $("#tf-apply").addEventListener("click",function(){set("applied","apply complete: 2 added")});
  $("#tf-destroy").addEventListener("click",function(){set("","destroy complete: 0 resources")});
};
DEMO.dep=function(){var ds=$$("#dsteps .res"),run=$("#dep-run"),ap=$("#dep-approve"),msg=$("#depmsg");if(!run)return;
  function reset(){ds.forEach(function(d){d.className="res"})}
  run.addEventListener("click",function(){reset();run.disabled=true;ap.disabled=true;msg.textContent="pulling image";msg.className="dmsg";ds[0].classList.add("plan");
    setTimeout(function(){ds[0].className="res applied";ds[1].classList.add("vuln");msg.textContent="scanning: 3 CVEs in base";msg.className="dmsg bad";},800);
    setTimeout(function(){ds[1].className="res vuln";ds[2].classList.add("plan");msg.textContent="patch available, approve";msg.className="dmsg";ap.disabled=false;},1600);});
  ap.addEventListener("click",function(){ap.disabled=true;ds[2].className="res applied";ds[3].classList.add("plan");msg.textContent="rebuilding on patched base";
    setTimeout(function(){ds[3].className="res applied";ds[1].className="res applied";msg.textContent="0 critical, clean";msg.className="dmsg ok";run.disabled=false;},700);});
};
DEMO.k8s=function(){var nodes=$$("#knodes .knode");if(!nodes.length)return;var readyEl=$("#kready"),seq=0,pods=[];
  function id(){seq++;return "pod-"+(0x3a+seq).toString(16)}
  function least(){var c=nodes.map(function(n){return n.querySelectorAll(".kpod").length}),m=0;for(var i=1;i<c.length;i++)if(c[i]<c[m])m=i;return m;}
  function ready(){return pods.filter(function(p){return p.state==="Running"}).length}
  function render(){nodes.forEach(function(n){$$(".kpod",n).forEach(function(e){e.remove()})});
    pods.forEach(function(p){var el=document.createElement("button");el.type="button";el.className="kpod"+(p.state==="Pending"?" booting":"");el.textContent=p.id+"  "+p.state;
      el.addEventListener("click",function(){kill(p)});p.el=el;nodes[p.node].appendChild(el);});readyEl.textContent=ready();}
  function schedule(){var node=least(),p={id:id(),node:node,state:"Pending"};pods.push(p);render();
    setTimeout(function(){p.state="Running";render();},1000);}
  function kill(p){if(p.state==="terminating")return;p.state="terminating";if(p.el)p.el.classList.add("dying");readyEl.textContent=ready();
    setTimeout(function(){pods=pods.filter(function(x){return x!==p});render();if(pods.filter(function(x){return x.state!=="terminating"}).length<2)schedule();},320);}
  pods=[{id:id(),node:0,state:"Running"},{id:id(),node:1,state:"Running"}];render();
};
DEMO.gauge=function(){var fill=$("#gfill"),val=$("#cpuval"),sp=$("#spikebtn"),ca=$("#calmbtn"),msg=$("#gmsg"),pr=$("#gprob");if(!sp)return;
  function setv(v,hot){fill.style.transform="scaleX("+(v/100)+")";fill.classList.toggle("hot",hot);val.textContent=Math.round(v);val.classList.toggle("hot",hot);}
  setv(8,false);
  sp.addEventListener("click",function(){setv(91,true);msg.textContent="risk 91, over threshold";msg.className="dmsg bad";pr.textContent="Critical: prototype pollution in lodash < 4.17.21";pr.className="gprob on";sp.disabled=true;ca.disabled=false;});
  ca.addEventListener("click",function(){setv(9,false);msg.textContent="clean";msg.className="dmsg";pr.textContent="no advisories";pr.className="gprob";ca.disabled=true;sp.disabled=false;});
};
DEMO.sast=function(){var rows=$$("#sastlist .res"),scan=$("#sast-scan"),fix=$("#sast-fix"),msg=$("#sastmsg");if(!scan)return;
  scan.addEventListener("click",function(){rows.forEach(function(r){r.className="res vuln"});msg.textContent="3 findings, build fails";msg.className="dmsg bad";fix.disabled=false;scan.disabled=true;});
  fix.addEventListener("click",function(){rows.forEach(function(r){r.className="res applied";r.querySelector(".st2").textContent="fixed";});msg.textContent="0 findings, gate passes";msg.className="dmsg ok";fix.disabled=true;});
};


/* ---- smart guide: what is still to finish ---- */
function renderGuide(){var g=$("#guide");if(!g)return;var left=[];
  LESSONS.forEach(function(L,i){if(!L.ref&&!isDone(i))left.push({i:i,t:L.title});});
  if(!left.length){g.innerHTML='<div class="empty">All sections finished. You can reach 100%.</div>';return;}
  g.innerHTML='<h4>Still to finish ('+left.length+')</h4>'+left.map(function(x){return '<button class="gi" type="button" onclick="go('+x.i+');hideGuide()"><span class="d"></span>'+esc(x.t)+'</button>';}).join("");}
function showGuide(){renderGuide();var g=$("#guide");if(g)g.classList.add("show");}
function hideGuide(){var g=$("#guide");if(g)g.classList.remove("show");}
window.hideGuide=hideGuide;window.renderGuide=renderGuide;
(function(){var btn=$("#guidebtn"),g=$("#guide");if(!btn||!g)return;var gt;
  btn.addEventListener("mouseenter",function(){clearTimeout(gt);showGuide();});
  btn.addEventListener("mouseleave",function(){gt=setTimeout(hideGuide,240);});
  g.addEventListener("mouseenter",function(){clearTimeout(gt);});
  g.addEventListener("mouseleave",function(){gt=setTimeout(hideGuide,240);});
  btn.addEventListener("click",function(){g.classList.contains("show")?hideGuide():showGuide();});
  btn.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();showGuide();}if(e.key==="Escape")hideGuide();});
})();

/* ---- launch gate ---- */
(function(){var gate=$("#gate");
  function boot(){loadDone();renderSide();renderPartNav();updateProgress();go(0);}
  if(!gate){boot();return;}
  if(reduce){gate.classList.add("gone");setTimeout(function(){gate.remove()},50);boot();return;}
  var b=$("#gword"),bar=$("#gbar"),done=false;
  var word="DevSecOps",i=0;
  function paint(n){b.innerHTML=esc(word.slice(0,n))+'<span class="car">|</span>';}
  function nx(){if(i<=word.length){paint(i);i++;setTimeout(nx,120);}else{b.innerHTML=esc(word);}}
  setTimeout(nx,180);boot();
  var start=null,DUR=1700;
  function finish(){if(done)return;done=true;gate.classList.add("gone");setTimeout(function(){gate.remove()},520);}
  function prog(ts){if(start===null)start=ts;var k=Math.min(1,(ts-start)/DUR);bar.style.transform="scaleX("+k+")";if(k<1&&!done)requestAnimationFrame(prog);else if(!done)setTimeout(finish,220);}
  requestAnimationFrame(prog);
  addEventListener("keydown",function(e){if(e.key==="Enter")finish()});gate.addEventListener("click",finish);
})();
</script>
</body>
</html>
"""
HTML = HTML.replace("__SO__", SO).replace("__JB__", JB)
out = pathlib.Path("/home/claude/dev/projects/devsecops-course.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
