#!/usr/bin/env python3
import base64, pathlib
F = pathlib.Path("/home/claude/dev/assets/fonts")
def b64(n): return base64.b64encode((F/n).read_bytes()).decode()
SO = b64("sora.woff2")
JB = b64("jetbrains-mono.woff2")

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DevOps Lab: Learn by Shipping</title>
<meta name="description" content="A hands-on DevOps course: learn CI/CD, containers, infrastructure as code, orchestration and observability through concept lessons and interactive practice with real commands.">
<style>
/* Hallmark · pre-emit critique: P5 H4 E4 S4 R5 V4 · weakest: keep the warm drift behind opaque reading panels */
@font-face{font-family:"Sora";src:url(data:font/woff2;base64,__SO__) format("woff2");font-weight:100 800;font-display:swap;font-style:normal}
@font-face{font-family:"JetBrains Mono";src:url(data:font/woff2;base64,__JB__) format("woff2");font-weight:100 800;font-display:swap;font-style:normal}
:root{
  --color-void:oklch(16% 0.014 65);
  --color-panel:oklch(20% 0.016 65);
  --color-panel-2:oklch(24% 0.018 65);
  --color-rail:oklch(29% 0.02 65);
  --color-line:oklch(33% 0.022 65);
  --color-ink:oklch(95% 0.01 72);
  --color-ink-2:oklch(78% 0.015 68);
  --color-muted:oklch(63% 0.018 66);
  --color-amber:oklch(82% 0.14 75);
  --color-gold:oklch(87% 0.12 88);
  --color-teal:oklch(80% 0.1 200);
  --color-good:oklch(77% 0.15 150);
  --color-bad:oklch(64% 0.2 22);
  --color-on-amber:oklch(20% 0.04 70);
  --color-amber-soft:oklch(82% 0.14 75 / 0.13);
  --color-good-soft:oklch(77% 0.15 150 / 0.16);
  --color-bad-soft:oklch(64% 0.2 22 / 0.15);
  --color-code-bg:oklch(13% 0.012 65);
  --color-shadow:oklch(0% 0 0 / 0.5);
  --color-scrim:oklch(0% 0 0 / 0.5);
  --color-shadow2:oklch(0% 0 0 / 0.42);
  --tok-key:var(--color-gold);--tok-str:var(--color-good);--tok-num:var(--color-teal);--tok-com:var(--color-muted);
  --font-display:"Sora",system-ui,sans-serif;
  --font-mono:"JetBrains Mono",ui-monospace,monospace;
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
.lhead{position:relative;margin-bottom:var(--s6)}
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
.note{border-left:2px solid var(--color-amber);background:var(--color-amber-soft);padding:var(--s3) var(--s4);border-radius:0 8px 8px 0;margin:var(--s4) 0}
.note.bad{border-color:var(--color-bad);background:var(--color-bad-soft)}
.note b{color:var(--color-ink)}
table.tbl{border-collapse:collapse;width:100%;margin:var(--s4) 0;font-size:14px;border:1px solid var(--color-line);box-shadow:0 10px 26px -16px var(--color-shadow2)}
table.tbl th,table.tbl td{border-bottom:1px solid var(--color-line);border-right:1px solid var(--color-line);padding:var(--s2) var(--s3);text-align:left}
table.tbl tr:last-child td{border-bottom:0}table.tbl th:last-child,table.tbl td:last-child{border-right:0}
table.tbl th{background:var(--color-amber-soft);font:600 12.5px/1.3 var(--font-display);color:var(--color-amber)}
table.tbl td code{font-size:12.5px}

.codeblock{background:var(--color-code-bg);border:1px solid var(--color-line);border-radius:10px;margin:var(--s4) 0;overflow:hidden;box-shadow:0 12px 30px -16px var(--color-shadow2)}
.codeblock .cbhead{display:flex;align-items:center;gap:var(--s2);padding:var(--s2) var(--s4);border-bottom:1px solid var(--color-line)}
.codeblock .cbhead .t{color:var(--color-muted);font:600 12px/1 var(--font-display)}
.codeblock pre{margin:0;padding:var(--s4);color:var(--color-ink-2);font:13px/1.7 var(--font-mono);overflow:auto;white-space:pre}
.tok-key{color:var(--tok-key);font-weight:600}.tok-str{color:var(--tok-str)}.tok-num{color:var(--tok-num)}.tok-com{color:var(--tok-com);font-style:italic}

/* exercise */
.exercise{border:1px solid var(--color-amber-soft);border-radius:12px;padding:var(--s5);margin:var(--s6) 0;background:var(--color-amber-soft);box-shadow:0 16px 42px -18px var(--color-shadow2)}
.exercise.solved{border-color:var(--color-good)}
.exercise h3{margin:0 0 var(--s2);color:var(--color-amber);text-transform:none;letter-spacing:-.01em;font:650 16px/1.3 var(--font-display);display:flex;align-items:center;gap:var(--s2)}
.exercise p{margin:0 0 var(--s3);color:var(--color-ink-2);font-size:14.5px}
.exercise textarea{width:100%;min-height:68px;background:var(--color-code-bg);color:var(--color-ink);border:1px solid var(--color-line);border-radius:9px;padding:var(--s3);font:13.5px/1.6 var(--font-mono);resize:vertical;outline:none}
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
.demo{border:1px solid var(--color-line);border-radius:10px;margin:var(--s4) 0;overflow:hidden;background:var(--color-panel);box-shadow:0 12px 30px -16px var(--color-shadow2)}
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

/* buttons */
.btn{display:inline-flex;align-items:center;gap:var(--s2);border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);padding:var(--s2) var(--s4);border-radius:9px;cursor:pointer;font:600 13px/1 var(--font-display);transition:border-color .15s,color .15s}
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
.qcard{border:1px solid var(--color-amber-soft);border-radius:12px;padding:var(--s5);background:var(--color-amber-soft);box-shadow:0 16px 42px -18px var(--color-shadow2)}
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
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">
<div class="scrim" id="scrim"></div>

