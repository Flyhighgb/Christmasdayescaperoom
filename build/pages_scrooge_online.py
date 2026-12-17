"""Scrooge's Safe Online: animated, randomised, replayable escape room (daily safe, 3 difficulties, badges)."""
from layout import page, faq_html, faq_schema, spec_table, byline, DOMAIN, PERSON_ID

PATH = "play-online/scrooges-safe-online/"
NAME = "Scrooge’s Safe Online"

CSS = r"""<style>
.ss{background:#120c08;color:#f3e9d6;border-radius:22px;padding:14px;margin-top:28px;box-shadow:0 18px 40px rgba(0,0,0,.25);position:relative;overflow:hidden}
.ss a{color:#ffd98a}
.ss h2,.ss h3{color:#ffe7b0;font-family:var(--serif,Georgia,serif)}
.ss-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:2px 4px 10px}
.ss-chip{display:inline-flex;align-items:center;gap:6px;background:#2a1d14;border:1px solid #4a3424;border-radius:999px;padding:4px 12px;font-size:.9rem;font-variant-numeric:tabular-nums}
.ss-btn{font:600 .95rem var(--sans);border:0;border-radius:999px;padding:10px 18px;cursor:pointer;background:#c9a24a;color:#1d1a16;transition:transform .15s,background .15s}
.ss-btn:hover{transform:translateY(-1px);background:#e0b95c}
.ss-btn.ghost{background:transparent;color:#f3e9d6;border:1px solid #6b4d34}
.ss-btn.small{padding:6px 12px;font-size:.85rem}
.ss-btn:disabled{opacity:.45;cursor:default;transform:none}
.ss.fs{position:fixed;inset:0;z-index:2000;border-radius:0;margin:0;overflow-y:auto;padding:10px 14px;-webkit-overflow-scrolling:touch}
.ss:fullscreen{width:100%;height:100%}
.ss.fs .ss-bar{position:sticky;top:-10px;z-index:4;background:#120c08;padding-top:6px}
@media (min-width:900px){.ss.fs .ss-stage{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(340px,1fr);gap:16px;align-items:start}.ss.fs .ss-scene{position:sticky;top:52px}.ss.fs .ss-side .ss-say{margin-top:0}}
@media (max-width:899px){.ss.fs .ss-scene{position:sticky;top:44px;z-index:3}}
.ss-scene{border-radius:14px;overflow:hidden;line-height:0;position:relative;background:#000}
.ss-scene svg{width:100%;height:auto;display:block}
.ss-say{background:#2a1d14;border:1px solid #4a3424;border-radius:14px;padding:12px 16px;margin-top:10px;min-height:64px}
.ss-say .who{font-weight:800;color:#ffd98a;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase}
.ss-say .txt{font-family:var(--serif,Georgia,serif);font-size:1.1rem;line-height:1.5}
.ss-puz{background:#fbf3e2;color:#1d1a16;border-radius:14px;padding:16px;margin-top:10px;animation:ssup .5s ease both}
.ss-puz h3{color:#5a1f12;margin:0 0 6px}
.ss-puz .msg{min-height:1.4em;font-weight:700;margin:8px 0 0}
.ss-puz .msg.good{color:#1f6b45}.ss-puz .msg.bad{color:#b3263a}
.ss-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:10px}
.ss-in{font:700 1.3rem var(--sans);letter-spacing:.2em;text-transform:uppercase;padding:8px 12px;border:2px solid #c9b48a;border-radius:10px;width:11em;max-width:100%;background:#fff}
.ss-ledger{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.ss-ledger .slot{background:#2a1d14;border:1px dashed #6b4d34;border-radius:10px;padding:6px 10px;font-size:.85rem;min-width:120px}
.ss-ledger .slot b{display:block;font-size:1.4rem;color:#ffd98a;font-family:var(--serif,Georgia,serif)}
.ss-ledger .slot.got{border-style:solid;border-color:#c9a24a;animation:sspop .6s ease}
.ss-links{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:10px 0}
.ss-link{width:46px;height:58px;border:5px solid #8a8f96;border-radius:22px;display:grid;place-items:center;font:800 1.4rem var(--sans);color:#1d1a16;background:#eef0f2;animation:ssswing 2.4s ease-in-out infinite;transform-origin:50% -10px}
.ss-link:nth-child(2n){animation-delay:-.6s}.ss-link:nth-child(3n){animation-delay:-1.2s}
.ss-wheel{overflow-x:auto;margin-top:8px;padding-bottom:4px}
.ss-strip{display:flex;font:700 .95rem var(--mono,monospace)}
.ss-strip span{flex:0 0 26px;text-align:center;padding:4px 0;border:1px solid #e0d2b4;background:#fff}
.ss-strip.bot span{background:#fdeed0;transition:transform .35s cubic-bezier(.3,1.4,.6,1)}
.ss-strip.top span{background:#e9eef3}
.ss-strip span.lab{flex:0 0 46px;font:700 .7rem var(--sans);background:#5a1f12!important;color:#fff;text-transform:uppercase;display:flex;align-items:center;justify-content:center}
.ss-glyphs{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin:10px 0}
.ss-glyphs svg{width:44px;height:44px;background:#fff;border:1px solid #e0d2b4;border-radius:6px}
.ss-key{display:grid;grid-template-columns:repeat(auto-fill,minmax(52px,1fr));gap:6px;margin-top:8px}
.ss-key div{text-align:center;font:700 .8rem var(--sans);background:#fff;border:1px solid #e0d2b4;border-radius:6px;padding:3px}
.ss-key svg{width:30px;height:30px;display:block;margin:0 auto}
.ss-feast{background:linear-gradient(#8b2a1e,#6d1f16);border-radius:16px;padding:16px;display:flex;flex-wrap:wrap;gap:6px;justify-content:center;font-size:2rem;box-shadow:inset 0 -12px 0 rgba(0,0,0,.18)}
.ss-feast span{display:inline-block;animation:ssbob 2.6s ease-in-out infinite}
.ss-bells{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px;max-width:420px}
.ss-bell{aspect-ratio:1;border-radius:18px;border:3px solid rgba(0,0,0,.25);font-size:2rem;cursor:pointer;transition:transform .1s,filter .1s,box-shadow .1s;filter:brightness(.7)}
.ss-bell.lit{filter:brightness(1.25);transform:scale(1.08);box-shadow:0 0 24px currentColor}
.ss-bell:disabled{cursor:default}
.ss-safe{display:flex;gap:10px;justify-content:center;margin:14px 0;perspective:600px}
.ss-tum{background:#2f3439;border-radius:12px;padding:6px;text-align:center;box-shadow:inset 0 0 10px #000}
.ss-tum button{display:block;width:52px;border:0;background:#4a5056;color:#fff;border-radius:8px;font-size:1rem;cursor:pointer;padding:4px}
.ss-tum .win{height:56px;overflow:hidden;margin:6px 0;background:#e9e1cf;border-radius:6px;position:relative}
.ss-tum .roll{transition:transform .35s cubic-bezier(.3,1.3,.6,1)}
.ss-tum .roll div{height:56px;line-height:56px;font:800 2rem var(--mono,monospace);color:#1d1a16}
.ss-shake{animation:ssshake .45s}
.ss-door{transform-box:fill-box;transform-origin:100% 50%;animation:ssdoor 1.2s cubic-bezier(.3,1.3,.6,1) both}
@keyframes ssdoor{from{transform:scaleX(-1.9)}to{transform:scaleX(1)}}
.ss-start{padding:8px 6px}
.ss-modes{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));margin:12px 0}
.ss-modes button{text-align:left;font:inherit;color:#f3e9d6;background:#2a1d14;border:2px solid #4a3424;border-radius:14px;padding:12px;cursor:pointer;transition:border-color .15s,transform .15s}
.ss-modes button:hover,.ss-modes button:focus{border-color:#c9a24a;transform:translateY(-2px)}
.ss-modes strong{display:block;color:#ffd98a;font-size:1.05rem}
.ss-modes small{display:block;color:#cdbfa6;margin-top:4px}
.ss-badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ss-badge{display:flex;gap:8px;align-items:center;background:#2a1d14;border:1px solid #4a3424;border-radius:12px;padding:6px 10px;font-size:.82rem;max-width:240px}
.ss-badge i{font-style:normal;font-size:1.4rem}
.ss-badge.locked{opacity:.38;filter:grayscale(1)}
.ss-badge.new{border-color:#ffd98a;animation:sspop .8s ease}
.ss-tabs{display:flex;gap:6px;margin:6px 0 4px}
.ss-tabs button{font:600 .85rem var(--sans);border:1px solid #6b4d34;background:transparent;color:#f3e9d6;border-radius:999px;padding:5px 12px;cursor:pointer}
.ss-tabs button[aria-pressed=true]{background:#c9a24a;color:#1d1a16;border-color:#c9a24a}
.ss-win{text-align:center;padding:10px}
.ss-stars{font-size:2.6rem;letter-spacing:.1em}
.ss-stars span{display:inline-block;animation:sspop .6s ease both}
.ss-stars span:nth-child(2){animation-delay:.25s}.ss-stars span:nth-child(3){animation-delay:.5s}
.ss-coin{position:absolute;top:-30px;font-size:1.6rem;animation:ssfall linear forwards;pointer-events:none;z-index:3}
#ss-ghost{transition:opacity 1.2s ease,transform 1.2s ease;opacity:0;transform:translateY(30px)}
#ss-ghost.in{opacity:.96;transform:translateY(0)}
#ss-ghost.in .float{animation:ssfloat 3.4s ease-in-out infinite}
.ss-flame{transform-box:fill-box;transform-origin:50% 100%;animation:ssflick .18s ease-in-out infinite alternate}
.ss-flame.b{animation-duration:.23s;animation-delay:-.1s}.ss-flame.c{animation-duration:.31s}
.ss-snow circle{animation:sssnow linear infinite}
#ss-pend{transform-box:view-box;transform-origin:330px 128px;animation:sspend 2s ease-in-out infinite alternate}
#ss-hh,#ss-mh{transform-box:view-box;transform-origin:330px 100px;transition:transform 1.6s cubic-bezier(.4,1.6,.5,1)}
#ss-glow{animation:ssglow 4s ease-in-out infinite}
#ss-chalo{animation:ssglow 2.5s ease-in-out infinite}
.ss-steam path{animation:sssteam 2.7s ease-in-out infinite}
@keyframes sssteam{0%{transform:translateY(0);opacity:0}30%{opacity:.4}100%{transform:translateY(-18px);opacity:0}}
#ss-bg,#ss-mid,#ss-fg,#ss-ghostwrap{transition:transform .35s ease-out}
.ss-dust circle{animation:ssdust linear infinite;opacity:.6}
.ss-embers circle{animation:ssember ease-out infinite}
.ss-rays{transform-box:fill-box;transform-origin:50% 50%;animation:ssspin 30s linear infinite}
.ss-fog{animation:ssfog 14s ease-in-out infinite alternate}
#ss-scrooge.scared{animation:ssshiver .14s linear infinite}
@keyframes ssdust{0%{transform:translate(0,0)}50%{transform:translate(14px,-18px)}100%{transform:translate(0,0)}}
@keyframes ssember{0%{transform:translateY(0);opacity:1}100%{transform:translate(8px,-90px);opacity:0}}
@keyframes ssspin{to{transform:rotate(360deg)}}
@keyframes ssfog{from{transform:translateX(-30px)}to{transform:translateX(30px)}}
@keyframes ssshiver{0%,100%{transform:translateX(0)}50%{transform:translateX(1.5px)}}
@keyframes ssflick{from{transform:scale(1,1)}to{transform:scale(.88,1.12)}}
@keyframes sssnow{from{transform:translateY(-20px)}to{transform:translateY(170px)}}
@keyframes sspend{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}
@keyframes ssfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes ssglow{0%,100%{opacity:.55}50%{opacity:.75}}
@keyframes ssup{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes sspop{0%{transform:scale(.4);opacity:0}70%{transform:scale(1.15);opacity:1}100%{transform:scale(1)}}
@keyframes ssswing{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes ssbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes ssshake{0%,100%{transform:translateX(0)}20%,60%{transform:translateX(-8px)}40%,80%{transform:translateX(8px)}}
@keyframes ssfall{to{transform:translateY(900px) rotate(540deg)}}
@media (prefers-reduced-motion:reduce){.ss *,.ss *::before{animation:none!important;transition:none!important}}
</style>"""

GAME_HTML = """
<section class="ss" id="ss" aria-label="Scrooge’s Safe online game">
<div class="ss-bar"><strong style="font-family:var(--serif,Georgia,serif);color:#ffe7b0">🔐 Scrooge’s Safe</strong>
<span><span class="ss-chip" id="ss-timer" hidden>⏱ <span id="ss-clock">00:00</span></span>
<button class="ss-btn ghost small" id="ss-hint" hidden>💡 Hint</button>
<button class="ss-btn ghost small" id="ss-mute" aria-pressed="false">🔔 Sound on</button>
<button class="ss-btn small" id="ss-fs">⛶ Full screen</button></span></div>
<div class="ss-stage"><div class="ss-scene" id="ss-scene"></div>
<div class="ss-side"><div id="ss-start" class="ss-start"></div>
<div id="ss-play" hidden>
<div class="ss-say" aria-live="polite"><div class="who" id="ss-who"></div><div class="txt" id="ss-txt"></div></div>
<div id="ss-puz"></div>
<div class="ss-ledger" id="ss-ledger" aria-label="Numbers the ghosts gave you"></div>
</div>
<div id="ss-end" hidden></div>
</div></div>
</section>"""

