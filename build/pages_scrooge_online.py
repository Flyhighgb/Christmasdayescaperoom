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
#ss-pend{transform-box:view-box;transform-origin:285px 150px;animation:sspend 2s ease-in-out infinite alternate}
#ss-hh,#ss-mh{transform-box:view-box;transform-origin:285px 118px;transition:transform 1.6s cubic-bezier(.4,1.6,.5,1)}
#ss-glow{animation:ssglow 4s ease-in-out infinite}
#ss-chalo{animation:ssglow 2.5s ease-in-out infinite}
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
<button class="ss-btn ghost small" id="ss-mute" aria-pressed="false">🔔 Sound on</button></span></div>
<div class="ss-scene" id="ss-scene"></div>
<div id="ss-start" class="ss-start"></div>
<div id="ss-play" hidden>
<div class="ss-say" aria-live="polite"><div class="who" id="ss-who"></div><div class="txt" id="ss-txt"></div></div>
<div id="ss-puz"></div>
<div class="ss-ledger" id="ss-ledger" aria-label="Numbers the ghosts gave you"></div>
</div>
<div id="ss-end" hidden></div>
</section>"""

GAME_JS = r"""<script>
(function(){
var R=document.getElementById('ss'),$=function(i){return document.getElementById(i)};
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
function scene(){
 var i,snow='',dust='',embers='',dam='',boards='';
 for(i=0;i<30;i++){var x=565+((i*37)%160),d=(4+(i%5)*1.3).toFixed(1),dl=(-(i*0.7)%6).toFixed(1);snow+='<circle cx="'+x+'" cy="'+(45+(i*13)%30)+'" r="'+(1+(i%3)*.6)+'" fill="#fff" opacity=".9" style="animation-duration:'+d+'s;animation-delay:'+dl+'s"/>'}
 for(i=0;i<14;i++){dust+='<circle cx="'+(560+(i*29)%170)+'" cy="'+(220+(i*47)%170)+'" r="'+(0.8+(i%3)*.5)+'" fill="#e8eefc" style="animation-delay:-'+(i*1.3).toFixed(1)+'s;animation-duration:'+(9+i%5*2)+'s"/>'}
 for(i=0;i<9;i++){embers+='<circle cx="'+(96+(i*11)%60)+'" cy="330" r="1.6" fill="#ffb43a" style="animation-delay:-'+(i*.37).toFixed(2)+'s;animation-duration:'+(1.8+(i%4)*.5)+'s"/>'}
 for(i=0;i<20;i++){boards+='<line x1="'+(i*44)+'" y1="336" x2="'+(i*44-60)+'" y2="420" stroke="#1a0f08" stroke-width="1.5" opacity=".7"/>'}
 return '<svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Scrooge in his nightcap by the fire on Christmas Eve, with a grandfather clock, a candle, a moonlit window and his iron safe" id="ss-svg">'+
 '<defs>'+
  '<linearGradient id="ss-wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a2418"/><stop offset=".45" stop-color="#341912"/><stop offset="1" stop-color="#221a24"/></linearGradient>'+
  '<pattern id="ss-dam" width="46" height="56" patternUnits="userSpaceOnUse"><path d="M23 6 c8 8 8 16 0 22 c-8 -6 -8 -14 0 -22z M23 34 c5 4 5 10 0 14 c-5 -4 -5 -10 0 -14z M0 30 c6 -2 10 2 10 6 M46 30 c-6 -2 -10 2 -10 6" fill="none" stroke="#c9a24a" stroke-width="1.2" opacity=".14"/></pattern>'+
  '<linearGradient id="ss-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d2312"/><stop offset="1" stop-color="#1e1108"/></linearGradient>'+
  '<linearGradient id="ss-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2414"/><stop offset="1" stop-color="#140b05"/></linearGradient>'+
  '<linearGradient id="ss-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#061024"/><stop offset="1" stop-color="#1c3358"/></linearGradient>'+
  '<radialGradient id="ss-moon" cx="50%" cy="50%" r="50%"><stop offset=".45" stop-color="#fffbe6" stop-opacity=".55"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".16"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="ss-curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4d0f12"/><stop offset=".3" stop-color="#8e2228"/><stop offset=".55" stop-color="#5a1216"/><stop offset=".8" stop-color="#9a2a2e"/><stop offset="1" stop-color="#4d0f12"/></linearGradient>'+
  '<linearGradient id="ss-marble" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a39a8e"/><stop offset=".5" stop-color="#7e756b"/><stop offset="1" stop-color="#5b544c"/></linearGradient>'+
  '<linearGradient id="ss-fo" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a14"/><stop offset="1" stop-color="#ff9a2a" stop-opacity=".2"/></linearGradient>'+
  '<radialGradient id="ss-fireglow" cx="14%" cy="78%" r="48%"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".55"/><stop offset=".5" stop-color="#ff8a2a" stop-opacity=".14"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-cglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd27a" stop-opacity=".5"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-case" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2e180a"/><stop offset=".35" stop-color="#6a3d1c"/><stop offset=".6" stop-color="#4d2b13"/><stop offset="1" stop-color="#26140a"/></linearGradient>'+
  '<linearGradient id="ss-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6dd8c"/><stop offset=".5" stop-color="#c9a24a"/><stop offset="1" stop-color="#7d5f22"/></linearGradient>'+
  '<radialGradient id="ss-face" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#d9c9a3"/></radialGradient>'+
  '<linearGradient id="ss-steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b737b"/><stop offset=".45" stop-color="#3f464d"/><stop offset="1" stop-color="#22272c"/></linearGradient>'+
  '<linearGradient id="ss-velvet" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#16302a"/><stop offset=".5" stop-color="#2c5a4a"/><stop offset="1" stop-color="#16302a"/></linearGradient>'+
  '<linearGradient id="ss-gown" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfc6b2"/><stop offset=".5" stop-color="#f4eee0"/><stop offset="1" stop-color="#bdb39d"/></linearGradient>'+
  '<radialGradient id="ss-fog" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#cfd8e8" stop-opacity=".22"/><stop offset="1" stop-color="#cfd8e8" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-vig" cx="50%" cy="52%" r="72%"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient>'+
  '<radialGradient id="ss-gh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#e6f2ff" stop-opacity=".7"/><stop offset="1" stop-color="#e6f2ff" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-mbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8ecf7" stop-opacity=".95"/><stop offset=".7" stop-color="#9fc4da" stop-opacity=".55"/><stop offset="1" stop-color="#9fc4da" stop-opacity="0"/></linearGradient>'+
  '<radialGradient id="ss-pglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff8d6" stop-opacity=".95"/><stop offset=".4" stop-color="#ffe9a0" stop-opacity=".35"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-pbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#fff3c4" stop-opacity=".3"/></linearGradient>'+
  '<linearGradient id="ss-robe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0f4a2c"/><stop offset=".45" stop-color="#2a8a55"/><stop offset="1" stop-color="#0d3d24"/></linearGradient>'+
  '<radialGradient id="ss-warm" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffcf70" stop-opacity=".45"/><stop offset="1" stop-color="#ffcf70" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-black" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1b22"/><stop offset=".6" stop-color="#07070a"/><stop offset="1" stop-color="#07070a" stop-opacity=".2"/></linearGradient>'+
  '<radialGradient id="ss-smoke" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".7"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'+
  '<clipPath id="ss-win"><rect x="560" y="40" width="170" height="150"/></clipPath>'+
 '</defs>'+
 // wall + damask + wainscot
 '<rect width="800" height="420" fill="url(#ss-wall)"/><rect width="800" height="250" fill="url(#ss-dam)"/>'+
 '<rect y="244" width="800" height="92" fill="url(#ss-wood)"/><rect y="244" width="800" height="6" fill="#5a3519"/>'+
 L([0,1,2,3,4,5,6,7].map(function(k){return '<rect x="'+(8+k*100)+'" y="260" width="84" height="64" rx="3" fill="none" stroke="#5a3519" stroke-width="2" opacity=".7"/>'}))+
 // floor + rug
 '<rect y="336" width="800" height="84" fill="url(#ss-floor)"/>'+boards+
 '<g opacity=".95"><rect x="300" y="352" width="300" height="56" rx="6" fill="#5c1517"/><rect x="308" y="358" width="284" height="44" rx="4" fill="none" stroke="#c9a24a" stroke-width="2" opacity=".7"/>'+
 L([0,1,2,3,4,5].map(function(k){return '<path d="M'+(330+k*46)+' 380 l12 -12 l12 12 l-12 12z" fill="#8e2a22" stroke="#c9a24a" stroke-width="1" opacity=".8"/>'}))+'</g>'+
 // window: sky, moon, rooftops, snow, frame, frost
 '<rect x="560" y="40" width="170" height="150" fill="url(#ss-sky)"/><g clip-path="url(#ss-win)"><circle cx="690" cy="78" r="44" fill="url(#ss-moon)"/><circle cx="690" cy="78" r="18" fill="#fbf6e2"/><circle cx="684" cy="74" r="4" fill="#e9e1c6"/><circle cx="696" cy="84" r="2.5" fill="#e9e1c6"/>'+
 '<path d="M560 190 V150 h18 v-10 h8 v10 h22 l12 -14 l12 14 h16 v-22 h6 v22 h20 v-8 h28 v8 h12 l14 -12 l14 12 h10 V190z" fill="#0a0f1a"/>'+
 '<rect x="584" y="156" width="5" height="6" fill="#ffcf70" opacity=".8"/><rect x="650" y="160" width="5" height="6" fill="#ffcf70" opacity=".6"/><rect x="708" y="164" width="5" height="6" fill="#ffcf70" opacity=".7"/>'+
 '<g class="ss-snow">'+snow+'</g><circle cx="560" cy="40" r="26" fill="#fff" opacity=".18"/><circle cx="730" cy="190" r="30" fill="#fff" opacity=".18"/><circle cx="560" cy="190" r="22" fill="#fff" opacity=".14"/></g>'+
 '<rect x="555" y="35" width="180" height="160" fill="none" stroke="#3b2414" stroke-width="10"/><line x1="645" y1="40" x2="645" y2="190" stroke="#3b2414" stroke-width="6"/><line x1="560" y1="115" x2="730" y2="115" stroke="#3b2414" stroke-width="6"/><rect x="548" y="192" width="194" height="9" fill="#4a2c17"/>'+
 // moonbeam + dust
 '<polygon points="562,192 728,192 790,420 470,420" fill="url(#ss-beam)"/><g class="ss-dust">'+dust+'</g>'+
 // curtains + pelmet
 '<path d="M540 28 h210 v20 h-210z" fill="#5a1216"/><path d="M540 48 q6 70 -2 150 q10 16 28 8 q-14 -70 -4 -158z" fill="url(#ss-curt)"/><path d="M750 48 q-6 70 2 150 q-10 16 -28 8 q14 -70 4 -158z" fill="url(#ss-curt)"/>'+
 '<path d="M540 48 q35 22 70 0 q35 22 70 0 q35 22 70 0" fill="#7a1c20" stroke="#c9a24a" stroke-width="1.5"/>'+
 // fireplace
 '<rect x="20" y="182" width="190" height="16" rx="2" fill="url(#ss-marble)"/><rect x="14" y="176" width="202" height="9" rx="2" fill="#8d8478"/>'+
 '<rect x="30" y="198" width="170" height="140" fill="url(#ss-marble)"/><path d="M58 338 V262 a57 52 0 0 1 114 0 V338z" fill="#2a120a"/>'+
 '<g opacity=".55">'+L([0,1,2,3,4,5].map(function(r){return L([0,1,2,3,4].map(function(c){return '<rect x="'+(64+c*22+(r%2)*11)+'" y="'+(266+r*12)+'" width="20" height="10" fill="#5a2216"/>'}))}))+'</g>'+
 '<path d="M58 338 V262 a57 52 0 0 1 114 0 V338z" fill="none" stroke="#4a443d" stroke-width="5"/><rect x="104" y="204" width="22" height="16" fill="#9a9184"/>'+
 '<ellipse cx="115" cy="334" rx="44" ry="7" fill="#ff7a1a" opacity=".55"/><path d="M84 334 l62 -6 M86 328 l58 6" stroke="#3a1d0c" stroke-width="8" stroke-linecap="round"/>'+
 '<g>'+fire(100,332,1.8,'')+fire(118,333,2.4,'')+fire(136,332,1.7,'')+'</g><g class="ss-embers">'+embers+'</g>'+
 '<path d="M74 338 h82 M74 338 v-10 M156 338 v-10 M88 338 v-12 M102 338 v-12 M116 338 v-12 M130 338 v-12 M144 338 v-12" stroke="#1a1a1a" stroke-width="3"/>'+
 // mantel items
 '<rect x="36" y="160" width="10" height="16" fill="url(#ss-brass)"/><rect x="38" y="146" width="6" height="15" fill="#efe6d0"/>'+flame(41,146,.6)+'<rect x="184" y="160" width="10" height="16" fill="url(#ss-brass)"/><rect x="186" y="146" width="6" height="15" fill="#efe6d0"/>'+flame(189,146,.6)+
 '<path d="M96 176 q19 -26 38 0z" fill="#3a2414"/><circle cx="115" cy="168" r="6" fill="url(#ss-face)" stroke="#c9a24a"/>'+
 '<rect width="800" height="420" fill="url(#ss-fireglow)" id="ss-glow"/>'+
 // Scrooge in his wing chair
 '<g id="ss-scrooge"><path d="M150 338 v-70 q0 -40 28 -44 q26 -2 30 20 v20 h28 v74z" fill="url(#ss-velvet)" stroke="#0e1f1a" stroke-width="2"/><rect x="150" y="300" width="96" height="22" rx="8" fill="#24493d"/><rect x="154" y="322" width="6" height="16" fill="#2a170c"/><rect x="236" y="322" width="6" height="16" fill="#2a170c"/>'+
 '<path d="M190 302 q-4 -46 22 -54 q24 4 22 54z" fill="url(#ss-gown)"/><path d="M212 300 h34 q8 0 8 10 v6 h-42z" fill="url(#ss-gown)"/><rect x="250" y="314" width="16" height="7" rx="3" fill="#5a1f12"/>'+
 '<circle cx="216" cy="236" r="13" fill="#e9caa6"/><path d="M227 236 l11 5 l-11 3z" fill="#dcb48d"/><circle cx="221" cy="232" r="1.8" fill="#2b1a0e"/><path d="M216 245 q6 3 10 0" stroke="#a36d4d" stroke-width="1.4" fill="none"/><path d="M204 238 q-3 10 4 14" stroke="#e6e0d6" stroke-width="3" fill="none"/>'+
 '<path d="M204 230 q8 -20 26 -6 q-14 -2 -24 6z" fill="#a81f2a"/><path d="M206 228 q-12 4 -16 22" stroke="#a81f2a" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="190" cy="252" r="4" fill="#f1e4c4"/><path d="M203 232 q13 -6 27 -6" stroke="#f1e4c4" stroke-width="3" fill="none"/>'+
 '<ellipse cx="236" cy="278" rx="13" ry="5" fill="#d9d0bd"/><path d="M223 278 q13 12 26 0" fill="#bfb6a2"/><path d="M220 270 q8 6 14 6" stroke="#e9caa6" stroke-width="5" stroke-linecap="round" fill="none"/><line x1="238" y1="276" x2="246" y2="262" stroke="#9a9a9a" stroke-width="2"/></g>'+
 // grandfather clock
 '<path d="M243 72 q42 -34 84 0z" fill="#4a2a13"/><circle cx="285" cy="44" r="4" fill="url(#ss-brass)"/><circle cx="250" cy="66" r="3" fill="url(#ss-brass)"/><circle cx="320" cy="66" r="3" fill="url(#ss-brass)"/>'+
 '<rect x="246" y="70" width="78" height="86" rx="4" fill="url(#ss-case)" stroke="#1a0d05" stroke-width="2"/><rect x="254" y="156" width="62" height="168" fill="url(#ss-case)" stroke="#1a0d05" stroke-width="2"/><rect x="244" y="324" width="82" height="14" fill="#3a200e"/>'+
 '<circle cx="285" cy="118" r="31" fill="url(#ss-brass)"/><circle cx="285" cy="118" r="27" fill="url(#ss-face)"/>'+
 L([0,1,2,3,4,5,6,7,8,9,10,11].map(function(k){var a=k*Math.PI/6,big=k%3===0;return '<line x1="'+(285+(big?18:21)*Math.sin(a)).toFixed(1)+'" y1="'+(118-(big?18:21)*Math.cos(a)).toFixed(1)+'" x2="'+(285+24*Math.sin(a)).toFixed(1)+'" y2="'+(118-24*Math.cos(a)).toFixed(1)+'" stroke="#2b2118" stroke-width="'+(big?2.4:1.2)+'"/>'}))+
 '<line id="ss-hh" x1="285" y1="118" x2="285" y2="103" stroke="#1d1a16" stroke-width="3.5" stroke-linecap="round" style="transform:rotate(330deg)"/>'+
 '<line id="ss-mh" x1="285" y1="118" x2="285" y2="96" stroke="#1d1a16" stroke-width="2" stroke-linecap="round" style="transform:rotate(300deg)"/><circle cx="285" cy="118" r="3" fill="#7d5f22"/>'+
 '<rect x="264" y="164" width="42" height="134" rx="18" fill="#140a04"/><g id="ss-pend"><line x1="285" y1="150" x2="285" y2="266" stroke="url(#ss-brass)" stroke-width="2.5"/><circle cx="285" cy="272" r="12" fill="url(#ss-brass)"/><circle cx="281" cy="268" r="3" fill="#fff6cc" opacity=".7"/></g>'+
 '<rect x="264" y="164" width="42" height="134" rx="18" fill="#9fb6c9" opacity=".08"/>'+
 // table, ledger, candle
 '<ellipse cx="455" cy="340" rx="64" ry="6" fill="#000" opacity=".35"/><path d="M386 300 h138 l-8 10 h-122z" fill="#5a3519"/><rect x="392" y="296" width="126" height="6" rx="2" fill="#7a4a22"/><path d="M452 310 v26 M440 336 h30" stroke="#4a2a13" stroke-width="6"/>'+
 '<path d="M478 294 l22 -6 l20 6 l-20 4z" fill="#efe6d0" stroke="#bfae8a"/><line x1="500" y1="288" x2="500" y2="298" stroke="#bfae8a"/><path d="M512 288 l14 -26" stroke="#e9e1cf" stroke-width="2"/><path d="M526 262 q-2 8 -10 18" stroke="#fff" stroke-width="3" opacity=".8"/>'+
 '<g id="ss-candle"><circle cx="455" cy="236" r="70" fill="url(#ss-cglow)" id="ss-chalo"/><ellipse cx="455" cy="298" rx="18" ry="4" fill="url(#ss-brass)"/><path d="M441 298 q14 -10 28 0z" fill="url(#ss-brass)"/><rect id="ss-wax" x="447" y="250" width="16" height="50" rx="2" fill="#f3ead2"/><path d="M450 256 q-2 8 0 12" stroke="#ddd2b6" stroke-width="2" fill="none"/>'+
 '<g id="ss-cflame">'+flame(455,248,1.1,'','url(#ss-fo)')+flame(455,248,.6,'b','#fff3b8')+'<line x1="455" y1="249" x2="455" y2="244" stroke="#222" stroke-width="1"/></g></g>'+
 // safe
 '<ellipse cx="675" cy="342" rx="82" ry="7" fill="#000" opacity=".45"/>'+
 '<g id="ss-safeimg"><rect x="600" y="228" width="150" height="112" rx="8" fill="url(#ss-steel)" stroke="#14181b" stroke-width="3"/><rect x="610" y="238" width="130" height="92" rx="5" fill="none" stroke="#c9a24a" stroke-width="1.5" opacity=".8"/>'+
 L([[606,234],[744,234],[606,334],[744,334],[675,234],[675,334]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="2.2" fill="#9aa3ab"/>'}))+
 '<rect x="642" y="244" width="66" height="13" rx="2" fill="url(#ss-brass)"/><text x="675" y="254" font-size="8.5" text-anchor="middle" fill="#3a2a0a" font-family="Georgia,serif" font-weight="700">E. SCROOGE</text>'+
 '<circle cx="668" cy="292" r="25" fill="#1b1f23"/><circle cx="668" cy="292" r="20" fill="url(#ss-brass)"/>'+L([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15].map(function(k){var a=k*Math.PI/8;return '<line x1="'+(668+15*Math.sin(a)).toFixed(1)+'" y1="'+(292-15*Math.cos(a)).toFixed(1)+'" x2="'+(668+19*Math.sin(a)).toFixed(1)+'" y2="'+(292-19*Math.cos(a)).toFixed(1)+'" stroke="#5a4210" stroke-width="1"/>'}))+'<circle cx="668" cy="292" r="7" fill="#7d5f22"/><path d="M668 270 l-3 -6 h6z" fill="#e8e2d0"/>'+
 '<rect x="712" y="276" width="9" height="34" rx="4" fill="url(#ss-brass)"/><circle cx="716" cy="292" r="7" fill="url(#ss-brass)"/>'+
 '<rect x="606" y="340" width="12" height="6" fill="#1b1f23"/><rect x="732" y="340" width="12" height="6" fill="#1b1f23"/></g>'+
 // fog + ghost + vignette
 '<g class="ss-fog"><ellipse cx="300" cy="372" rx="210" ry="34" fill="url(#ss-fog)"/><ellipse cx="560" cy="386" rx="240" ry="30" fill="url(#ss-fog)"/></g>'+
 '<g id="ss-ghost"></g>'+
 '<rect width="800" height="420" fill="url(#ss-vig)" pointer-events="none"/>'+
 '</svg>'}
var GHOST_SVG={
 marley:'<g class="float"><ellipse cx="400" cy="200" rx="150" ry="170" fill="url(#ss-gh)" opacity=".55"/>'+
  '<path d="M354 150 q46 -30 92 0 q22 80 18 186 q-14 -12 -24 4 q-12 -16 -22 0 q-12 -16 -22 0 q-12 -16 -22 0 q-10 -16 -24 -4 q-14 -96 4 -186z" fill="url(#ss-mbody)"/>'+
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
 if(G.diff==='hard'){var left=LIMIT-e;$('ss-clock').textContent=fmt(left)+' of candle';var fr=Math.max(0,left/LIMIT);var h=8+42*fr;$('ss-wax').setAttribute('y',300-h);$('ss-wax').setAttribute('height',h);$('ss-cflame').setAttribute('transform','translate(0,'+(50-h)+')');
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
function openSafe(){var g=$('ss-safeimg');g.innerHTML='<rect x="600" y="228" width="150" height="112" rx="8" fill="#3a3f44" stroke="#22262a" stroke-width="4"/><rect x="612" y="240" width="126" height="88" rx="4" fill="#120f0c"/><rect x="612" y="240" width="126" height="88" fill="#ffcc4d" opacity=".18"><animate attributeName="opacity" values=".1;.35;.1" dur="1.6s" repeatCount="indefinite"/></rect>'+
 '<text x="675" y="300" font-size="34" text-anchor="middle">💰🪙💷</text><text x="675" y="318" font-size="18" text-anchor="middle">🪙🪙🪙🪙</text>'+
 '<g class="ss-door"><path d="M600 228 L548 214 L548 354 L600 340 Z" fill="#454b51" stroke="#22262a" stroke-width="4"/><ellipse cx="572" cy="284" rx="9" ry="18" fill="#c9a24a"/></g>'}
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
  '<div class="ss-row" style="justify-content:center"><button class="ss-btn ghost" id="ss-more">🎲 Play a new random safe</button><button class="ss-btn ghost" id="ss-home">Choose difficulty</button></div>'+
  (G.daily?'<p style="color:#cdbfa6;margin-top:12px">🌙 A new nightly safe unlocks at midnight. Come back tomorrow and see if you can beat your friends.</p>':'')+'</div>';
  $('ss-share').onclick=function(){var b=this;if(navigator.share){navigator.share({text:share}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(share).then(function(){b.textContent='✅ Copied! Paste it to your friends'})}else{prompt('Copy your result:',share)}};
  $('ss-more').onclick=function(){begin(G.diff,false)};$('ss-home').onclick=home;
  E.scrollIntoView({behavior:'smooth',block:'nearest'})},1600)}
function begin(diff,daily){var seed=daily?hs('ss|'+today()+'|'+diff):hs(String(Date.now())+Math.random());
 G=gen(seed,diff);G.daily=daily;G.t0=Date.now();G.pen=0;ST.plays=(ST.plays||0)+1;sv('ss-stats',ST);
 $('ss-start').hidden=true;$('ss-end').hidden=true;$('ss-play').hidden=false;$('ss-timer').hidden=false;$('ss-hint').hidden=false;$('ss-hint').textContent='💡 Hint';
 resetSafe();$('ss-cflame').style.display='';$('ss-chalo').style.display='';$('ss-wax').setAttribute('y',250);$('ss-wax').setAttribute('height',50);$('ss-cflame').removeAttribute('transform');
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