<div class="topbar">
  <button class="railtoggle" id="railtoggle" type="button" aria-label="Lessons"><svg class="ic" viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
  <div class="brand"><span class="m">dev</span><div class="wm">DevOps Lab<small>learn by shipping · G.M.I</small></div></div>
  <div class="partnav" id="partnav"></div>
  <div class="tright">
    <div class="progresswrap" id="guidebtn" tabindex="0" role="button" aria-label="What is still to finish"><div class="progressbar"><span id="progfill"></span></div><small id="progtxt">0%</small></div>
    <a class="iconbtn" href="devsecops-course.html" title="DevSecOps track" aria-label="DevSecOps track"><svg class="ic" viewBox="0 0 24 24"><path d="M12 3l7 4v5c0 4-3 7-7 9-4-2-7-5-7-9V7z"/></svg></a>
    <div class="guide" id="guide" role="tooltip"></div>
  </div>
</div>

<div class="stage">
  <nav class="rail" id="rail" aria-label="lessons"><div id="side"></div></nav>
  <main class="reading" id="reading"><div class="cinner" id="cinner"></div></main>
</div>

</div>

<div id="gate" aria-hidden="true">
  <div class="gatewrap"><h1 class="gword" id="gword" aria-label="DevOps"></h1><div class="gbar"><i id="gbar"></i></div><div class="gskip">press enter to skip</div></div>
</div>

<script>
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}