GAME_JS = r"""<script>
(function(){
var R=document.getElementById('ss'),$=function(i){return document.getElementById(i)};
var fsBtn=$('ss-fs');
function isFs(){return document.fullscreenElement===R||document.webkitFullscreenElement===R||R.classList.contains('fs-fake')}
function setFsUI(){var on=isFs();R.classList.toggle('fs',on);fsBtn.textContent=on?'✕ Exit full screen':'⛶ Full screen';document.documentElement.style.overflow=R.classList.contains('fs-fake')?'hidden':''}
fsBtn.onclick=function(){
 if(isFs()){if(R.classList.contains('fs-fake'))R.classList.remove('fs-fake');else{var ex=document.exitFullscreen||document.webkitExitFullscreen;if(ex)ex.call(document)}setFsUI();return}
 var req=R.requestFullscreen||R.webkitRequestFullscreen;
 if(req){try{var pr=req.call(R);if(pr&&pr.catch)pr.catch(function(){R.classList.add('fs-fake');setFsUI()})}catch(e){R.classList.add('fs-fake')}}else R.classList.add('fs-fake');
 setFsUI()};
document.addEventListener('fullscreenchange',setFsUI);document.addEventListener('webkitfullscreenchange',setFsUI);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&R.classList.contains('fs-fake')){R.classList.remove('fs-fake');setFsUI()}});
var URLP='christmasescaperoom.co.uk/play-online/scrooges-safe-online/';
function ld(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}
function sv(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var ST=ld('ss-stats',{plays:0,wins:{},best:{},badges:[],days:{}});ST.days=ST.days||{};ST.badges=ST.badges||[];ST.best=ST.best||{};ST.wins=ST.wins||{};
var muted=ld('ss-mute',false);
// ---------- random ----------
function hs(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function pick(r,a){return a[Math.floor(r()*a.length)]}
function ri(r,a,b){return a+Math.floor(r()*(b-a+1))}
function today(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function prettyDay(){return new Date().toLocaleDateString('en-GB',{day:'numeric',month:'short'})}
// ---------- sound ----------
var AC=null;
function tone(f,d,type,vol,delay){if(muted)return;try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();var t=AC.currentTime+(delay||0),o=AC.createOscillator(),g=AC.createGain();o.type=type||'sine';o.frequency.value=f;g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(vol||.2,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+d+.05)}catch(e){}}
function bong(n){for(var i=0;i<n;i++){tone(196,2.2,'sine',.3,i*.9);tone(392,1.6,'sine',.12,i*.9);tone(587,1,'triangle',.05,i*.9)}}
function yay(){[523,659,784,1047].forEach(function(f,i){tone(f,.35,'triangle',.18,i*.11)})}
function nope(){tone(140,.35,'sawtooth',.06)}
var NOTES=[392,494,587,698];
function setMute(m){muted=m;sv('ss-mute',m);var b=$('ss-mute');b.textContent=m?'🔕 Sound off':'🔔 Sound on';b.setAttribute('aria-pressed',m?'true':'false')}
$('ss-mute').onclick=function(){setMute(!muted)};setMute(muted);
// ---------- scene ----------
function flame(x,y,s,cls,col){return '<path class="ss-flame '+(cls||'')+'" d="M'+x+' '+y+' c'+(-7*s)+' '+(-6*s)+' '+(-7*s)+' '+(-15*s)+' 0 '+(-24*s)+' c'+(7*s)+' '+(9*s)+' '+(7*s)+' '+(18*s)+' 0 '+(24*s)+'z" fill="'+(col||'#ffcc4d')+'"/>'}
function fire(x,y,s,cls){return flame(x,y,s*1.25,cls,'url(#ss-fo)')+flame(x,y,s*.9,cls+' b','#ffb43a')+flame(x,y-1,s*.5,cls+' c','#fff3b8')}
function L(a){return a.join('')}
function P(pts,fill,ex){return '<polygon points="'+pts+'" fill="'+fill+'" '+(ex||'')+'/>'}
function lerp(a,b,t){return a+(b-a)*t}
// vanishing point
var VX=400,VY=170;
function toVP(x,y,k){return [(x+(VX-x)*k).toFixed(1),(y+(VY-y)*k).toFixed(1)]}
function scene(){
 var i,snow='',dust='',embers='',boards='',books='',steam='';
 for(i=0;i<30;i++){var x=468+((i*37)%154),d=(4+(i%5)*1.3).toFixed(1),dl=(-(i*0.7)%6).toFixed(1);snow+='<circle cx="'+x+'" cy="'+(40+(i*13)%30)+'" r="'+(1+(i%3)*.6)+'" fill="#fff" opacity=".9" style="animation-duration:'+d+'s;animation-delay:'+dl+'s"/>'}
 for(i=0;i<16;i++){dust+='<circle cx="'+(470+(i*29)%200)+'" cy="'+(210+(i*47)%190)+'" r="'+(0.8+(i%3)*.5)+'" fill="#e8eefc" style="animation-delay:-'+(i*1.3).toFixed(1)+'s;animation-duration:'+(9+i%5*2)+'s"/>'}
 for(i=0;i<10;i++){embers+='<circle cx="'+(176+(i*11)%52)+'" cy="288" r="1.5" fill="#ffb43a" style="animation-delay:-'+(i*.37).toFixed(2)+'s;animation-duration:'+(1.8+(i%4)*.5)+'s"/>'}
 for(i=-8;i<=16;i++){var xf=-160+i*60;var xb=VX+(xf-VX)*(130/250);boards+='<line x1="'+xb.toFixed(1)+'" y1="300" x2="'+xf+'" y2="420" stroke="#120a05" stroke-width="1.4" opacity=".75"/>'}
 [[312,'#1a0f08'],[330,'#1a0f08'],[352,'#1a0f08'],[382,'#1a0f08']].forEach(function(r){var y=r[0];var t=(y-300)/120;boards+='<line x1="'+lerp(110,0,t*1.2).toFixed(0)+'" y1="'+y+'" x2="'+lerp(690,800,t*1.2).toFixed(0)+'" y2="'+y+'" stroke="'+r[1]+'" stroke-width=".8" opacity=".35"/>'});
 // bookcase on left wall: far x=100, near x=22
 var bc=function(x){var t=(100-x)/78;return {top:lerp(64,28,t),bot:lerp(296,335,t)}};
 var cols=['#6e1a1a','#1f4a3a','#4a3215','#2b3a5c','#7a5a1a','#3d1f3a','#5a2a12'];
 for(var sh=0;sh<5;sh++){for(var b=0;b<9;b++){var x1=96-b*8.2,x2=x1-7.2,A=bc(x1),B=bc(x2),f1=sh/5+.02,f2=(sh+1)/5-.03,hgt=.75+((b*7+sh*3)%4)*.06;
   var y1a=lerp(A.top,A.bot,f1),y2a=lerp(A.top,A.bot,f2),y1b=lerp(B.top,B.bot,f1),y2b=lerp(B.top,B.bot,f2);
   var ta=y2a-(y2a-y1a)*hgt,tb=y2b-(y2b-y1b)*hgt;
   books+=P(x1.toFixed(1)+','+ta.toFixed(1)+' '+x2.toFixed(1)+','+tb.toFixed(1)+' '+x2.toFixed(1)+','+y2b.toFixed(1)+' '+x1.toFixed(1)+','+y2a.toFixed(1),cols[(b+sh*2)%7],'stroke="#0d0805" stroke-width=".5"')}
  var S=bc(100),N=bc(22),fy=(sh+1)/5;books+='<line x1="100" y1="'+lerp(S.top,S.bot,fy).toFixed(1)+'" x2="22" y2="'+lerp(N.top,N.bot,fy).toFixed(1)+'" stroke="#3a2210" stroke-width="3"/>'}
 for(i=0;i<3;i++){steam+='<path d="M'+(176+i*7)+' 300 q-6 -10 0 -20 q6 -10 0 -20" fill="none" stroke="#fff" stroke-width="2" opacity=".35" style="animation-delay:-'+(i*.9)+'s"/>'}
 return '<svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Scrooge in his nightcap by the fire on Christmas Eve, in a candlelit room with a grandfather clock, a moonlit window and his iron safe" id="ss-svg">'+
 '<defs>'+
  '<linearGradient id="ss-wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a2a1a"/><stop offset=".35" stop-color="#3e1c13"/><stop offset=".75" stop-color="#2e1714"/><stop offset="1" stop-color="#231a26"/></linearGradient>'+
  '<linearGradient id="ss-wallv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".35" stop-color="#000" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="ss-lwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c0d08"/><stop offset="1" stop-color="#4a2216"/></linearGradient>'+
  '<linearGradient id="ss-rwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a1a22"/><stop offset="1" stop-color="#0f0a10"/></linearGradient>'+
  '<pattern id="ss-dam" width="40" height="50" patternUnits="userSpaceOnUse"><path d="M20 5 c7 7 7 14 0 20 c-7 -6 -7 -13 0 -20z M20 30 c4 4 4 9 0 12 c-4 -3 -4 -8 0 -12z" fill="none" stroke="#d9b45a" stroke-width="1.1" opacity=".16"/></pattern>'+
  '<linearGradient id="ss-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2a14"/><stop offset="1" stop-color="#221208"/></linearGradient>'+
  '<linearGradient id="ss-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a170b"/><stop offset=".4" stop-color="#4a2c16"/><stop offset="1" stop-color="#1a0e06"/></linearGradient>'+
  '<linearGradient id="ss-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050d1f"/><stop offset="1" stop-color="#1f3a63"/></linearGradient>'+
  '<radialGradient id="ss-moon" cx="50%" cy="50%" r="50%"><stop offset=".4" stop-color="#fffbe6" stop-opacity=".6"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-moonface" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#fffef4"/><stop offset="1" stop-color="#d8d1b4"/></radialGradient>'+
  '<linearGradient id="ss-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".2"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="ss-curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3d0b0e"/><stop offset=".25" stop-color="#9a2a2e"/><stop offset=".5" stop-color="#4d0f12"/><stop offset=".75" stop-color="#a8343a"/><stop offset="1" stop-color="#3d0b0e"/></linearGradient>'+
  '<linearGradient id="ss-marble" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c2b8aa"/><stop offset=".5" stop-color="#8e8478"/><stop offset="1" stop-color="#5b544c"/></linearGradient>'+
  '<linearGradient id="ss-marbleside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5b544c"/><stop offset="1" stop-color="#3a352f"/></linearGradient>'+
  '<linearGradient id="ss-fo" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a14"/><stop offset="1" stop-color="#ff9a2a" stop-opacity=".2"/></linearGradient>'+
  '<radialGradient id="ss-fireglow" cx="25%" cy="68%" r="55%"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".5"/><stop offset=".45" stop-color="#ff8a2a" stop-opacity=".14"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-cglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd27a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-case" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a1e0c"/><stop offset=".3" stop-color="#7a4620"/><stop offset=".55" stop-color="#5a3216"/><stop offset="1" stop-color="#2e170a"/></linearGradient>'+
  '<linearGradient id="ss-caseside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#26130a"/><stop offset="1" stop-color="#120804"/></linearGradient>'+
  '<linearGradient id="ss-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a8"/><stop offset=".35" stop-color="#d9b25a"/><stop offset=".7" stop-color="#9a7430"/><stop offset="1" stop-color="#5e4416"/></linearGradient>'+
  '<radialGradient id="ss-face" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#d9c9a3"/></radialGradient>'+
  '<linearGradient id="ss-steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d868f"/><stop offset=".4" stop-color="#4a525a"/><stop offset="1" stop-color="#252a2f"/></linearGradient>'+
  '<linearGradient id="ss-steelside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a5248"/><stop offset="1" stop-color="#3a3f44"/></linearGradient>'+
  '<linearGradient id="ss-steeltop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9aa3ab"/><stop offset="1" stop-color="#6b737b"/></linearGradient>'+
  '<radialGradient id="ss-dial" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#fff0a8"/><stop offset=".5" stop-color="#c9a24a"/><stop offset="1" stop-color="#6a4c18"/></radialGradient>'+
  '<linearGradient id="ss-velvet" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0e211c"/><stop offset=".45" stop-color="#2f6352"/><stop offset=".7" stop-color="#1d4236"/><stop offset="1" stop-color="#0b1a16"/></linearGradient>'+
  '<linearGradient id="ss-velvetv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a7563"/><stop offset="1" stop-color="#13302a"/></linearGradient>'+
  '<linearGradient id="ss-gown" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a39a86"/><stop offset=".45" stop-color="#f6f0e2"/><stop offset=".75" stop-color="#ddd4c0"/><stop offset="1" stop-color="#8f8774"/></linearGradient>'+
  '<radialGradient id="ss-skin" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#f6d8b6"/><stop offset="1" stop-color="#c99872"/></radialGradient>'+
  '<linearGradient id="ss-cap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d23a46"/><stop offset="1" stop-color="#6e1018"/></linearGradient>'+
  '<pattern id="ss-tartan" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#5a1a1a"/><rect x="0" y="6" width="16" height="4" fill="#1f3a2e" opacity=".8"/><rect x="6" y="0" width="4" height="16" fill="#1f3a2e" opacity=".8"/><rect x="0" y="7.5" width="16" height="1" fill="#c9a24a" opacity=".6"/></pattern>'+
  '<linearGradient id="ss-tabletop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a5e2c"/><stop offset=".6" stop-color="#6a3a18"/><stop offset="1" stop-color="#3a1e0c"/></linearGradient>'+
  '<radialGradient id="ss-fog" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#cfd8e8" stop-opacity=".2"/><stop offset="1" stop-color="#cfd8e8" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-shadow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-vig" cx="50%" cy="48%" r="74%"><stop offset=".48" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".82"/></radialGradient>'+
  '<linearGradient id="ss-ao" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'+
  '<radialGradient id="ss-portrait" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#4a3a24"/><stop offset="1" stop-color="#140e08"/></radialGradient>'+
  // ghost gradients
  '<radialGradient id="ss-gh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#e6f2ff" stop-opacity=".7"/><stop offset="1" stop-color="#e6f2ff" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-mbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8ecf7" stop-opacity=".95"/><stop offset=".7" stop-color="#9fc4da" stop-opacity=".55"/><stop offset="1" stop-color="#9fc4da" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="ss-mshade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a7c92" stop-opacity=".55"/><stop offset=".45" stop-color="#5a7c92" stop-opacity="0"/><stop offset="1" stop-color="#5a7c92" stop-opacity=".45"/></linearGradient>'+
  '<radialGradient id="ss-pglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff8d6" stop-opacity=".95"/><stop offset=".4" stop-color="#ffe9a0" stop-opacity=".35"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-pbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#fff3c4" stop-opacity=".3"/></linearGradient>'+
  '<linearGradient id="ss-robe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0a3520"/><stop offset=".4" stop-color="#2f9a5e"/><stop offset=".6" stop-color="#1f7a46"/><stop offset="1" stop-color="#082a19"/></linearGradient>'+
  '<radialGradient id="ss-warm" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffcf70" stop-opacity=".45"/><stop offset="1" stop-color="#ffcf70" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-black" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".45" stop-color="#22222b"/><stop offset="1" stop-color="#000"/></linearGradient>'+
  '<radialGradient id="ss-smoke" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".7"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'+
  '<clipPath id="ss-win"><rect x="466" y="44" width="152" height="132"/></clipPath>'+
 '</defs>'+
 '<g id="ss-bg">'+
 // back wall
 '<rect x="108" y="0" width="584" height="302" fill="url(#ss-wall)"/><rect x="108" y="0" width="584" height="232" fill="url(#ss-dam)"/><rect x="108" y="0" width="584" height="302" fill="url(#ss-wallv)"/>'+
 '<rect x="108" y="0" width="584" height="10" fill="#2a160c"/><rect x="108" y="10" width="584" height="4" fill="#6a4020" opacity=".7"/>'+
 '<rect x="108" y="230" width="584" height="70" fill="url(#ss-wood)"/><rect x="108" y="228" width="584" height="5" fill="#7a4a22"/>'+
 L([0,1,2,3,4,5].map(function(k){return '<rect x="'+(118+k*96)+'" y="242" width="80" height="44" rx="2" fill="none" stroke="#6a3e1c" stroke-width="1.5" opacity=".8"/><line x1="'+(118+k*96)+'" y1="287" x2="'+(198+k*96)+'" y2="287" stroke="#140a04" stroke-width="1.5" opacity=".7"/>'}))+
 '<rect x="108" y="293" width="584" height="9" fill="#2a160a"/>'+
 // left wall
 P('0,-60 108,0 108,302 0,350','url(#ss-lwall)')+P('0,-60 108,0 108,232 0,254','url(#ss-dam)','opacity=".6"')+P('0,254 108,232 108,302 0,350','#2a1609')+P('0,252 108,229 108,234 0,257','#7a4a22')+P('0,342 108,294 108,302 0,350','#1c0e06')+
 // bookcase on left wall
 P('22,28 100,64 100,296 22,335','#2a1609','stroke="#4a2a12" stroke-width="3"')+books+P('100,64 108,62 108,298 100,296','#1a0d05')+
 // right wall
 P('692,0 800,-60 800,350 692,302','url(#ss-rwall)')+P('692,0 800,-60 800,254 692,232','url(#ss-dam)','opacity=".5"')+P('692,232 800,254 800,350 692,302','#1e1008')+P('692,229 800,252 800,257 692,234','#5a3519')+P('692,294 800,342 800,350 692,302','#120904')+
 // door on right wall + Marley knocker
 P('706,70 772,48 772,336 706,306','#3a2210','stroke="#1a0d05" stroke-width="3"')+P('714,86 764,68 764,180 714,186','#2e1a0c','stroke="#5a3519" stroke-width="1.5"')+P('714,206 764,202 764,318 714,296','#2e1a0c','stroke="#5a3519" stroke-width="1.5"')+
 '<ellipse cx="740" cy="190" rx="9" ry="11" fill="url(#ss-brass)"/><ellipse cx="740" cy="190" rx="5" ry="6" fill="#7d5f22"/><circle cx="738" cy="188" r="1" fill="#000"/><circle cx="742" cy="188" r="1" fill="#000"/><path d="M732 200 a8 8 0 0 0 16 0" fill="none" stroke="url(#ss-brass)" stroke-width="2.5"/><circle cx="760" cy="200" r="3" fill="url(#ss-brass)"/>'+
 // corner occlusion
 '<rect x="108" y="0" width="18" height="302" fill="url(#ss-ao)"/><rect x="674" y="0" width="18" height="302" fill="url(#ss-ao)" transform="rotate(180 683 151)"/>'+
 // floor
 P('108,302 692,302 800,350 800,420 0,420 0,350','url(#ss-floor)')+'<g>'+boards+'</g>'+
 P('108,302 692,302 700,310 100,310','#000','opacity=".35"')+
 // rug
 P('300,318 520,318 612,404 214,404','#5c1517','stroke="#2a0a0b" stroke-width="2"')+P('312,323 508,323 594,398 232,398','none','stroke="#c9a24a" stroke-width="2" opacity=".75"')+
 P('326,330 494,330 566,390 258,390','#7a2420','opacity=".8"')+
 L([0,1,2,3,4].map(function(k){var cx=lerp(330,490,k/4),fx=lerp(268,556,k/4);return P(((cx+fx)/2).toFixed(0)+',345 '+((cx+fx)/2+14).toFixed(0)+',360 '+((cx+fx)/2).toFixed(0)+',375 '+((cx+fx)/2-14).toFixed(0)+',360','#a8402e','stroke="#c9a24a" stroke-width="1" opacity=".85"')}))+
 // ===== fireplace (chimney breast protrudes) =====
 P('122,0 278,0 278,302 122,302','#4a2418')+P('122,0 278,0 278,232 122,232','url(#ss-dam)','opacity=".7"')+P('278,0 287,0 287,298 278,302','#2a120c')+
 '<rect x="160" y="56" width="80" height="94" rx="2" fill="url(#ss-brass)"/><rect x="167" y="63" width="66" height="80" fill="url(#ss-portrait)"/>'+
 '<path d="M182 143 q0 -34 18 -40 q18 6 18 40z" fill="#1d1510"/><ellipse cx="200" cy="96" rx="12" ry="15" fill="#8a7458"/><path d="M188 92 q12 -16 24 0" fill="#3a2d22"/><path d="M190 108 q10 6 20 0" stroke="#3a2d22" stroke-width="3" fill="none"/>'+
 '<rect x="138" y="176" width="124" height="126" fill="url(#ss-marble)"/>'+P('262,176 270,172 270,298 262,302','url(#ss-marbleside)')+
 P('128,168 272,168 278,162 122,162','#d6cdbf')+'<rect x="128" y="168" width="144" height="10" fill="url(#ss-marble)"/>'+P('272,168 278,162 278,172 272,178','#5b544c')+
 '<path d="M158 302 V236 a42 38 0 0 1 84 0 V302z" fill="#1a0a05"/>'+
 '<g opacity=".6">'+L([0,1,2,3,4].map(function(r){return L([0,1,2,3].map(function(c){return '<rect x="'+(162+c*20+(r%2)*10)+'" y="'+(240+r*11)+'" width="18" height="9" fill="#5a2216"/>'}))}))+'</g>'+
 '<path d="M158 302 V236 a42 38 0 0 1 84 0 V302" fill="none" stroke="#4a443d" stroke-width="4"/>'+
 '<ellipse cx="200" cy="296" rx="34" ry="6" fill="#ff7a1a" opacity=".6"/><path d="M174 296 l52 -6 M176 290 l48 6" stroke="#3a1d0c" stroke-width="7" stroke-linecap="round"/>'+
 '<g>'+fire(188,294,1.6,'')+fire(202,295,2.1,'')+fire(215,294,1.5,'')+'</g><g class="ss-embers">'+embers+'</g>'+
 '<path d="M168 300 h64 M168 300 v-9 M232 300 v-9 M180 300 v-10 M192 300 v-10 M204 300 v-10 M216 300 v-10" stroke="#151515" stroke-width="2.6"/>'+
 P('130,302 270,302 280,316 120,316','url(#ss-marble)')+'<rect x="120" y="316" width="160" height="4" fill="#4a443d"/>'+
 // mantel things
 '<rect x="138" y="146" width="8" height="16" fill="url(#ss-brass)"/><rect x="139.5" y="133" width="5" height="14" fill="#efe6d0"/>'+flame(142,133,.55)+'<rect x="254" y="146" width="8" height="16" fill="url(#ss-brass)"/><rect x="255.5" y="133" width="5" height="14" fill="#efe6d0"/>'+flame(258,133,.55)+
 '<path d="M180 162 q20 -24 40 0z" fill="#5a3519"/><circle cx="200" cy="154" r="6" fill="url(#ss-face)" stroke="#c9a24a"/>'+
 // ===== grandfather clock (box with side) =====
 '<ellipse cx="333" cy="302" rx="36" ry="5" fill="#000" opacity=".45"/>'+
 P('357,42 365,46 365,300 357,302','url(#ss-caseside)')+
 '<path d="M302 46 q28 -30 58 0z" fill="#5a3216"/><circle cx="331" cy="20" r="4" fill="url(#ss-brass)"/><circle cx="307" cy="42" r="3" fill="url(#ss-brass)"/><circle cx="355" cy="42" r="3" fill="url(#ss-brass)"/>'+
 '<rect x="304" y="46" width="54" height="76" rx="3" fill="url(#ss-case)" stroke="#1a0d05" stroke-width="1.5"/><rect x="310" y="122" width="42" height="146" fill="url(#ss-case)" stroke="#1a0d05" stroke-width="1.5"/><rect x="302" y="268" width="58" height="34" fill="url(#ss-case)" stroke="#1a0d05" stroke-width="1.5"/>'+
 '<circle cx="330" cy="100" r="23" fill="url(#ss-brass)"/><circle cx="330" cy="100" r="19.5" fill="url(#ss-face)"/>'+
 L([0,1,2,3,4,5,6,7,8,9,10,11].map(function(k){var a=k*Math.PI/6,big=k%3===0;return '<line x1="'+(330+(big?12:15)*Math.sin(a)).toFixed(1)+'" y1="'+(100-(big?12:15)*Math.cos(a)).toFixed(1)+'" x2="'+(330+17.5*Math.sin(a)).toFixed(1)+'" y2="'+(100-17.5*Math.cos(a)).toFixed(1)+'" stroke="#2b2118" stroke-width="'+(big?2:1)+'"/>'}))+
 '<line id="ss-hh" x1="330" y1="100" x2="330" y2="89" stroke="#1d1a16" stroke-width="3" stroke-linecap="round" style="transform:rotate(330deg)"/>'+
 '<line id="ss-mh" x1="330" y1="100" x2="330" y2="84" stroke="#1d1a16" stroke-width="1.8" stroke-linecap="round" style="transform:rotate(300deg)"/><circle cx="330" cy="100" r="2.4" fill="#7d5f22"/>'+
 '<rect x="317" y="134" width="26" height="118" rx="12" fill="#120904"/><g id="ss-pend"><line x1="330" y1="128" x2="330" y2="232" stroke="url(#ss-brass)" stroke-width="2"/><circle cx="330" cy="238" r="9" fill="url(#ss-brass)"/><circle cx="327" cy="235" r="2.5" fill="#fff6cc" opacity=".8"/></g>'+
 '<rect x="317" y="134" width="26" height="118" rx="12" fill="#9fb6c9" opacity=".1"/><path d="M321 140 l6 -4 v100 l-6 4z" fill="#fff" opacity=".08"/>'+
 // ===== window (recessed) =====
 '<rect x="458" y="36" width="168" height="148" fill="#1a0d05"/>'+
 '<rect x="466" y="44" width="152" height="132" fill="url(#ss-sky)"/><g clip-path="url(#ss-win)"><circle cx="584" cy="80" r="42" fill="url(#ss-moon)"/><circle cx="584" cy="80" r="17" fill="url(#ss-moonface)"/><circle cx="579" cy="76" r="3.5" fill="#e3dcc0"/><circle cx="590" cy="86" r="2.2" fill="#e3dcc0"/>'+
 '<path d="M466 176 V146 h14 v-8 h6 v8 h18 l10 -12 l10 12 h12 v-20 h5 v20 h18 v-7 h24 v7 h10 l12 -10 l12 10 h6 V176z" fill="#070b14"/><path d="M466 176 V158 h40 v-6 h30 v6 h50 v-10 h32 V176z" fill="#0c1220"/>'+
 '<rect x="486" y="150" width="4" height="5" fill="#ffcf70" opacity=".85"/><rect x="540" y="158" width="4" height="5" fill="#ffcf70" opacity=".7"/><rect x="598" y="160" width="4" height="5" fill="#ffcf70" opacity=".8"/>'+
 '<g class="ss-snow">'+snow+'</g><circle cx="466" cy="44" r="22" fill="#fff" opacity=".16"/><circle cx="618" cy="176" r="24" fill="#fff" opacity=".16"/><circle cx="466" cy="176" r="18" fill="#fff" opacity=".12"/></g>'+
 P('458,36 466,44 466,176 458,184','#2e1a0c')+P('626,36 618,44 466,44 458,36','#24140a')+
 '<line x1="542" y1="44" x2="542" y2="176" stroke="#2e1a0c" stroke-width="5"/><line x1="466" y1="110" x2="618" y2="110" stroke="#2e1a0c" stroke-width="5"/>'+
 P('452,184 632,184 640,194 444,194','#6a4020')+'<rect x="444" y="194" width="196" height="6" fill="#3a2210"/>'+
 // curtains
 '<rect x="440" y="18" width="204" height="16" rx="3" fill="#5a1216"/><circle cx="440" cy="26" r="6" fill="url(#ss-brass)"/><circle cx="644" cy="26" r="6" fill="url(#ss-brass)"/>'+
 '<path d="M442 30 q8 70 -2 150 q2 24 10 40 q14 4 22 -6 q-16 -60 -8 -184z" fill="url(#ss-curt)"/><path d="M642 30 q-8 70 2 150 q-2 24 -10 40 q-14 4 -22 -6 q16 -60 8 -184z" fill="url(#ss-curt)"/>'+
 '<path d="M450 160 q12 6 22 0" stroke="#c9a24a" stroke-width="3" fill="none"/><path d="M612 160 q12 6 22 0" stroke="#c9a24a" stroke-width="3" fill="none"/>'+
 '<path d="M440 34 q34 20 68 0 q34 20 68 0 q34 20 68 0" fill="#7a1c20" stroke="#c9a24a" stroke-width="1.5"/>'+
 // moonbeam & dust
 P('470,196 620,196 724,420 400,420','url(#ss-beam)')+'<g class="ss-dust">'+dust+'</g>'+
 '<rect width="800" height="420" fill="url(#ss-fireglow)" id="ss-glow"/>'+
 '</g>'+
 // ===== ghost =====
 '<g id="ss-ghostwrap"><g id="ss-ghost"></g></g>'+
 // ===== mid: table, candle, ledger =====
 '<g id="ss-mid">'+
 '<ellipse cx="440" cy="404" rx="70" ry="9" fill="url(#ss-shadow)"/>'+
 '<path d="M432 376 q-4 18 -2 24 h20 q2 -6 -2 -24z" fill="#4a2810"/><path d="M412 402 q28 -8 56 0" stroke="#3a1e0c" stroke-width="6" fill="none" stroke-linecap="round"/>'+
 '<ellipse cx="440" cy="372" rx="64" ry="9" fill="#3a1e0c"/><rect x="376" y="364" width="128" height="8" fill="#4a2810"/><ellipse cx="440" cy="364" rx="64" ry="13" fill="url(#ss-tabletop)"/><ellipse cx="428" cy="360" rx="30" ry="5" fill="#fff" opacity=".07"/>'+
 // coins
 L([[396,362,5],[408,364,3],[418,360,4]].map(function(c){var s='';for(var k=0;k<c[2];k++)s+='<ellipse cx="'+c[0]+'" cy="'+(c[1]-k*2.2)+'" rx="6" ry="2.4" fill="url(#ss-brass)" stroke="#6a4c18" stroke-width=".5"/>';return s}))+
 // ledger in perspective
 P('458,362 482,354 506,358 484,368','#efe6d0','stroke="#a8956c" stroke-width=".8"')+'<line x1="482" y1="354" x2="484" y2="368" stroke="#a8956c"/>'+L([0,1,2].map(function(k){return '<line x1="'+(462+k*2)+'" y1="'+(361-k*1.6)+'" x2="'+(478+k*1.6)+'" y2="'+(357-k*1.2)+'" stroke="#b9a57a" stroke-width=".6"/>'}))+
 '<path d="M496 358 l10 -26" stroke="#ece4d2" stroke-width="1.5"/><path d="M506 332 q-3 9 -8 20" stroke="#fff" stroke-width="3" opacity=".75"/>'+
 '<g id="ss-candle"><circle cx="440" cy="300" r="90" fill="url(#ss-cglow)" id="ss-chalo"/><ellipse cx="440" cy="363" rx="16" ry="4" fill="url(#ss-brass)"/><path d="M428 362 q12 -9 24 0z" fill="url(#ss-brass)"/><path d="M450 356 q12 2 10 8" stroke="url(#ss-brass)" stroke-width="2.5" fill="none"/>'+
 '<rect id="ss-wax" x="433" y="312" width="14" height="50" rx="2" fill="#f3ead2"/><rect x="433" y="312" width="5" height="50" fill="#fff" opacity=".25"/><path d="M436 318 q-2 8 0 12" stroke="#ddd2b6" stroke-width="2" fill="none"/>'+
 '<g id="ss-cflame">'+flame(440,310,1.05,'','url(#ss-fo)')+flame(440,310,.55,'b','#fff3b8')+'<line x1="440" y1="311" x2="440" y2="306" stroke="#222" stroke-width="1"/></g></g>'+
 '</g>'+
 // ===== foreground: Scrooge and the safe =====
 '<g id="ss-fg">'+
 '<ellipse cx="118" cy="414" rx="104" ry="12" fill="url(#ss-shadow)"/>'+
 '<g id="ss-scrooge">'+
  // chair: back, wing, seat, arm, legs
  '<path d="M34 410 V286 q0 -64 52 -70 q44 -2 52 36 v34 h44 v124z" fill="url(#ss-velvet)" stroke="#07120f" stroke-width="2"/>'+
  L([[56,250],[82,240],[108,248],[56,280],[82,272],[108,280],[56,312],[82,306]].map(function(b){return '<circle cx="'+b[0]+'" cy="'+b[1]+'" r="2.2" fill="#0b1a16"/><circle cx="'+(b[0]-.6)+'" cy="'+(b[1]-.8)+'" r=".8" fill="#4a8a74"/>'}))+
  '<path d="M120 246 q24 -6 30 14 v40 q-20 -6 -30 0z" fill="url(#ss-velvetv)" stroke="#07120f" stroke-width="1.5"/>'+
  '<rect x="34" y="350" width="160" height="34" rx="12" fill="url(#ss-velvetv)"/><rect x="34" y="350" width="160" height="6" rx="3" fill="#4a8a74" opacity=".5"/>'+
  '<path d="M150 318 q36 -6 42 14 v40 h-42z" fill="url(#ss-velvet)"/><ellipse cx="174" cy="320" rx="22" ry="10" fill="url(#ss-velvetv)"/><ellipse cx="170" cy="317" rx="12" ry="4" fill="#4a8a74" opacity=".55"/>'+
  '<path d="M44 384 l-4 28 h10 l2 -28z M180 384 l4 28 h-10 l-2 -28z" fill="#2a170c"/>'+
  // Scrooge body
  '<path d="M88 352 q-8 -68 30 -84 q34 -6 44 30 q6 30 2 56z" fill="url(#ss-gown)"/><path d="M112 300 q4 26 -2 50 M132 292 q8 28 4 60" stroke="#9a917c" stroke-width="2" fill="none" opacity=".7"/>'+
  // blanket over knees
  '<path d="M96 344 q60 -14 120 2 q10 20 4 44 q-60 10 -124 0 q-6 -24 0 -46z" fill="url(#ss-tartan)"/><path d="M96 344 q60 -14 120 2 q10 20 4 44 q-60 10 -124 0 q-6 -24 0 -46z" fill="url(#ss-velvet)" opacity=".18"/><path d="M98 388 q60 10 122 0" stroke="#2a0a0b" stroke-width="2" fill="none"/>'+
  // slippers on footstool
  '<rect x="210" y="388" width="44" height="18" rx="6" fill="#5a1a1a"/><rect x="210" y="388" width="44" height="5" rx="2" fill="#8a2a2a"/><path d="M214 406 v8 M250 406 v8" stroke="#2a170c" stroke-width="4"/><ellipse cx="236" cy="384" rx="14" ry="6" fill="#4a1414"/>'+
  // arms and bowl
  '<path d="M150 300 q14 22 36 26" stroke="url(#ss-gown)" stroke-width="14" stroke-linecap="round" fill="none"/><circle cx="188" cy="326" r="6" fill="url(#ss-skin)"/>'+
  '<path d="M174 326 q16 16 32 0z" fill="#d9d0bd"/><ellipse cx="190" cy="326" rx="16" ry="5" fill="#ece6d6"/><ellipse cx="190" cy="326" rx="12" ry="3.4" fill="#c9bc98"/><line x1="194" y1="324" x2="206" y2="306" stroke="#a6a6a6" stroke-width="2"/>'+
  '<g class="ss-steam">'+steam.replace(/M176 300/g,'M184 320').replace(/M183 300/g,'M190 320').replace(/M190 300/g,'M196 320')+'</g>'+
  // head
  '<circle cx="150" cy="262" r="20" fill="url(#ss-skin)"/><path d="M168 260 l15 7 l-15 4z" fill="#d8a982"/><path d="M168 260 l15 7" stroke="#b98b66" stroke-width="1"/>'+
  '<circle cx="158" cy="256" r="2.2" fill="#2b1a0e"/><path d="M154 251 q5 -3 9 0" stroke="#f0ebe2" stroke-width="2" fill="none"/><path d="M152 274 q8 4 14 -1" stroke="#9a6648" stroke-width="1.6" fill="none"/>'+
  '<path d="M134 262 q-6 14 4 22 q4 -8 2 -18" fill="#eeeae2"/><path d="M146 280 q8 6 16 2" stroke="#e8e2d8" stroke-width="3" fill="none"/>'+
  // nightcap
  '<path d="M130 258 q6 -30 34 -20 q6 2 8 10 q-20 -8 -42 10z" fill="url(#ss-cap)"/><path d="M134 246 q-24 4 -30 36" stroke="url(#ss-cap)" stroke-width="10" stroke-linecap="round" fill="none"/><circle cx="104" cy="286" r="6" fill="#f3e9cf"/><path d="M130 256 q20 -12 42 -6" stroke="#f3e9cf" stroke-width="4" fill="none" stroke-linecap="round"/>'+
 '</g>'+
 // safe as a 3D box (front 600-720 x 290-398; left side visible)
 '<ellipse cx="672" cy="404" rx="94" ry="11" fill="url(#ss-shadow)"/>'+
 '<g id="ss-safeimg">'+
  P('600,290 576,276 576,371 600,398','url(#ss-steelside)','stroke="#14181b" stroke-width="2"')+
  P('600,290 720,290 682,276 576,276','url(#ss-steeltop)','stroke="#14181b" stroke-width="2"')+
  '<rect x="600" y="290" width="120" height="108" rx="4" fill="url(#ss-steel)" stroke="#14181b" stroke-width="2.5"/>'+
  '<rect x="608" y="298" width="104" height="92" rx="3" fill="none" stroke="#c9a24a" stroke-width="1.4" opacity=".85"/><rect x="612" y="302" width="96" height="84" rx="2" fill="none" stroke="#000" stroke-width="1" opacity=".35"/>'+
  L([[604,294],[716,294],[604,394],[716,394]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="2" fill="#a9b2ba"/>'}))+
  '<rect x="603" y="310" width="5" height="16" rx="2" fill="#2a2f34"/><rect x="603" y="362" width="5" height="16" rx="2" fill="#2a2f34"/>'+
  '<rect x="630" y="303" width="60" height="12" rx="2" fill="url(#ss-brass)"/><text x="660" y="312.5" font-size="7.6" text-anchor="middle" fill="#3a2a0a" font-family="Georgia,serif" font-weight="700">E. SCROOGE</text>'+
  '<circle cx="654" cy="350" r="24" fill="#14181b"/><circle cx="654" cy="350" r="21" fill="#3a3f44"/><circle cx="654" cy="350" r="18" fill="url(#ss-dial)"/>'+
  L([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19].map(function(k){var a=k*Math.PI/10;return '<line x1="'+(654+13*Math.sin(a)).toFixed(1)+'" y1="'+(350-13*Math.cos(a)).toFixed(1)+'" x2="'+(654+(k%5?16:17.5)*Math.sin(a)).toFixed(1)+'" y2="'+(350-(k%5?16:17.5)*Math.cos(a)).toFixed(1)+'" stroke="#4a3410" stroke-width="'+(k%5?.7:1.4)+'"/>'}))+
  '<circle cx="654" cy="350" r="7" fill="#7d5f22"/><circle cx="652" cy="348" r="2.4" fill="#fff6cc" opacity=".8"/><path d="M654 325 l-3 -5 h6z" fill="#e8e2d0"/>'+
  '<rect x="694" y="332" width="9" height="36" rx="4" fill="url(#ss-brass)"/><circle cx="698" cy="350" r="7" fill="url(#ss-brass)"/><rect x="696" y="334" width="2.5" height="32" rx="1" fill="#fff" opacity=".35"/>'+
  P('606,398 618,398 618,406 606,406','#14181b')+P('702,398 714,398 714,406 702,406','#14181b')+
 '</g>'+
 '</g>'+
 // fog + vignette
 '<g class="ss-fog"><ellipse cx="300" cy="380" rx="220" ry="30" fill="url(#ss-fog)"/><ellipse cx="560" cy="396" rx="250" ry="26" fill="url(#ss-fog)"/></g>'+
 '<rect width="800" height="420" fill="url(#ss-vig)" pointer-events="none"/>'+
 '</svg>'}
var GHOST_SVG={
 marley:'<g class="float"><ellipse cx="400" cy="200" rx="150" ry="170" fill="url(#ss-gh)" opacity=".55"/>'+
  '<path d="M354 150 q46 -30 92 0 q22 80 18 186 q-14 -12 -24 4 q-12 -16 -22 0 q-12 -16 -22 0 q-12 -16 -22 0 q-10 -16 -24 -4 q-14 -96 4 -186z" fill="url(#ss-mbody)"/><path d="M354 150 q46 -30 92 0 q22 80 18 186 q-14 -12 -24 4 q-12 -16 -22 0 q-12 -16 -22 0 q-12 -16 -22 0 q-10 -16 -24 -4 q-14 -96 4 -186z" fill="url(#ss-mshade)"/>'+
  '<path d="M356 170 q-34 36 -30 92" stroke="#c8e0ee" stroke-width="16" stroke-linecap="round" fill="none" opacity=".75"/><path d="M444 170 q34 36 30 92" stroke="#c8e0ee" stroke-width="16" stroke-linecap="round" fill="none" opacity=".75"/>'+
  '<ellipse cx="400" cy="126" rx="30" ry="34" fill="#dcedf6"/><path d="M372 122 q-6 30 28 42 q34 -12 28 -42" fill="none" stroke="#f4fbff" stroke-width="7"/><path d="M386 92 q14 -8 28 0" stroke="#f4fbff" stroke-width="6" fill="none"/><path d="M398 84 l-6 -10 M402 84 l6 -10" stroke="#f4fbff" stroke-width="4"/>'+
  '<ellipse cx="388" cy="124" rx="6" ry="7" fill="#29404f"/><ellipse cx="412" cy="124" rx="6" ry="7" fill="#29404f"/><circle cx="389" cy="123" r="1.6" fill="#cfe6ff"/><circle cx="413" cy="123" r="1.6" fill="#cfe6ff"/><ellipse cx="400" cy="146" rx="7" ry="9" fill="#29404f"/>'+
  '<path d="M332 196 Q400 250 470 214" fill="none" stroke="#3d4650" stroke-width="7" stroke-dasharray="9 5" stroke-linecap="round"/><path d="M332 196 Q400 250 470 214" fill="none" stroke="#a9b3bc" stroke-width="3" stroke-dasharray="9 5"/>'+
  '<path d="M340 250 Q410 300 466 262" fill="none" stroke="#3d4650" stroke-width="7" stroke-dasharray="9 5" stroke-linecap="round"/><path d="M340 250 Q410 300 466 262" fill="none" stroke="#a9b3bc" stroke-width="3" stroke-dasharray="9 5"/>'+
  '<rect x="456" y="262" width="34" height="24" rx="3" fill="url(#ss-steel)" stroke="#22272c"/><rect x="468" y="270" width="10" height="7" fill="url(#ss-brass)"/><path d="M330 206 h-18 v20 h18z" fill="url(#ss-brass)"/><path d="M314 206 a7 7 0 0 1 14 0" fill="none" stroke="#c9a24a" stroke-width="3"/><path d="M372 286 l-8 22 m4 -8 h-6 m4 -6 h-6" stroke="#c9a24a" stroke-width="3" fill="none"/></g>',
 past:'<g class="float"><g class="ss-rays" opacity=".32">'+L([0,1,2,3,4,5,6,7,8,9,10,11].map(function(k){return '<path d="M400 170 L'+(400+190*Math.cos(k*Math.PI/6)).toFixed(0)+' '+(170+190*Math.sin(k*Math.PI/6)).toFixed(0)+' L'+(400+190*Math.cos(k*Math.PI/6+.12)).toFixed(0)+' '+(170+190*Math.sin(k*Math.PI/6+.12)).toFixed(0)+'z" fill="#fff6cf" opacity=".22"/>'}))+'</g>'+
  '<circle cx="400" cy="180" r="150" fill="url(#ss-pglow)"/>'+
  '<path d="M368 330 q-10 -110 10 -150 q22 -22 44 0 q20 40 10 150 q-8 -8 -16 0 q-8 -8 -16 0 q-8 -8 -16 0 q-8 -8 -16 0z" fill="url(#ss-pbody)"/><path d="M376 196 h48" stroke="#c9a24a" stroke-width="4"/>'+
  '<circle cx="400" cy="150" r="24" fill="#fffaf0"/><path d="M378 146 q-2 -26 22 -28 q24 2 22 28 q-4 -14 -22 -16 q-18 2 -22 16z" fill="#fff" opacity=".95"/><circle cx="392" cy="152" r="2.6" fill="#6f6247"/><circle cx="408" cy="152" r="2.6" fill="#6f6247"/><path d="M394 162 q6 4 12 0" stroke="#c99a7a" stroke-width="1.6" fill="none"/>'+
  '<path d="M400 120 c-12 -10 -12 -26 0 -42 c12 16 12 32 0 42z" fill="#ffe27a"/><path d="M400 116 c-6 -6 -6 -16 0 -26 c6 10 6 20 0 26z" fill="#fffbe6"/>'+
  '<path d="M378 200 q-30 20 -44 44" stroke="#fffdf2" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M422 200 q30 20 44 44" stroke="#fffdf2" stroke-width="10" stroke-linecap="round" fill="none"/>'+
  '<path d="M334 244 l-10 -12 l14 2z M334 244 l-2 -16 l10 10z" fill="#2f7d3a"/><circle cx="334" cy="246" r="4" fill="#d6283a"/><circle cx="340" cy="250" r="3.5" fill="#d6283a"/></g>',
 present:'<g class="float"><circle cx="400" cy="190" r="175" fill="url(#ss-warm)"/>'+
  '<path d="M316 338 q-6 -120 44 -176 h80 q50 56 44 176z" fill="url(#ss-robe)"/><path d="M360 162 q40 30 80 0" fill="none" stroke="#f6f1e4" stroke-width="12"/><path d="M400 172 v166" stroke="#f6f1e4" stroke-width="12"/><path d="M314 334 h172" stroke="#f6f1e4" stroke-width="12" stroke-linecap="round"/>'+
  '<circle cx="400" cy="122" r="34" fill="#f0c49a"/><path d="M366 120 q-8 52 34 66 q42 -14 34 -66 q-8 18 -34 20 q-26 -2 -34 -20z" fill="#8a4b22"/><path d="M384 140 q16 8 32 0" stroke="#5a2e12" stroke-width="3" fill="none"/><path d="M388 150 q12 6 24 0" stroke="#c0392b" stroke-width="3" fill="none"/>'+
  '<circle cx="388" cy="118" r="3.6" fill="#2b1a0e"/><circle cx="412" cy="118" r="3.6" fill="#2b1a0e"/><circle cx="380" cy="128" r="5" fill="#e79a7a" opacity=".6"/><circle cx="420" cy="128" r="5" fill="#e79a7a" opacity=".6"/>'+
  '<path d="M362 98 q38 -30 76 0" fill="none" stroke="#2f7d3a" stroke-width="12" stroke-linecap="round"/>'+L([[368,94],[384,84],[400,80],[416,84],[432,94]].map(function(p){return '<path d="M'+p[0]+' '+p[1]+' l-7 -8 l8 2z M'+p[0]+' '+p[1]+' l7 -8 l-8 2z" fill="#3a9a4a"/><circle cx="'+p[0]+'" cy="'+(p[1]+1)+'" r="3.6" fill="#d6283a"/>'}))+
  '<path d="M462 214 l40 -56" stroke="url(#ss-brass)" stroke-width="9" stroke-linecap="round"/><circle cx="508" cy="146" r="34" fill="url(#ss-cglow)"/>'+flame(508,158,1.9,'','url(#ss-fo)')+flame(508,158,1,'b','#fff3b8')+
  '<g><ellipse cx="334" cy="330" rx="22" ry="12" fill="#a0522d"/><path d="M318 324 q16 -18 32 0" fill="#c06a3a"/><path d="M348 320 l10 -8" stroke="#f3e9d6" stroke-width="4"/><path d="M466 336 q0 -26 20 -26 q20 0 20 26z" fill="#4a2410"/><path d="M466 318 q20 -10 40 0 q-4 8 -20 8 q-16 0 -20 -8z" fill="#f6f1e4"/><circle cx="486" cy="306" r="3" fill="#d6283a"/><path d="M480 306 l-6 -4 M492 306 l6 -4" stroke="#2f7d3a" stroke-width="3"/></g></g>',
 future:'<g class="float"><ellipse cx="400" cy="230" rx="170" ry="170" fill="url(#ss-smoke)"/>'+
  '<path d="M334 344 q-6 -160 40 -230 q26 -30 52 0 q46 70 40 230 q-14 -12 -28 0 q-14 -14 -28 0 q-14 -14 -28 0 q-14 -14 -28 0 q-10 -12 -20 0z" fill="url(#ss-black)"/>'+
  '<path d="M368 150 q32 -60 64 0 q4 28 -6 44 q-26 10 -52 0 q-10 -16 -6 -44z" fill="#050507"/><path d="M372 150 q28 -46 56 0" fill="none" stroke="#2a2a33" stroke-width="3"/>'+
  '<ellipse cx="389" cy="168" rx="3" ry="2" fill="#7a1010" opacity=".8"/><ellipse cx="411" cy="168" rx="3" ry="2" fill="#7a1010" opacity=".8"/>'+
  '<path d="M440 206 q60 -2 96 -44" stroke="#0b0b0f" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M532 168 l26 -24 M538 172 l10 -4 M536 166 l8 -10" stroke="#ddd6c6" stroke-width="3.4" stroke-linecap="round"/>'+
  '<path d="M556 146 l8 -8" stroke="#ddd6c6" stroke-width="2.6" stroke-linecap="round"/></g>'
};
$('ss-scene').innerHTML=scene();
(function(){var sc=$('ss-scene');if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 var set=function(dx,dy){var t=function(id,k,ky){var e=$(id);if(e)e.style.transform='translate('+(dx*k).toFixed(1)+'px,'+(dy*ky).toFixed(1)+'px)'};t('ss-bg',-3,-1.5);t('ss-ghostwrap',4,2);t('ss-mid',7,3);t('ss-fg',14,5)};
 sc.addEventListener('pointermove',function(e){var r=sc.getBoundingClientRect();var dx=Math.max(-1,Math.min(1,(e.clientX-r.left)/r.width*2-1)),dy=Math.max(-1,Math.min(1,(e.clientY-r.top)/r.height*2-1));set(dx,dy)});
 sc.addEventListener('pointerleave',function(){set(0,0)});
 window.addEventListener('deviceorientation',function(e){if(e.gamma==null)return;set(Math.max(-1,Math.min(1,e.gamma/25)),Math.max(-1,Math.min(1,((e.beta||45)-45)/25)))});
})();
function setHour(h,m){$('ss-hh').style.transform='rotate('+((h%12)*30+(m||0)/2)+'deg)';$('ss-mh').style.transform='rotate('+((m||0)*6)+'deg)'}
var SAFE0=null;function resetSafe(){var g=$('ss-safeimg');if(SAFE0===null)SAFE0=g.innerHTML;g.innerHTML=SAFE0}
function showGhost(id){var sc=$('ss-scrooge');if(sc)sc.classList.toggle('scared',!!id);var g=$('ss-ghost');g.classList.remove('in');g.innerHTML=id?GHOST_SVG[id]:'';if(id){void g.getBoundingClientRect();setTimeout(function(){g.classList.add('in')},60)}}
function hideGhost(){$('ss-ghost').classList.remove('in');var sc=$('ss-scrooge');if(sc)sc.classList.remove('scared')}
// ---------- pigpen ----------
function pigSVG(L,sz){sz=sz||44;var i=L.charCodeAt(0)-65,lines='',dot=false,s=sz,p=6,q=s-6,m=s/2;
 if(i<18){var dIdx=i>=9;dot=dIdx;var k=i%9,r=Math.floor(k/3),c=k%3;
  if(c>0)lines+='M'+p+' '+p+' V'+q+' ';if(c<2)lines+='M'+q+' '+p+' V'+q+' ';if(r>0)lines+='M'+p+' '+p+' H'+q+' ';if(r<2)lines+='M'+p+' '+q+' H'+q+' '}
 else{var j=i-18;dot=j>=4;j=j%4;lines=['M'+p+' '+p+' L'+m+' '+(q-4)+' L'+q+' '+p,'M'+p+' '+p+' L'+(q-4)+' '+m+' L'+p+' '+q,'M'+q+' '+p+' L'+(p+4)+' '+m+' L'+q+' '+q,'M'+p+' '+q+' L'+m+' '+(p+4)+' L'+q+' '+q][j]}
 return '<svg viewBox="0 0 '+s+' '+s+'" aria-hidden="true"><path d="'+lines+'" fill="none" stroke="#1d1a16" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'+(dot?'<circle cx="'+m+'" cy="'+m+'" r="3.5" fill="#1d1a16"/>':'')+'</svg>'}
// ---------- game ----------
var DIFF={easy:{name:'Apprentice',sub:'Ages 9+ · gentle',target:6},normal:{name:'Clerk',sub:'Ages 12+ · the classic',target:10},hard:{name:'Scrooge',sub:'Teens & adults · candle burns out in 20 minutes',target:15}};
var G=null,tick=null;
function gen(seed,diff){var r=rng(seed),g={diff:diff,hints:0,wrong:0,simonMiss:0,ch:0,got:[]};
 g.caesar={word:pick(r,['HUMBUG','GRUEL','LEDGER','CHAINS','SHILLING','KNOCKER','MISER','COUNTING','NIGHTCAP','CASHBOX']),shift:diff==='easy'?ri(r,1,2):diff==='normal'?ri(r,2,4):ri(r,4,8)};
 g.caesar.enc=g.caesar.word.split('').map(function(c){return String.fromCharCode((c.charCodeAt(0)-65+g.caesar.shift)%26+65)}).join('');
 g.pig={word:pick(r,diff==='hard'?['FEZZIWIG','BOARDING','LANTERNS','SCHOOLBOY','WAREHOUSE']:diff==='easy'?['BELLE','DANCE','FIDDLE','SLEIGH']:['SCHOOL','FIDDLE','MEMORY','SLEIGH','FEZZIWIG'])};
 var f={goose:ri(r,1,3),pudding:ri(r,2,4),candle:ri(r,2,5),orange:ri(r,2,6)};g.feast=f;
 var Q=diff==='easy'?[['How many puddings and oranges are on the table altogether?',f.pudding+f.orange],['How many candles and geese are there altogether?',f.candle+f.goose]]
  :diff==='normal'?[['Multiply the candles by the puddings, then add the geese.',f.candle*f.pudding+f.goose],['Multiply the oranges by the geese, then add the candles.',f.orange*f.goose+f.candle]]
  :[['Add the oranges and candles, multiply by the puddings, then take away the geese.',(f.orange+f.candle)*f.pudding-f.goose],['Multiply the geese by the puddings by the candles, then add the oranges.',f.goose*f.pudding*f.candle+f.orange]];
 g.q=pick(r,Q);
 var n=diff==='easy'?4:diff==='normal'?5:7;g.seq=[];for(var i=0;i<n;i++)g.seq.push(ri(r,0,3));
 var ds=[1,2,3,4,5,6,7,8,9];g.d=[];while(g.d.length<4){var k=ri(r,0,ds.length-1);g.d.push(ds.splice(k,1)[0])}
 g.code=g.d.join('');return g}
var CH=[
 {id:'marley',who:'Jacob Marley',hour:12,say:function(){return 'Ebenezer! I wear the chain I forged in life. Every letter on it has slipped '+G.caesar.shift+' place'+(G.caesar.shift>1?'s':'')+' along the alphabet. Undo my chain and I will give you the first number.'}},
 {id:'past',who:'The Ghost of Christmas Past',hour:1,say:function(){return 'Remember your old school desk, Ebenezer? You scratched secret marks into it as a lonely boy. Read them again.'}},
 {id:'present',who:'The Ghost of Christmas Present',hour:2,say:function(){return 'Come in and know me better, man! Look at the Cratchits’ little feast. Count it well: they have so little.'}},
 {id:'future',who:'The Ghost of Christmas Yet to Come',hour:3,say:function(){return '…The silent spirit says nothing. It raises one bony finger towards the church bells and rings them in turn. Remember the order.'}}];
var HINTS={
 marley:function(){var c=G.caesar;return ['Press “Slide ▶” until it says “Moved '+c.shift+' place(s) right”. Then the strip shows you what the chain really says.','The first letter, '+c.enc[0]+', is really '+c.word[0]+'.','The word is '+c.word+'.']},
 past:function(){return ['Find each shape in the key. A dot means the letter comes from the second grid or the second X.','The first letter is '+G.pig.word[0]+'.','The word is '+G.pig.word+'.']},
 present:function(){var f=G.feast;return ['Count each kind of food carefully, using the key under the table.','There are '+f.goose+' geese, '+f.pudding+' puddings, '+f.candle+' candles and '+f.orange+' oranges.','The answer is '+G.q[1]+'.']},
 future:function(){var c=['red','green','blue','gold'];return ['Press “Ring them again” to watch the bells once more.','The first bell is the '+c[G.seq[0]]+' one.','The order is: '+G.seq.map(function(i){return c[i]}).join(', ')+'.']},
 safe:function(){return ['The ghosts came in this order: Jacob Marley, then Christmas Past, then Christmas Present, then Christmas Yet to Come.','The code starts with '+G.d[0]+'.','The code is '+G.code+'.']}};
var hintStep={};
function elapsed(){return G?(G.end||Date.now())-G.t0+G.pen*60000:0}
function fmt(ms){ms=Math.max(0,ms);var s=Math.floor(ms/1000);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}
var LIMIT=20*60000;
function clock(){if(!G)return;var e=elapsed();
 if(G.diff==='hard'){var left=LIMIT-e;$('ss-clock').textContent=fmt(left)+' of candle';var fr=Math.max(0,left/LIMIT);var h=8+42*fr;$('ss-wax').setAttribute('y',362-h);$('ss-wax').setAttribute('height',h);$('ss-cflame').setAttribute('transform','translate(0,'+(50-h)+')');
   if(left<=0&&!G.out){G.out=1;$('ss-cflame').style.display='none';$('ss-chalo').style.display='none';say('','The candle gutters out. In Scrooge mode that means the spirits have won… but you may keep going to finish the story.')}}
 else $('ss-clock').textContent=fmt(e)}
var typer=null;
function say(who,txt,cb){$('ss-who').textContent=who;var el=$('ss-txt');clearInterval(typer);var i=0;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){el.textContent=txt;cb&&cb();return}
 el.textContent='';typer=setInterval(function(){i+=2;el.textContent=txt.slice(0,i);if(i>=txt.length){clearInterval(typer);cb&&cb()}},28);
 el.parentNode.onclick=function(){if(i<txt.length){i=txt.length;el.textContent=txt;clearInterval(typer);cb&&cb()}}}
function ledger(){var names=[['Christmas Past',1],['Christmas Present',2],['Christmas Yet to Come',3],['Jacob Marley',0]];
 $('ss-ledger').innerHTML=names.map(function(n){var got=G.got.indexOf(n[1])>-1;return '<div class="slot'+(got?' got':'')+'">'+n[0]+(G.diff!=='hard'?' <span style="opacity:.6">('+[12,1,2,3][n[1]]+' o’clock)</span>':'')+'<b>'+(got?G.d[n[1]]:'?')+'</b></div>'}).join('')}
function puz(h){$('ss-puz').innerHTML='<div class="ss-puz">'+h+'<p class="msg" id="ss-msg"></p></div>'}
function msg(t,ok){var m=$('ss-msg');if(m){m.textContent=t;m.className='msg '+(ok?'good':'bad')}}
function wrong(){G.wrong++;nope();var p=document.querySelector('.ss-puz');if(p){p.classList.remove('ss-shake');void p.offsetWidth;p.classList.add('ss-shake')}msg(pick(Math.random,['Bah! Humbug! Not quite.','The spirit shakes its head.','Not that, Ebenezer. Try again.','A cold wind blows. Try again.']))}
function answerBox(id,ph,num,check){return '<div class="ss-row"><input class="ss-in" id="'+id+'" placeholder="'+ph+'" autocomplete="off" '+(num?'inputmode="numeric"':'autocapitalize="characters" spellcheck="false"')+' aria-label="Your answer"><button class="ss-btn" id="'+id+'-go">Answer</button></div>'}
function wireAnswer(id,fn){var b=$(id+'-go'),i=$(id);var go=function(){var v=i.value.trim().toUpperCase().replace(/\s+/g,'');if(!v)return;if(fn(v))solved();else wrong()};b.onclick=go;i.onkeydown=function(e){if(e.key==='Enter')go()};setTimeout(function(){try{i.focus({preventScroll:true})}catch(e){}},50)}
function chapter(n){G.ch=n;hintStep={};$('ss-puz').innerHTML='';var c=CH[n];setHour(c.hour,0);bong(Math.min(3,c.hour===12?3:c.hour));showGhost(c.id);
 setTimeout(function(){say(c.who,c.say(),function(){setTimeout(function(){PUZ[c.id]()},250)})},900)}
var off=0;
var PUZ={
 marley:function(){var c=G.caesar;off=0;
  var A='ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  puz('<h3>⛓️ Marley’s chain</h3><div class="ss-links">'+c.enc.split('').map(function(l){return '<div class="ss-link">'+l+'</div>'}).join('')+'</div>'+
   '<p style="margin:6px 0 0"><strong>Letter strip:</strong> the two rows start the same. Slide the bottom row <strong>'+c.shift+' place'+(c.shift>1?'s':'')+' to the right</strong> to undo the chain.</p><div class="ss-row" style="margin-top:6px"><button class="ss-btn small" id="ss-l" aria-label="Slide bottom row left">◀ Slide</button><button class="ss-btn small" id="ss-r" aria-label="Slide bottom row right">Slide ▶</button><span>Moved <strong id="ss-off">0</strong> place(s) right</span></div>'+
   '<div class="ss-wheel"><div class="ss-strip top"><span class="lab">Chain</span>'+A.split('').map(function(l){return '<span>'+l+'</span>'}).join('')+'</div><div class="ss-strip bot" id="ss-bot"><span class="lab">Real</span>'+A.split('').map(function(l){return '<span>'+l+'</span>'}).join('')+'</div></div>'+
   '<p style="margin:6px 0 0;font-size:.9rem">Find each chain letter in the top row and read the real letter underneath it.</p><p style="margin:4px 0 0" id="ss-prev"></p>'+answerBox('ss-a','THE WORD'));
  var draw=function(){$('ss-off').textContent=off;var sp=$('ss-bot').children;for(var i=0;i<26;i++){sp[i+1].textContent=A[(i-off+26)%26]}
   var top=$('ss-bot').previousElementSibling.children;for(var j=0;j<26;j++){var on=c.enc.indexOf(A[j])>-1;top[j+1].style.background=on?'#ffe27a':'';sp[j+1].style.background=on?'#ffe9b3':''}
   $('ss-prev').innerHTML=off&&G.diff==='easy'?'With this setting the chain reads: <strong style="letter-spacing:.2em">'+c.enc.split('').map(function(l){return A[(l.charCodeAt(0)-65-off+26)%26]}).join('')+'</strong>':''};
  $('ss-r').onclick=function(){off=(off+1)%26;draw();tone(660,.05,'square',.03)};$('ss-l').onclick=function(){off=(off+25)%26;draw();tone(560,.05,'square',.03)};draw();
  wireAnswer('ss-a',function(v){return v===c.word})},
 past:function(){var w=G.pig.word,hard=G.diff==='hard';
  puz('<h3>🪑 The school desk</h3><p style="margin:0">Marks scratched into young Ebenezer’s desk:</p><div class="ss-glyphs">'+w.split('').map(function(l){return pigSVG(l)}).join('')+'</div>'+
   (hard?'<p><button class="ss-btn small" id="ss-keyb">Reveal the key (counts as a hint)</button></p><div id="ss-key" hidden>':'<div id="ss-key">')+
   '<p style="margin:6px 0 0;font-weight:700">The key</p><div class="ss-key">'+'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map(function(l){return '<div>'+pigSVG(l,30)+l+'</div>'}).join('')+'</div></div>'+answerBox('ss-a','THE WORD'));
  if(hard)$('ss-keyb').onclick=function(){G.hints++;G.pen++;$('ss-key').hidden=false;this.remove();$('ss-hint').textContent='💡 Hint ('+G.hints+')';clock()};
  wireAnswer('ss-a',function(v){return v===w})},
 present:function(){var f=G.feast,items=[];
  var add=function(e,n,l){for(var i=0;i<n;i++)items.push('<span title="'+l+'" style="animation-delay:-'+(Math.random()*2.6).toFixed(2)+'s">'+e+'</span>')};
  add('🍗',f.goose,'goose');add('🍮',f.pudding,'pudding');add('🕯️',f.candle,'candle');add('🍊',f.orange,'orange');
  var r=rng(hs(G.code+'x'));for(var i=items.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=items[i];items[i]=items[j];items[j]=t}
  puz('<h3>🍽️ The Cratchits’ table</h3><div class="ss-feast" aria-label="The Cratchits’ Christmas table">'+items.join('')+'</div><p style="margin:10px 0 0;font-size:.9rem">🍗 goose · 🍮 pudding · 🕯️ candle · 🍊 orange</p><p style="font-weight:700;margin:8px 0 0">'+G.q[0]+'</p>'+answerBox('ss-a','?',true));
  wireAnswer('ss-a',function(v){return +v===G.q[1]})},
 future:function(){var cols=[['#d63b3b','🔔'],['#3fae5a','🔔'],['#3a7bd5','🔔'],['#e0b23c','🔔']],pos=0,busy=true;
  puz('<h3>🔔 The church bells</h3><p style="margin:0">Watch the bells, then ring them in the same order ('+G.seq.length+' rings).</p><div class="ss-bells">'+cols.map(function(c,i){return '<button class="ss-bell" data-b="'+i+'" style="background:'+c[0]+';color:'+c[0]+'" aria-label="'+['Red','Green','Blue','Gold'][i]+' bell" disabled>'+c[1]+'</button>'}).join('')+'</div><div class="ss-row"><button class="ss-btn ghost small" id="ss-again" style="color:#1d1a16;border-color:#c9b48a">Ring them again</button><span id="ss-prog" style="font-weight:700"></span></div>');
  var bells=[].slice.call(document.querySelectorAll('.ss-bell'));
  var light=function(i,d){bells[i].classList.add('lit');tone(NOTES[i],.5,'triangle',.25);setTimeout(function(){bells[i].classList.remove('lit')},d||380)};
  var play=function(){busy=true;pos=0;$('ss-prog').textContent='Watch…';bells.forEach(function(b){b.disabled=true});G.seq.forEach(function(b,k){setTimeout(function(){light(b)},600+k*620)});
   setTimeout(function(){busy=false;bells.forEach(function(b){b.disabled=false});$('ss-prog').textContent='Your turn: 0 / '+G.seq.length},600+G.seq.length*620)};
  bells.forEach(function(b){b.onclick=function(){if(busy)return;var i=+b.getAttribute('data-b');light(i,220);
   if(i===G.seq[pos]){pos++;$('ss-prog').textContent='Your turn: '+pos+' / '+G.seq.length;if(pos===G.seq.length){busy=true;setTimeout(solved,400)}}
   else{G.simonMiss++;wrong();setTimeout(play,900)}}});
  $('ss-again').onclick=function(){if(!busy)play()};setTimeout(play,300)}};
function solved(){var n=G.ch;G.got.push(n);yay();msg('✨ The spirit is satisfied.',true);
 var c=CH[n];say(c.who,(n===3?'The spirit points at a gravestone. Chalked on it: ':'“Remember this number, Ebenezer: ')+G.d[n]+(n===3?'.':'.”'));ledger();
 setTimeout(function(){hideGhost();if(n<3)setTimeout(function(){chapter(n+1)},1300);else setTimeout(safe,1300)},2300)}
var dig=[0,0,0,0];
function safe(){G.ch=4;hintStep={};setHour(3,30);showGhost(null);
 say('Ebenezer Scrooge','My safe! Four numbers, in the order the spirits came to me… Then I shall give it all to the Cratchits!');
 dig=[0,0,0,0];
 puz('<h3>🔐 Scrooge’s safe</h3><p style="margin:0">Use the ghosts’ numbers'+(G.diff==='easy'?' in the order they visited: Marley first, then Past, Present and Yet to Come.':' in the order they visited.')+'</p><div class="ss-safe" id="ss-dials">'+[0,1,2,3].map(function(i){return '<div class="ss-tum"><button data-u="'+i+'" aria-label="Wheel '+(i+1)+' up">▲</button><div class="win"><div class="roll" id="ss-roll'+i+'">'+[0,1,2,3,4,5,6,7,8,9].map(function(d){return '<div>'+d+'</div>'}).join('')+'</div></div><button data-d="'+i+'" aria-label="Wheel '+(i+1)+' down">▼</button></div>'}).join('')+'</div><div class="ss-row" style="justify-content:center"><button class="ss-btn" id="ss-turn">Turn the handle</button></div>');
 var upd=function(i){$('ss-roll'+i).style.transform='translateY('+(-56*dig[i])+'px)';tone(900,.04,'square',.03)};
 document.querySelectorAll('[data-u]').forEach(function(b){b.onclick=function(){var i=+b.getAttribute('data-u');dig[i]=(dig[i]+1)%10;upd(i)}});
 document.querySelectorAll('[data-d]').forEach(function(b){b.onclick=function(){var i=+b.getAttribute('data-d');dig[i]=(dig[i]+9)%10;upd(i)}});
 $('ss-turn').onclick=function(){if(dig.join('')===G.code)win();else{wrong();var d=$('ss-dials');d.classList.remove('ss-shake');void d.offsetWidth;d.classList.add('ss-shake')}}}
function hint(){if(!G||G.end||!$('ss-msg'))return;var key=G.ch===4?'safe':CH[G.ch].id,L=HINTS[key](),n=hintStep[key]||0;if(n>=L.length)n=L.length-1;hintStep[key]=n+1;G.hints++;if(G.diff==='hard')G.pen++;
 $('ss-hint').textContent='💡 Hint ('+G.hints+')';clock();var m=$('ss-msg');if(m){m.className='msg';m.style.color='#5a1f12';m.textContent='💡 '+L[n]+(G.diff==='hard'?' (the candle burns a minute faster)':'')}}
$('ss-hint').onclick=hint;
var BADGES=[['first','🗝️','Bah, Humbug!','Open your first safe'],['nohint','👻','No Ghostly Help','Escape without a hint'],['fast','⚡','Quick as Fezziwig','Open a safe in under 5 minutes'],['memory','🔔','Perfect Memory','Ring the bells with no mistakes'],['hard','🕯️','Iron Nerve','Beat Scrooge difficulty before the candle dies'],['all3','🎩','God Bless Us, Every One','Escape on all three difficulties'],['nights','🌙','Three Nights Running','Open the nightly safe on 3 different days']];
function stars(){var t=DIFF[G.diff].target*60000;return G.hints===0&&elapsed()<t?3:G.hints<=2?2:1}
function coins(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;for(var i=0;i<34;i++){var c=document.createElement('span');c.className='ss-coin';c.textContent=pick(Math.random,['🪙','🪙','💷','❄️','✨']);c.style.left=(Math.random()*96)+'%';c.style.animationDuration=(2.2+Math.random()*2.2)+'s';c.style.animationDelay=(Math.random()*.9)+'s';R.appendChild(c);setTimeout(function(x){return function(){x.remove()}}(c),5200)}}
function openSafe(){var g=$('ss-safeimg');g.innerHTML=
 '<polygon points="600,290 576,276 576,371 600,398" fill="url(#ss-steelside)" stroke="#14181b" stroke-width="2"/><polygon points="600,290 720,290 682,276 576,276" fill="url(#ss-steeltop)" stroke="#14181b" stroke-width="2"/>'+
 '<rect x="600" y="290" width="120" height="108" rx="4" fill="url(#ss-steel)" stroke="#14181b" stroke-width="2.5"/>'+
 '<polygon points="608,298 712,298 694,310 626,310" fill="#2a2f34"/><polygon points="608,298 626,310 626,378 608,390" fill="#1d2125"/>'+
 '<rect x="626" y="310" width="68" height="68" fill="#0c0e10"/><rect x="608" y="298" width="104" height="92" fill="none" stroke="#14181b" stroke-width="2"/>'+
 '<rect x="626" y="310" width="68" height="68" fill="#ffcc4d" opacity=".18"><animate attributeName="opacity" values=".1;.38;.1" dur="1.6s" repeatCount="indefinite"/></rect>'+
 '<polygon points="608,344 712,344 694,348 626,348" fill="#3a3f44"/>'+
 '<text x="660" y="338" font-size="20" text-anchor="middle">💰💷</text><text x="660" y="372" font-size="16" text-anchor="middle">🪙🪙🪙</text><text x="660" y="386" font-size="12" text-anchor="middle">🪙🪙🪙🪙</text>'+
 '<g class="ss-door"><polygon points="600,290 548,302 548,410 600,398" fill="url(#ss-steel)" stroke="#14181b" stroke-width="2.5"/><polygon points="600,290 596,289 596,397 600,398" fill="#22272c"/><ellipse cx="572" cy="352" rx="9" ry="20" fill="url(#ss-dial)" stroke="#14181b" stroke-width="2"/><ellipse cx="572" cy="352" rx="3" ry="7" fill="#7d5f22"/></g>'}
function win(){G.end=Date.now();clearInterval(tick);clock();yay();setTimeout(yay,450);bong(1);
 openSafe();
 coins();var e=elapsed(),st=stars(),t=fmt(e),dk=G.diff,newB=[];
 ST.wins[dk]=(ST.wins[dk]||0)+1;var pb=!ST.best[dk]||e<ST.best[dk];if(pb)ST.best[dk]=e;
 if(G.daily){var td=today();if(!ST.days[td]||e<ST.days[td].t)ST.days[td]={t:e,s:st,d:dk,h:G.hints}}
 var earn=function(id){if(ST.badges.indexOf(id)<0){ST.badges.push(id);newB.push(id)}};
 earn('first');if(G.hints===0)earn('nohint');if(e<5*60000)earn('fast');if(G.simonMiss===0)earn('memory');if(dk==='hard'&&!G.out)earn('hard');
 if(ST.wins.easy&&ST.wins.normal&&ST.wins.hard)earn('all3');if(Object.keys(ST.days).length>=3)earn('nights');sv('ss-stats',ST);
 try{localStorage.setItem('cer-last',JSON.stringify({game:'Scrooge’s Safe',time:t}))}catch(x){}
 var share='🔐 Scrooge’s Safe'+(G.daily?' · '+prettyDay():'')+' · '+DIFF[dk].name+'\n'+'⭐'.repeat(st)+'☆'.repeat(3-st)+' in '+t+(G.hints?', '+G.hints+' hint'+(G.hints>1?'s':''):', no hints')+'\n'+URLP;
 setTimeout(function(){$('ss-play').hidden=true;$('ss-timer').hidden=true;$('ss-hint').hidden=true;var E=$('ss-end');E.hidden=false;
  E.innerHTML='<div class="ss-win"><h2 style="margin:6px 0">The safe swings open!</h2><p style="font-family:var(--serif,Georgia,serif);font-size:1.15rem;margin:0">Scrooge sends the biggest turkey in the shop to the Cratchits. <em>“God bless us, every one!”</em></p>'+
  '<div class="ss-stars" aria-label="'+st+' out of 3 stars">'+[0,1,2].map(function(i){return '<span>'+(i<st?'⭐':'☆')+'</span>'}).join('')+'</div>'+
  '<p><span class="ss-chip">⏱ '+t+'</span> <span class="ss-chip">💡 '+G.hints+' hint'+(G.hints===1?'':'s')+'</span> <span class="ss-chip">'+DIFF[dk].name+'</span>'+(pb?' <span class="ss-chip" style="border-color:#c9a24a">🏆 New best!</span>':'')+'</p>'+
  (st<3?'<p style="color:#cdbfa6;font-size:.9rem;margin:4px 0">For 3 stars: no hints and under '+DIFF[dk].target+' minutes.</p>':'')+
  (newB.length?'<h3 style="margin:14px 0 4px">New badge'+(newB.length>1?'s':'')+'!</h3><div class="ss-badges" style="justify-content:center">'+newB.map(function(id){var b=BADGES.filter(function(x){return x[0]===id})[0];return '<div class="ss-badge new"><i>'+b[1]+'</i><span><strong>'+b[2]+'</strong><br>'+b[3]+'</span></div>'}).join('')+'</div>':'')+
  '<div class="ss-row" style="justify-content:center;margin-top:14px"><button class="ss-btn" id="ss-share">📣 Share your result</button><a class="ss-btn ghost" href="../../tools/certificate-maker/" style="text-decoration:none">🎓 Make a certificate</a></div>'+
  '<p style="margin:10px 0 0">Enjoyed it? Scrooge’s Safe is free. <a href="https://buymeacoffee.com/freesites" target="_blank" rel="noopener">☕ Buy me a coffee</a> to help keep it that way.</p>'+
  '<div class="ss-row" style="justify-content:center"><button class="ss-btn ghost" id="ss-more">🎲 Play a new random safe</button><button class="ss-btn ghost" id="ss-home">Choose difficulty</button></div>'+
  (G.daily?'<p style="color:#cdbfa6;margin-top:12px">🌙 A new nightly safe unlocks at midnight. Come back tomorrow and see if you can beat your friends.</p>':'')+'</div>';
  $('ss-share').onclick=function(){var b=this;if(navigator.share){navigator.share({text:share}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(share).then(function(){b.textContent='✅ Copied! Paste it to your friends'})}else{prompt('Copy your result:',share)}};
  $('ss-more').onclick=function(){begin(G.diff,false)};$('ss-home').onclick=home;
  E.scrollIntoView({behavior:'smooth',block:'nearest'})},1600)}
function begin(diff,daily){var seed=daily?hs('ss|'+today()+'|'+diff):hs(String(Date.now())+Math.random());
 G=gen(seed,diff);G.daily=daily;G.t0=Date.now();G.pen=0;ST.plays=(ST.plays||0)+1;sv('ss-stats',ST);
 $('ss-start').hidden=true;$('ss-end').hidden=true;$('ss-play').hidden=false;$('ss-timer').hidden=false;$('ss-hint').hidden=false;$('ss-hint').textContent='💡 Hint';
 resetSafe();$('ss-cflame').style.display='';$('ss-chalo').style.display='';$('ss-wax').setAttribute('y',312);$('ss-wax').setAttribute('height',50);$('ss-cflame').removeAttribute('transform');
 ledger();clearInterval(tick);tick=setInterval(clock,500);clock();setHour(11,45);
 say('Ebenezer Scrooge','Bah! Humbug! Christmas Eve, and my safe locked up tight. I’ll not be disturbed… What was that? Chains? On the stairs?',function(){setTimeout(function(){chapter(0)},500)});
 R.scrollIntoView({behavior:'smooth',block:'start'})}
function untilMidnight(){var n=new Date(),m=new Date(n);m.setHours(24,0,0,0);var s=Math.floor((m-n)/1000);return Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m'}
var tabDaily=true;
function home(){G=null;clearInterval(tick);showGhost(null);setHour(11,45);$('ss-play').hidden=true;$('ss-end').hidden=true;$('ss-timer').hidden=true;$('ss-hint').hidden=true;
 resetSafe();
 var td=ST.days[today()],best=function(d){return ST.best[d]?'<small>Your best: '+fmt(ST.best[d])+'</small>':''};
 var S=$('ss-start');S.hidden=false;
 S.innerHTML='<h2 style="margin:6px 0 4px">Christmas Eve, 1843. Can you open Scrooge’s safe before morning?</h2>'+
 '<p style="margin:0;color:#e6d8bf">Four ghosts visit at midnight. Each sets you a puzzle and gives you one number for the safe. Every safe is different, so you can play again and again.</p>'+
 '<div class="ss-tabs" role="group" aria-label="Which safe"><button id="ss-td" aria-pressed="'+tabDaily+'">🌙 Tonight’s safe</button><button id="ss-tr" aria-pressed="'+(!tabDaily)+'">🎲 Random safe</button></div>'+
 '<p style="margin:2px 0 0;font-size:.9rem;color:#cdbfa6">'+(tabDaily?'Everyone gets the same nightly safe today, so you can compare times with friends. A new one unlocks in '+untilMidnight()+'.':'A brand-new safe with different puzzles every time you play.')+'</p>'+
 (tabDaily&&td?'<p class="ss-chip" style="margin-top:8px">✅ You opened tonight’s safe in '+fmt(td.t)+' '+'⭐'.repeat(td.s)+'. Play again to beat it.</p>':'')+
 '<div class="ss-modes">'+['easy','normal','hard'].map(function(d){return '<button data-m="'+d+'"><strong>'+{easy:'🧒',normal:'🎩',hard:'🕯️'}[d]+' '+DIFF[d].name+'</strong><small>'+DIFF[d].sub+'</small>'+best(d)+'</button>'}).join('')+'</div>'+
 '<h3 style="margin:14px 0 2px;font-size:1rem">Your badges ('+ST.badges.length+'/'+BADGES.length+')</h3><div class="ss-badges">'+BADGES.map(function(b){return '<div class="ss-badge'+(ST.badges.indexOf(b[0])<0?' locked':'')+'"><i>'+b[1]+'</i><span><strong>'+b[2]+'</strong><br>'+b[3]+'</span></div>'}).join('')+'</div>';
 $('ss-td').onclick=function(){tabDaily=true;home()};$('ss-tr').onclick=function(){tabDaily=false;home()};
 S.querySelectorAll('[data-m]').forEach(function(b){b.onclick=function(){begin(b.getAttribute('data-m'),tabDaily)}})}
home();
var wb=document.getElementById('ss-walk-btn');if(wb)wb.onclick=function(){document.getElementById('ss-walk').hidden=false;this.hidden=true};
window.__ss={get G(){return G}};
})();
</script>"""


def build():
    faq = [
        ("Is there a Scrooge escape room you can play online?", "Yes. Scrooge’s Safe Online is a free Christmas escape room based on A Christmas Carol that you play in your browser. Four ghosts each set you a puzzle, and their numbers open Scrooge’s safe. There’s no download, sign-up or payment."),
        ("How long does it take?", "Most players finish in 8–15 minutes. On Scrooge difficulty you have 20 minutes before the candle burns out, and each hint burns it a minute faster."),
        ("Is it different every time?", "Yes. The words, the feast, the bell order and the safe code change every game. There is also a nightly safe that is the same for everyone that day, so you can compare times with friends."),
        ("What age is it for?", "Apprentice mode suits ages 9 and up, Clerk suits ages 12 and up, and Scrooge difficulty is for teenagers and adults. Younger children can play with a grown-up."),
        ("Can we play it as a team or over Zoom or Microsoft Teams?", "Yes. One person shares their screen and everyone calls out answers. For a work Christmas party, give everyone the nightly safe and compare finishing times, or see our Christmas team-building games for work."),
        ("Do I need to know A Christmas Carol?", "No. Everything you need is in the game. Knowing the story helps with the final safe, where the numbers go in the order the ghosts visit Scrooge: Jacob Marley first, then the ghosts of Christmas Past, Present and Yet to Come."),
        ("Is there a printable version?", "Yes. Scrooge’s Safe is also a free printable escape room for adults and teens, with a pigpen cipher, mirror writing, a Caesar shift and a logic lock to hide around the house."),
    ]
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Play online · Free · A Christmas Carol</p>
<h1>Scrooge’s Safe Online: an animated Christmas escape room</h1>
{byline().replace("22 November 2026", "16 December 2026")}
<p class="answer">Scrooge’s Safe Online is a free animated Christmas escape room based on A Christmas Carol. On Christmas Eve, 1843, four ghosts visit Scrooge. Each one sets a puzzle (a chain cipher, a pigpen code, a feast to count and a bell memory test) and gives you a number to open his safe. Every safe is different, it takes 8–15 minutes and there are three difficulty levels.</p>
{spec_table([("Players", "1–6 (share one screen)"), ("Ages", "9+ (Apprentice), 12+ (Clerk), teens and adults (Scrooge)"), ("Time", "8–15 minutes"), ("Replay", "New puzzles every game, plus a nightly safe"), ("Works on", "Phone, tablet or computer"), ("Cost", "Free, no sign-up")])}
{GAME_HTML}
<h2>How to play</h2>
<ol class="steps">
<li><strong>Tap ⛶ Full screen</strong> for the best view. It works on phones, tablets and computers, and on a TV or shared screen.</li>
<li><strong>Choose tonight’s safe or a random safe</strong>, then pick Apprentice, Clerk or Scrooge.</li>
<li><strong>Meet the four ghosts.</strong> The clock strikes and each spirit appears with a puzzle.</li>
<li><strong>Solve each puzzle</strong> to get a number. It’s written in your ledger under the ghost’s name.</li>
<li><strong>Open the safe</strong> by putting the numbers in the order the ghosts visited.</li>
<li><strong>Earn stars and badges</strong>, share your time and try to beat it tomorrow.</li>
</ol>