/* ---- background: warm gradient drift ---- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,blobs=[];
  function build(){var d=[["--color-amber",0.42],["--color-gold",0.36],["--color-teal",0.3]];blobs=[];
    for(var i=0;i<d.length;i++)blobs.push({x:Math.random(),y:Math.random(),vx:(Math.random()-.5)*9e-4,vy:(Math.random()-.5)*9e-4,r:d[i][1],c:d[i][0],ph:Math.random()*6.28});}
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}
  resize();build();addEventListener("resize",resize,{passive:true});var raf=null;
  function frame(t){ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation="lighter";var rb=Math.max(W,H);var tt=t*0.001;
    for(var i=0;i<blobs.length;i++){var b=blobs[i];b.x+=b.vx;b.y+=b.vy;if(b.x<-.15||b.x>1.15)b.vx*=-1;if(b.y<-.15||b.y>1.15)b.vy*=-1;
      var cx=b.x*W,cy=b.y*H,r=b.r*rb*(0.92+0.08*Math.sin(t*3e-4+b.ph));
      var pulse=1+0.22*Math.sin(tt*0.7+b.ph);var rr=r*pulse;
      var g=ctx.createRadialGradient(cx,cy,0,cx,cy,rr);g.addColorStop(0,col(b.c));g.addColorStop(0.55,"transparent");g.addColorStop(1,"transparent");
      ctx.globalAlpha=0.15+0.07*Math.sin(tt*0.9+b.ph);ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,rr,0,6.283);ctx.fill();}
    ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);}
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---- helpers ---- */
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function escA(s){return esc(s).replace(/"/g,"&quot;")}
var KW=/\b(FROM|RUN|CMD|COPY|WORKDIR|EXPOSE|ENV|ENTRYPOINT|resource|provider|variable|output|module|terraform|init|plan|apply|destroy|kubectl|get|scale|rollout|delete|describe|create|npm|docker|build|push|pull|git|clone|commit|image|replicas|deployment|service|namespace|stages|script|only|when|npm|node)\b/g;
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
{id:'c-intro',part:'Part 1: Concepts',module:'Foundations',title:'What DevOps is',
 body:'<p><b>DevOps</b> is a way of working that joins development and operations so software moves from idea to production continuously, safely and fast. It replaces manual hand-offs with one automated, repeatable path and a culture of shared ownership.</p>'
 +'<p>Work flows around a loop: <b>plan, code, build, test, release, deploy, operate, monitor</b>, and the monitoring feeds the next plan. The goal is a short, reliable feedback cycle, small changes shipped often, and problems caught early.</p>'
 +'<h3>Why it matters</h3><ul><li><b>Speed</b>, changes reach users in minutes, not weeks.</li><li><b>Safety</b>, automated gates catch regressions before release.</li><li><b>Repeatability</b>, the same steps run the same way every time.</li></ul>'
 +'<div class="note"><b>Mental model:</b> everything that can be automated is automated and version-controlled, so a release is boring and reversible rather than a risky event.</div>'
 +'<p>Part 1 teaches the ideas. Part 2 is hands-on practice where you run and write the real commands.</p>',
 exercise:{q:'DevOps keeps the feedback ____ short (one word).',qre:/\bloop\b/i,qsol:'loop',code:'Type the Git command that shows the state of your working tree.',starter:'',re:/git\s+status/i,solution:'git status',qhint:'Picture the shape a cycle makes when it keeps repeating.',chint:'One Git subcommand summarises staged, unstaged and untracked files, without changing anything.'}},

{id:'c-cicd',part:'Part 1: Concepts',module:'Deliver',title:'Continuous integration & delivery',
 body:'<p><b>Continuous integration (CI)</b> means every change is merged often and automatically built and tested, so integration problems surface immediately instead of at the end.</p>'
 +'<p>A <b>pipeline</b> is an ordered set of <b>stages</b>, for example build, test, package, deploy. Each stage must pass before the next runs; a failing stage stops the pipeline.</p>'
 +'<p><b>Continuous delivery</b> keeps the app always in a releasable state, with deployment one approval away. <b>Continuous deployment</b> goes further and releases automatically once the pipeline is green.</p>'
 +codeblock('stages:\n  - build\n  - test      # the gate: fail here, stop here\n  - package\n  - deploy    # automatic, or behind a manual approval','pipeline, in principle')
 +'<div class="note"><b>Key idea:</b> the pipeline is the single source of truth for “is this change good?”. If it is green, the change is shippable; if it is red, nothing ships.</div>',
 exercise:{q:'A pipeline step that waits for a person to approve is a ____ ____ (two words).',qre:/manual\s+gate/i,qsol:'manual gate',code:'In a CI YAML job, the key that lists the commands to run is ____ (write it with the colon).',starter:'',re:/steps\s*:/i,solution:'steps:',qhint:'First word: a human does it. Second word: a checkpoint that halts flow until approved.',chint:'The YAML key is the plural of a single action a job performs (add the colon).'}},

{id:'c-containers',part:'Part 1: Concepts',module:'Package',title:'Containers',
 body:'<p>A <b>container</b> bundles an application with its dependencies into one image that runs identically on any machine, which removes the “works on my machine” problem.</p>'
 +'<p>Containers share the host kernel, so they start in seconds and are far lighter than <b>virtual machines</b>, which each carry a full operating system.</p>'
 +'<h3>Images and layers</h3><p>An image is built in <b>layers</b> from a recipe. Layers are cached and reused between builds, and a small base image keeps the result lean. Images are <b>immutable</b>: you rebuild rather than patch in place, and push the result to a <b>registry</b> to run it anywhere.</p>'
 +'<div class="note"><b>Container vs VM:</b> a VM virtualises hardware and boots an OS; a container virtualises the OS and ships just your app and its libraries. Same isolation goal, very different weight.</div>',
 exercise:{q:'Containers are lighter than virtual machines because they share the host ____.',qre:/\bkernel\b/i,qsol:'kernel',code:'Complete the base-image line for a small Node 20 image: <code>FROM node:20-____</code>',starter:'FROM node:20-',re:/node:20-alpine/i,solution:'FROM node:20-alpine',qhint:'The one OS component containers borrow from the host instead of shipping their own.',chint:'The tiny musl-based base variant, named after a European mountain range.'}},

{id:'c-iac',part:'Part 1: Concepts',module:'Provision',title:'Infrastructure as code',
 body:'<p><b>Infrastructure as code (IaC)</b> describes servers, networks and services in text files that are versioned and reviewed like application code, instead of being clicked together by hand.</p>'
 +'<p>Most IaC tools are <b>declarative</b>: you state the <b>desired state</b> and the tool computes the changes needed to reach it. Running it twice changes nothing the second time, a property called <b>idempotence</b>.</p>'
 +'<h3>State and reproducibility</h3><p>The tool records what it created in a <b>state</b> file, kept in shared remote storage so a team has one source of truth. Because the whole setup is code, an identical environment can be rebuilt from scratch and torn down on demand.</p>'
 +'<div class="note"><b>Declarative vs imperative:</b> declarative says <i>what</i> the result should be and lets the tool find the steps; imperative lists the steps yourself. IaC favours declarative, so the same file always converges to the same result.</div>',
 exercise:{q:'Running the same IaC twice changes nothing: this property is called ____.',qre:/idempoten/i,qsol:'idempotence',code:'Write the Terraform command that previews changes without applying them.',starter:'terraform ',re:/terraform\s+plan/i,solution:'terraform plan',qhint:'A maths-flavoured word for an operation whose repeat has no further effect.',chint:'The Terraform subcommand that shows a diff but writes nothing.'}},

{id:'c-orch',part:'Part 1: Concepts',module:'Operate',title:'Orchestration',
 body:'<p>Once an app runs in many containers across many machines, something must place them, keep them alive and connect them. That job is <b>orchestration</b>.</p>'
 +'<p>You declare a <b>desired state</b>, for example “run three replicas of this service”, and a controller continuously compares reality to that intent. If a replica dies, it schedules a replacement, so the running count returns to the target on its own. This is <b>self-healing</b>.</p>'
 +'<h3>Services and scaling</h3><p>A <b>service</b> gives a changing set of replicas one stable address and load-balances across them. <b>Scaling</b> is changing the desired count, and health checks decide when a replica is ready for traffic or must be restarted.</p>'
 +'<div class="note"><b>Key idea:</b> you manage <i>desired state</i>, not individual servers. The platform does the reconciling, which is what makes the system resilient.</div>',
 exercise:{q:'A dead replica replaced automatically to meet the desired count is called ____ ____ (two words).',qre:/self[-\s]?heal/i,qsol:'self-healing',code:'In a Kubernetes manifest, the field that sets how many pods you want is ____ (with the colon).',starter:'',re:/replicas\s*:/i,solution:'replicas:',qhint:'Hyphenated: the system repairs itself with no human in the loop.',chint:'The manifest field is the plural of one copy of a pod (add the colon).'}},

{id:'c-obs',part:'Part 1: Concepts',module:'Observe',title:'Observability',
 body:'<p><b>Observability</b> is being able to tell what a running system is doing and why. It rests on three signals: <b>metrics</b> (numbers over time, like CPU), <b>logs</b> (events), and <b>traces</b> (a request’s path through services).</p>'
 +'<p>A monitoring server collects metrics on a fixed interval. A <b>trigger</b> (or alert rule) watches those metrics, and when a threshold is crossed it raises a <b>problem</b>, ranked by severity, so a human is told before users feel it.</p>'
 +'<h3>From monitoring to SLOs</h3><p>Mature teams track <b>service level indicators</b> such as latency and error rate against targets, and alert on the targets rather than on raw noise, which keeps on-call focused on what actually hurts users.</p>'
 +'<div class="note"><b>Key idea:</b> you cannot operate what you cannot see. Instrument first, then alert on the few signals that map to real user pain.</div>',
 exercise:{q:'The three observability signals are metrics, logs and ____.',qre:/\btraces?\b/i,qsol:'traces',code:'Write a conventional HTTP path an app exposes for health checks.',starter:'',re:/\/?health(z|check)?\b/i,solution:'/health',qhint:'The third signal follows one request as it hops across services.',chint:'A short HTTP path, leading slash, that an app exposes to report it is alive.'}},

{id:'h-ci',part:'Part 2: Hands-on',module:'Practice',title:'Run a pipeline',
 body:'<p>Pipelines run as stages. Below, the test stage is the gate: tick “a failing test” and run it, and the pipeline stops before anything ships.</p>'
 +'<div class="demo" id="demo-ci"><div class="dh">pipeline</div><div class="db">'
 +'<div class="pl"><div class="st" data-s="build">build</div><div class="st" data-s="test">test</div><div class="st" data-s="package">package</div><div class="st gate" data-s="deploy">deploy</div></div>'
 +'<div class="drow"><label style="display:flex;gap:8px;align-items:center;font-size:13.5px;color:var(--color-ink-2);cursor:pointer"><input type="checkbox" id="failtest" style="accent-color:var(--color-amber)">a failing test</label>'
 +'<button class="btn sm" id="runpl" type="button">Run pipeline</button><span class="dmsg" id="plmsg">ready</span></div></div></div>'
 +'<p>In a pipeline the test step usually runs the project’s own test command. For a Node project that is one line.</p>',
 onRender:function(){DEMO.ci()},
 exercise:{q:'Merging and testing every change automatically is called continuous ____.',qre:/integrat/i,qsol:'integration',code:'Write the command a CI stage runs to execute a Node project’s test suite.',starter:'',re:/npm\s+(run\s+)?test/i,solution:'npm test',qhint:'The word behind the I in CI.',chint:'Node package manager, then the script name that runs the suite.'}},

{id:'h-docker',part:'Part 2: Hands-on',module:'Practice',title:'Write a Dockerfile',
 body:'<p>A Dockerfile is the recipe for an image. Each instruction adds a cached layer; start from a small base and copy dependencies before source so the dependency layer is reused across builds.</p>'
 +codeblock('FROM node:20-alpine\nWORKDIR /app\nCOPY package*.json ./\nRUN npm ci --omit=dev\nCOPY . .\nCMD ["node", "server.js"]','Dockerfile')
 +'<div class="note"><b>Why this order:</b> dependencies change less often than source, so copying and installing them first lets Docker reuse that layer until the lockfile changes.</div>'
 +'<p>Choosing a small base image keeps the final image lean and quick to pull.</p>',
 exercise:{q:'The file that defines how a container image is built is called a ____.',qre:/dockerfile/i,qsol:'Dockerfile',code:'Complete the base-image line for a small Node 20 image: <code>FROM node:20-____</code>',starter:'FROM node:20-',re:/node:20-alpine/i,solution:'FROM node:20-alpine',qhint:'One file, no extension, capital first letter: the recipe for an image.',chint:'The tiny base variant, named after a European mountain range.'}},

{id:'h-tf',part:'Part 2: Hands-on',module:'Practice',title:'Provision with Terraform',
 body:'<p>Terraform describes resources declaratively. The workflow is always the same: <b>plan</b> to preview, <b>apply</b> to make it real, <b>destroy</b> to remove it. Try it below.</p>'
 +'<div class="demo" id="demo-tf"><div class="dh">terraform</div><div class="db">'
 +'<div class="drow" style="margin-top:0"><button class="btn sm" id="tf-plan" type="button">plan</button><button class="btn sm" id="tf-apply" type="button">apply</button><button class="btn sm" id="tf-destroy" type="button">destroy</button><span class="dmsg" id="tfmsg">no state</span></div>'
 +'<div class="reslist" style="margin-top:12px"><div class="res" data-r><span class="mk"></span><span>compute_instance.web</span><span class="st2">small</span></div><div class="res" data-r><span class="mk"></span><span>firewall.web</span><span class="st2">:443</span></div></div></div></div>'
 +codeblock('resource "compute_instance" "web" {\n  machine_type = "small"\n  image        = var.image\n}','main.tf'),
 onRender:function(){DEMO.tf()},
 exercise:{q:'Terraform records what it manages in a ____ file.',qre:/\bstate\b/i,qsol:'state',code:'Write the Terraform command that previews changes <b>without</b> applying them.',starter:'terraform ',re:/terraform\s+plan/i,solution:'terraform plan',qhint:'The file Terraform diffs the real world against.',chint:'The subcommand that shows the diff and applies nothing.'}},

{id:'h-deploy',part:'Part 2: Hands-on',module:'Practice',title:'Deploy with a gate',
 body:'<p>A delivery pipeline both provisions infrastructure and ships the image onto it. A production release usually waits behind a <b>manual approval</b> while earlier stages stay automatic. Run the sequence and approve the release.</p>'
 +'<div class="demo" id="demo-dep"><div class="dh">deploy</div><div class="db">'
 +'<div class="reslist" id="dsteps"><div class="res" data-d="0"><span class="mk"></span><span>provision infrastructure</span><span class="st2">terraform apply</span></div><div class="res" data-d="1"><span class="mk"></span><span>push image</span><span class="st2">docker push</span></div><div class="res" data-d="2"><span class="mk"></span><span>await approval</span><span class="st2">manual gate</span></div><div class="res" data-d="3"><span class="mk"></span><span>release is live</span><span class="st2">in production</span></div></div>'
 +'<div class="drow"><button class="btn sm" id="dep-run" type="button">Run deploy</button><button class="btn sm" id="dep-approve" type="button" disabled>Approve</button><span class="dmsg" id="depmsg">idle</span></div></div></div>'
 +'<div class="note"><b>Secrets and state</b> stay outside the repository, in the remote backend and the CI secret store, so nothing sensitive is committed.</div>',
 onRender:function(){DEMO.dep()},
 exercise:{q:'A release that swaps traffic between two identical environments is ____-____ deployment (two words, hyphen).',qre:/blue[-\s]?green/i,qsol:'blue-green',code:'Write the Terraform command that creates the infrastructure.',starter:'terraform ',re:/terraform\s+apply/i,solution:'terraform apply',qhint:'Two colours, hyphenated: traffic swaps between two identical stacks.',chint:'The Terraform subcommand that actually creates the resources.'}},

{id:'h-k8s',part:'Part 2: Hands-on',module:'Practice',title:'Orchestrate & self-heal',
 body:'<p>A Deployment keeps a desired number of replicas alive. Click a pod to delete it and watch the controller schedule a replacement so the count returns to two, with no human action.</p>'
 +'<div class="demo" id="demo-k8s"><div class="dh">deployment/web, desired 2</div><div class="db">'
 +'<div class="knodes" id="knodes"><div class="knode" data-n="0"><div class="kh">node-1</div></div><div class="knode" data-n="1"><div class="kh">node-2</div></div><div class="knode" data-n="2"><div class="kh">node-3</div></div></div>'
 +'<div class="kstate">ready <b id="kready">2</b> / 2</div></div></div>'
 +codeblock('kubectl scale deployment/web --replicas=3','kubectl'),
 onRender:function(){DEMO.k8s()},
 exercise:{q:'Adding more replicas to handle load (rather than a bigger machine) is ____ scaling.',qre:/horizontal/i,qsol:'horizontal',code:'Write the command to scale a deployment named <code>web</code> to <b>3</b> replicas.',starter:'kubectl scale ',re:/kubectl\s+scale\b.*web.*replicas\s*=\s*3/i,solution:'kubectl scale deployment/web --replicas=3',qhint:'More boxes, not a bigger box.',chint:'Use kubectl scale on the deployment and set the replica-count flag to 3.'}},

{id:'h-monitor',part:'Part 2: Hands-on',module:'Practice',title:'Alert on a threshold',
 body:'<p>A trigger watches a metric and fires when it crosses a threshold. Push the load past the line and a problem is raised; settle it to clear.</p>'
 +'<div class="demo" id="demo-gauge"><div class="dh">trigger: cpu &gt; 90</div><div class="db">'
 +'<div class="gtop">CPU <b id="cpuval">4</b><span>%</span></div><div class="gwrap"><div class="gauge-bar"><i id="gfill"></i></div><div class="thr"></div></div>'
 +'<div class="drow"><button class="btn sm" id="spikebtn" type="button">Spike the load</button><button class="btn sm" id="calmbtn" type="button" disabled>Settle</button><span class="dmsg" id="gmsg">nominal</span></div>'
 +'<div class="gprob" id="gprob">no problems</div></div></div>'
 +'<p>Container platforms use the same idea for health: a probe polls an app’s health endpoint to decide readiness and restarts.</p>',
 onRender:function(){DEMO.gauge()},
 exercise:{q:'The probe that decides whether a pod should receive traffic is the ____ probe.',qre:/readiness/i,qsol:'readiness',code:'Write a conventional HTTP path an app exposes for health checks.',starter:'',re:/\/?health(z|check)?\b/i,solution:'/health',qhint:'The probe that gates traffic, not the one that restarts a wedged pod.',chint:'A short HTTP path with a leading slash that reports the app is alive.'}},

{id:'cheatsheet',part:'Reference',module:'Reference',title:'Cheat sheet',ref:true,
 body:'<p>One-screen command reference across the chain.</p>'
 +'<h2>CI and Docker</h2><table class="tbl"><tr><th>Command</th><th>Does</th></tr>'
 +'<tr><td><code>npm ci</code></td><td>install exact deps in CI</td></tr><tr><td><code>npm test</code></td><td>run the test suite (the gate)</td></tr>'
 +'<tr><td><code>docker build -t app .</code></td><td>build an image from the Dockerfile</td></tr><tr><td><code>docker push app</code></td><td>send the image to a registry</td></tr></table>'
 +'<h2>Terraform</h2><table class="tbl"><tr><th>Command</th><th>Does</th></tr>'
 +'<tr><td><code>terraform init</code></td><td>set up the backend and providers</td></tr><tr><td><code>terraform plan</code></td><td>preview changes</td></tr>'
 +'<tr><td><code>terraform apply</code></td><td>create or update infrastructure</td></tr><tr><td><code>terraform destroy</code></td><td>tear it all down</td></tr></table>'
 +'<h2>Kubernetes</h2><table class="tbl"><tr><th>Command</th><th>Does</th></tr>'
 +'<tr><td><code>kubectl apply -f app.yml</code></td><td>apply a manifest</td></tr><tr><td><code>kubectl get pods</code></td><td>list the pods</td></tr>'
 +'<tr><td><code>kubectl scale ... --replicas=N</code></td><td>change the replica count</td></tr><tr><td><code>kubectl rollout status</code></td><td>wait for a rollout</td></tr></table>'},

{id:'quiz',part:'Reference',module:'Assessment',title:'Quiz',ref:true,
 body:'<p>Shuffled questions across DevOps fundamentals and the stack, easy to hard. Each must be answered correctly to advance; your first-try score is tracked.</p><div id="quizbox"></div>',
 onRender:function(){buildQuizSeq();renderQuizStep()}}
];

/* ===================== QUIZ DATA ===================== */
var QUIZ=[
 {s:"F",d:"Easy",q:"What triggers a CI pipeline?",o:["a push to the repository","a nightly cron only","a manual server reboot","nothing, it is always on"],c:"a push to the repository",e:"CI runs on every change pushed, giving fast feedback."},
 {s:"F",d:"Easy",q:"A failing test stage should...",o:["stop the pipeline before deploy","be ignored","deploy anyway","email the user only"],c:"stop the pipeline before deploy",e:"A failing gate blocks broken code from shipping."},
 {s:"F",d:"Easy",q:"A manual gate is...",o:["a step that waits for human approval","a test run by hand","a firewall rule","a container"],c:"a step that waits for human approval",e:"Someone approves before the release continues."},
 {s:"F",d:"Medium",q:"terraform plan does what?",o:["shows changes without applying them","deletes infrastructure","pushes an image","runs tests"],c:"shows changes without applying them",e:"plan is a dry-run diff of desired vs current state."},
 {s:"F",d:"Medium",q:"Why keep Terraform state in S3?",o:["so a team shares one state and avoids drift","to make the app faster","to store secrets in the repo","it is required to compile"],c:"so a team shares one state and avoids drift",e:"Remote state is shared and lockable."},
 {s:"F",d:"Medium",q:"A deleted pod under a Deployment of 2 replicas...",o:["is replaced automatically to return to 2","takes the app down","stays gone","needs a manual rebuild"],c:"is replaced automatically to return to 2",e:"The controller reconciles to the desired count."},
 {s:"F",d:"Hard",q:"A monitoring trigger is...",o:["a rule over metrics that raises a problem","a kind of container","a deploy gate","a base image"],c:"a rule over metrics that raises a problem","e":"When the rule is met, a problem is raised by severity."},
 {s:"S",d:"Easy",q:"Why choose a small base image like alpine?",o:["it keeps the image small","it runs tests faster","it adds more layers","it encrypts the app"],c:"it keeps the image small",e:"Smaller base, smaller final image and faster pulls."},
 {s:"S",d:"Easy",q:"What controls which ports are reachable on an EC2 instance?",o:["a security group","the Dockerfile","the test stage","the registry"],c:"a security group",e:"Security groups are the instance-level firewall."},
 {s:"S",d:"Medium",q:"A Kubernetes Service provides...",o:["one stable address load-balanced across pods","a place to store images","a test runner","a secret store"],c:"one stable address load-balanced across pods",e:"It selects pods by label and balances traffic."},
 {s:"S",d:"Medium",q:"Which command changes a deployment\u2019s replica count?",o:["kubectl scale ... --replicas=N","docker build","terraform plan","npm test"],c:"kubectl scale ... --replicas=N",e:"scale sets the desired replica count."},
 {s:"S",d:"Medium",q:"Items in a monitoring server are collected...",o:["on a fixed interval","only when a human checks","once at startup","never"],c:"on a fixed interval",e:"Agents sample metrics continuously."},
 {s:"S",d:"Hard",q:"Which best describes immutable, layered Docker images?",o:["each instruction is a cached layer reused across builds","the image changes at runtime","layers are random","only one layer is allowed"],c:"each instruction is a cached layer reused across builds",e:"Caching unchanged layers speeds rebuilds."},
 {s:"S",d:"Hard",q:"Readiness and liveness probes in Kubernetes poll...",o:["an app health endpoint on an interval","the registry","the Terraform state","the CI runner"],c:"an app health endpoint on an interval",e:"Readiness gates traffic; liveness restarts a wedged pod."},
 {s:"F",d:"Easy",q:"What does CD most often stand for?",o:["continuous delivery","central deployment","code debugging","cluster daemon"],c:"continuous delivery",e:"CD is continuous delivery (or deployment)."},
 {s:"F",d:"Easy",q:"Where is infrastructure as code kept?",o:["in version control","on one admin laptop","in a wiki","in email"],c:"in version control",e:"IaC files are versioned like app code."},
 {s:"F",d:"Medium",q:"A canary release...",o:["ships to a small subset of users first","deletes the old version at once","skips the tests","is a kind of container"],c:"ships to a small subset of users first",e:"Canary limits blast radius by releasing to a few users first."},
 {s:"F",d:"Medium",q:"GitOps treats what as the source of truth?",o:["a Git repository","a spreadsheet","the production server","the CI logs"],c:"a Git repository",e:"Desired state lives in Git; a controller reconciles to it."},
 {s:"F",d:"Hard",q:"Idempotence means applying the same change twice...",o:["has the same result as applying it once","doubles the resources","always errors","is forbidden"],c:"has the same result as applying it once",e:"Re-running converges to the same state."},
 {s:"F",d:"Hard",q:"Shift-left means...",o:["moving quality and security earlier in the pipeline","deploying only on Mondays","scaling the left region","left-aligning logs"],c:"moving quality and security earlier in the pipeline",e:"Catch issues early, where they are cheap to fix."},
 {s:"S",d:"Easy",q:"A container registry stores...",o:["images","running pods","logs","secrets"],c:"images",e:"Registries hold built images to pull on deploy."},
 {s:"S",d:"Easy",q:"A container image is...",o:["immutable; you rebuild to change it","edited live in production","a running process","a virtual machine"],c:"immutable; you rebuild to change it",e:"Images are immutable artifacts."},
 {s:"S",d:"Medium",q:"A rolling update...",o:["replaces pods gradually with no downtime","stops all pods then starts new ones","only runs once","needs a new cluster"],c:"replaces pods gradually with no downtime",e:"Old and new run together briefly to avoid downtime."},
 {s:"S",d:"Medium",q:"Horizontal scaling adds more...",o:["instances or replicas","CPU to one machine","disk only","log lines"],c:"instances or replicas",e:"Horizontal adds instances; vertical makes one bigger."},
 {s:"S",d:"Hard",q:"A failing liveness probe makes Kubernetes...",o:["restart the container","delete the node","scale to zero","ignore it"],c:"restart the container",e:"Liveness failures restart the pod container."},
 {s:"S",d:"Hard",q:"Terraform state drift is when...",o:["real infrastructure differs from the state file","the plan is empty","the lockfile is missing","a container restarts"],c:"real infrastructure differs from the state file",e:"Manual changes outside Terraform cause drift."}
];
var SNAME={F:"Fundamentals",S:"The stack"};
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
function loadDone(){try{(JSON.parse(localStorage.getItem("devops_done")||"[]")).forEach(function(id){doneSet[id]=1})}catch(e){}}
function saveDone(){try{localStorage.setItem("devops_done",JSON.stringify(Object.keys(doneSet)))}catch(e){}}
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
  var gn=L.ref?"":'<div class="ghostnum">'+String(lnum).padStart(2,"0")+'</div>';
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
window.go=go;window.goPart=goPart;window.markRead=markRead;window.checkExercise=checkExercise;window.hintOne=hintOne;window.revealOne=revealOne;window.answerQuiz=answerQuiz;window.buildQuizSeq=buildQuizSeq;window.renderQuizStep=renderQuizStep;window.setDone=setDone;window.renderSide=renderSide;window.updatePartNav=updatePartNav;window.$=$;window.QI=QI;

/* ===================== DEMOS ===================== */
DEMO.ci=function(){
  var sts=$$("#demo-ci .st"),msg=$("#plmsg"),run=$("#runpl"),fail=$("#failtest");if(!run)return;
  run.addEventListener("click",function(){
    sts.forEach(function(s){s.classList.remove("ok","fail")});msg.textContent="running";msg.className="dmsg";run.disabled=true;
    var order=["build","test","package","deploy"],i=0,bad=fail.checked;
    (function step(){if(i>=order.length){run.disabled=false;return;}
      var s=sts[i];
      if(order[i]==="test"&&bad){s.classList.add("fail");msg.textContent="stopped at test";msg.className="dmsg bad";run.disabled=false;return;}
      if(order[i]==="deploy"){s.classList.add("gate");msg.textContent="deployed after approval";msg.className="dmsg ok";run.disabled=false;return;}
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
  run.addEventListener("click",function(){reset();run.disabled=true;ap.disabled=true;msg.textContent="provisioning";msg.className="dmsg";ds[0].classList.add("plan");
    setTimeout(function(){ds[0].className="res applied";ds[1].classList.add("plan");msg.textContent="pushing image";},800);
    setTimeout(function(){ds[1].className="res applied";ds[2].classList.add("plan");msg.textContent="waiting for approval";ap.disabled=false;},1600);});
  ap.addEventListener("click",function(){ap.disabled=true;ds[2].className="res applied";ds[3].classList.add("plan");msg.textContent="releasing";
    setTimeout(function(){ds[3].className="res applied";msg.textContent="live on AWS";msg.className="dmsg ok";run.disabled=false;},700);});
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
  setv(4,false);
  sp.addEventListener("click",function(){setv(93,true);msg.textContent="cpu 93%, over threshold";msg.className="dmsg bad";pr.textContent="Problem: High CPU on web-01";pr.className="gprob on";sp.disabled=true;ca.disabled=false;});
  ca.addEventListener("click",function(){setv(5,false);msg.textContent="nominal";msg.className="dmsg";pr.textContent="no problems";pr.className="gprob";ca.disabled=true;sp.disabled=false;});
};
/* proof-of-work demo removed: the course is pure teaching */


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
  var word="DevOps",i=0;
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
out = pathlib.Path("/home/claude/dev/projects/devops-course.html")
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