<h2>The four ghosts and their puzzles</h2>
<table class="compare"><thead><tr><th>Hour</th><th>Ghost</th><th>Puzzle</th></tr></thead><tbody>
<tr><td>Midnight</td><td>⛓️ Jacob Marley</td><td>Undo the letters on his chain with a sliding letter strip (a Caesar shift)</td></tr>
<tr><td>1 o’clock</td><td>🕯️ The Ghost of Christmas Past</td><td>Read the pigpen code scratched into young Ebenezer’s school desk</td></tr>
<tr><td>2 o’clock</td><td>🎄 The Ghost of Christmas Present</td><td>Count the food on the Cratchits’ table and do the sum</td></tr>
<tr><td>3 o’clock</td><td>💀 The Ghost of Christmas Yet to Come</td><td>Watch the church bells ring, then repeat the order from memory</td></tr>
</tbody></table>

<h2>Difficulty levels</h2>
<table class="compare"><thead><tr><th>Level</th><th>Best for</th><th>What changes</th></tr></thead><tbody>
<tr><td>🧒 Apprentice</td><td>Ages 9+, families</td><td>Small letter shifts, short words, simple sums, 4 bells; the safe order is spelled out</td></tr>
<tr><td>🎩 Clerk</td><td>Ages 12+</td><td>Bigger shifts, two-step sums, 5 bells</td></tr>
<tr><td>🕯️ Scrooge</td><td>Teens and adults</td><td>A 20-minute candle that burns down, the pigpen key hidden, longer words, harder sums and 7 bells; each hint burns the candle a minute faster</td></tr>
</tbody></table>

<h2>Why you’ll want to play again</h2>
<ul>
<li><strong>A new safe every time.</strong> The words, the feast, the bells and the code are different in every game.</li>
<li><strong>Tonight’s safe.</strong> Everyone in the world gets the same safe each day, so you can race your family, class or office.</li>
<li><strong>Stars and best times.</strong> Get 3 stars by finishing with no hints inside the target time.</li>
<li><strong>Seven badges to collect</strong>, from “Bah, Humbug!” to “God Bless Us, Every One”.</li>
</ul>
<p>Your times and badges are saved on your own device. Nothing is sent anywhere and there’s nothing to sign up for.</p>

<h2>Playing with a family, class or team</h2>
<p>Put the game on the TV or share your screen on a video call and let everyone shout out answers. Teachers can run Apprentice mode on the classroom whiteboard alongside A Christmas Carol in English lessons. For work, everyone plays tonight’s safe on their own and posts their time in the chat, or see our <a href="../christmas-team-building-games/">Christmas team-building games for work</a>.</p>
<p>Prefer paper? <a href="../../printable/scrooges-safe/">Scrooge’s Safe</a> is also a free printable escape room for adults, with clue cards to hide around the house.</p>
{faq_html(faq)}
<h2>Try next</h2>
<ul>
<li><a href="../escape-santas-workshop/">Escape Santa’s Workshop</a>: point-and-click, explore 3 rooms</li>
<li><a href="../office-party-escape/">The Office Party Escape</a>: for work teams</li>
<li><a href="../reindeer-team-race/">Reindeer Rescue: Team Race</a>: teams with a free leaderboard</li>
<li><a href="../../printable/scrooges-safe/">Scrooge’s Safe (printable)</a>: the 45–60 minute version</li>
</ul>
</div>
{GAME_JS}"""
    schema = {"@type": ["Game", "CreativeWork"], "name": NAME, "url": DOMAIN + "/" + PATH,
              "description": "A free animated online Christmas escape room based on A Christmas Carol, with randomised puzzles, a nightly safe, three difficulty levels and badges.",
              "genre": ["Escape room", "Puzzle"], "gamePlatform": "Web browser", "isAccessibleForFree": True,
              "inLanguage": "en-GB", "typicalAgeRange": "9-", "timeRequired": "PT15M",
              "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 6},
              "isBasedOn": {"@type": "Book", "name": "A Christmas Carol", "author": {"@type": "Person", "name": "Charles Dickens"}},
              "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"},
              "image": f"{DOMAIN}/assets/og/scrooges-safe-online.png", "datePublished": "2026-12-16", "dateModified": "2026-12-16"}
    page(PATH, "Scrooge’s Safe Online: Free Christmas Escape Room Game",
         "Play Scrooge’s Safe online free: an animated Christmas Carol escape room with four ghosts, a new safe every game, a nightly challenge and 3 difficulty levels.",
         body, crumbs=[("Play online", "play-online/"), (NAME, PATH)],
         schema=[schema, faq_schema(faq)], active="Play online", extra_head=CSS,
         og_image="assets/og/scrooges-safe-online.png")
