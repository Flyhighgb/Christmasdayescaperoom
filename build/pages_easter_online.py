"""The Golden Egg: animated, randomised Easter online escape room (daily egg, 3 difficulties, badges)."""
from layout import page, faq_html, faq_schema, spec_table, byline, DOMAIN, PERSON_ID

PATH = "easter/golden-egg/"
NAME = "The Golden Egg"

CSS = r"""<style>
.ss{background:#2a1f45;color:#f6f2ff;border-radius:22px;padding:14px;margin-top:28px;box-shadow:0 18px 40px rgba(0,0,0,.25);position:relative;overflow:hidden}
.ss a{color:#ffe59a}
.ss h2,.ss h3{color:#ffe59a;font-family:var(--serif,Georgia,serif)}
.ss-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:2px 4px 10px}
.ss-chip{display:inline-flex;align-items:center;gap:6px;background:#3b2d5c;border:1px solid #5a4a85;border-radius:999px;padding:4px 12px;font-size:.9rem;font-variant-numeric:tabular-nums}
.ss-btn{font:600 .95rem var(--sans);border:0;border-radius:999px;padding:10px 18px;cursor:pointer;background:#ffd76a;color:#2a1f45;transition:transform .15s,background .15s}
.ss-btn:hover{transform:translateY(-1px);background:#ffe59a}
.ss-btn.ghost{background:transparent;color:#f6f2ff;border:1px solid #5a4a85}
.ss-btn.small{padding:6px 12px;font-size:.85rem}
.ss-btn:disabled{opacity:.45;cursor:default;transform:none}
.ss.fs{position:fixed;inset:0;z-index:2000;border-radius:0;margin:0;overflow-y:auto;padding:10px 14px;-webkit-overflow-scrolling:touch}
.ss:fullscreen{width:100%;height:100%}
.ss.fs .ss-bar{position:sticky;top:-10px;z-index:4;background:#2a1f45;padding-top:6px}
@media (min-width:900px){.ss.fs .ss-stage{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(340px,1fr);gap:16px;align-items:start}.ss.fs .ss-scene{position:sticky;top:52px}.ss.fs .ss-side .ss-say{margin-top:0}}
@media (max-width:899px){.ss.fs .ss-scene{position:sticky;top:44px;z-index:3}}
.ss-scene{border-radius:14px;overflow:hidden;line-height:0;position:relative;background:#000}
.ss-scene svg{width:100%;height:auto;display:block}
.ss-say{background:#3b2d5c;border:1px solid #5a4a85;border-radius:14px;padding:12px 16px;margin-top:10px;min-height:64px}
.ss-say .who{font-weight:800;color:#ffe59a;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase}
.ss-say .txt{font-family:var(--serif,Georgia,serif);font-size:1.1rem;line-height:1.5}
.ss-puz{background:#fffdf2;color:#1d1a16;border-radius:14px;padding:16px;margin-top:10px;animation:ssup .5s ease both}
.ss-puz h3{color:#5a3a8a;margin:0 0 6px}
.ss-puz .msg{min-height:1.4em;font-weight:700;margin:8px 0 0}
.ss-puz .msg.good{color:#1f6b45}.ss-puz .msg.bad{color:#b3263a}
.ss-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:10px}
.ss-in{font:700 1.3rem var(--sans);letter-spacing:.2em;text-transform:uppercase;padding:8px 12px;border:2px solid #c9b6ff;border-radius:10px;width:11em;max-width:100%;background:#fff}
.ss-ledger{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.ss-ledger .slot{background:#3b2d5c;border:1px dashed #5a4a85;border-radius:10px;padding:6px 10px;font-size:.85rem;min-width:120px}
.ss-ledger .slot b{display:block;font-size:1.4rem;color:#ffe59a;font-family:var(--serif,Georgia,serif)}
.ss-ledger .slot.got{border-style:solid;border-color:#ffd76a;animation:sspop .6s ease}
.ss-links{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:10px 0}
.ss-link{width:46px;height:60px;border:2px solid #c9b6ff;border-radius:50% 50% 48% 48%/60% 60% 40% 40%;display:grid;place-items:center;font:800 1.35rem var(--sans);color:#5a3a8a;background:linear-gradient(#fff6c4,#ffd76a);box-shadow:0 3px 0 #e0c060;animation:ssswing 2.4s ease-in-out infinite;transform-origin:50% -10px}
.ss-link:nth-child(2n){animation-delay:-.6s}.ss-link:nth-child(3n){animation-delay:-1.2s}
.ss-wheel{overflow-x:auto;margin-top:8px;padding-bottom:4px}
.ss-strip{display:flex;font:700 .95rem var(--mono,monospace)}
.ss-strip span{flex:0 0 26px;text-align:center;padding:4px 0;border:1px solid #e0d6f6;background:#fff}
.ss-strip.bot span{background:#fff6c4;transition:transform .35s cubic-bezier(.3,1.4,.6,1)}
.ss-strip.top span{background:#e9eef3}
.ss-strip span.lab{flex:0 0 46px;font:700 .7rem var(--sans);background:#5a3a8a!important;color:#fff;text-transform:uppercase;display:flex;align-items:center;justify-content:center}
.ss-glyphs{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin:10px 0}
.ss-glyphs svg{width:44px;height:52px;background:#fffaf0;border:2px solid #c9b6ff;border-radius:50% 50% 46% 46%/58% 58% 42% 42%;padding:4px}
.ss-key{display:grid;grid-template-columns:repeat(auto-fill,minmax(52px,1fr));gap:6px;margin-top:8px}
.ss-key div{text-align:center;font:700 .8rem var(--sans);background:#fff;border:1px solid #e0d6f6;border-radius:6px;padding:3px}
.ss-key svg{width:30px;height:30px;display:block;margin:0 auto}
.ss-feast{background:linear-gradient(#d9a86a,#a87a42);border-radius:16px;padding:16px;display:flex;flex-wrap:wrap;gap:6px;justify-content:center;font-size:2rem;box-shadow:inset 0 -12px 0 rgba(0,0,0,.18)}
.ss-feast span{display:inline-block;animation:ssbob 2.6s ease-in-out infinite}
.ss-bells{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px;max-width:420px}
.ss-bell{aspect-ratio:.8;border-radius:50% 50% 46% 46%/58% 58% 42% 42%;border:3px solid rgba(0,0,0,.25);font-size:2rem;cursor:pointer;transition:transform .1s,filter .1s,box-shadow .1s;filter:brightness(.7)}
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
.ss-modes button{text-align:left;font:inherit;color:#f6f2ff;background:#3b2d5c;border:2px solid #5a4a85;border-radius:14px;padding:12px;cursor:pointer;transition:border-color .15s,transform .15s}
.ss-modes button:hover,.ss-modes button:focus{border-color:#ffd76a;transform:translateY(-2px)}
.ss-modes strong{display:block;color:#ffe59a;font-size:1.05rem}
.ss-modes small{display:block;color:#d6ccf0;margin-top:4px}
.ss-badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ss-badge{display:flex;gap:8px;align-items:center;background:#3b2d5c;border:1px solid #5a4a85;border-radius:12px;padding:6px 10px;font-size:.82rem;max-width:240px}
.ss-badge i{font-style:normal;font-size:1.4rem}
.ss-badge.locked{opacity:.38;filter:grayscale(1)}
.ss-badge.new{border-color:#ffe59a;animation:sspop .8s ease}
.ss-tabs{display:flex;gap:6px;margin:6px 0 4px}
.ss-tabs button{font:600 .85rem var(--sans);border:1px solid #5a4a85;background:transparent;color:#f6f2ff;border-radius:999px;padding:5px 12px;cursor:pointer}
.ss-tabs button[aria-pressed=true]{background:#ffd76a;color:#2a1f45;border-color:#ffd76a}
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
.ss-snow ellipse{animation:espetal linear infinite}
.es-flag{transform-box:fill-box;transform-origin:50% 0;animation:esflag 2.2s ease-in-out infinite alternate}
.es-wl{transform-box:fill-box;transform-origin:100% 60%;animation:eswing .25s ease-in-out infinite alternate}
.es-wr{transform-box:fill-box;transform-origin:0 60%;animation:eswing .25s ease-in-out infinite alternate}
.es-sun{animation:essun 6s ease-in-out infinite alternate}
.es-cuckoo{animation:escuckoo 5s ease-in-out infinite}
.es-sparkle{animation:vstwinkle 1.4s ease-in-out infinite alternate}
.vs-notes text{animation:vsnote 2.4s ease-in-out infinite}
.es-zzz{animation:vszzz 3s ease-in-out infinite}
.es-lid{transform-box:fill-box;transform-origin:20% 100%;animation:eslid 1.2s cubic-bezier(.3,1.3,.6,1) both}
@keyframes espetal{from{transform:translate(0,-20px) rotate(0)}to{transform:translate(-26px,150px) rotate(260deg)}}
@keyframes esflag{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
@keyframes eswing{from{transform:scaleX(1)}to{transform:scaleX(.25)}}
@keyframes essun{from{transform:translateY(4px)}to{transform:translateY(-4px)}}
@keyframes escuckoo{0%,80%,100%{transform:translateY(0)}85%,95%{transform:translateY(-5px)}}
@keyframes vstwinkle{from{opacity:.3}to{opacity:1}}
@keyframes vsnote{0%,100%{transform:translateY(0);opacity:.6}50%{transform:translateY(-12px);opacity:1}}
@keyframes vszzz{0%,100%{transform:translateY(0);opacity:.3}50%{transform:translateY(-6px);opacity:.9}}
@keyframes eslid{from{transform:rotate(0) translate(0,0)}to{transform:rotate(-38deg) translate(-30px,-40px)}}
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
#ss-scrooge.scared .es-zzz{display:none}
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
<section class="ss" id="ss" aria-label="The Golden Egg online game">
<div class="ss-bar"><strong style="font-family:var(--serif,Georgia,serif);color:#ffe59a">🥚 The Golden Egg</strong>
<span><span class="ss-chip" id="ss-timer" hidden>⏱ <span id="ss-clock">00:00</span></span>
<button class="ss-btn ghost small" id="ss-hint" hidden>💡 Hint</button>
<button class="ss-btn ghost small" id="ss-mute" aria-pressed="false">🔔 Sound on</button>
<button class="ss-btn small" id="ss-fs">⛶ Full screen</button></span></div>
<div class="ss-stage"><div class="ss-scene" id="ss-scene"></div>
<div class="ss-side"><div id="ss-start" class="ss-start"></div>
<div id="ss-play" hidden>
<div class="ss-say" aria-live="polite"><div class="who" id="ss-who"></div><div class="txt" id="ss-txt"></div></div>
<div id="ss-puz"></div>
<div class="ss-ledger" id="ss-ledger" aria-label="Numbers your visitors gave you"></div>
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
var URLP='christmasescaperoom.co.uk/easter/golden-egg/';
function ld(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}
function sv(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var ST=ld('es-stats',{plays:0,wins:{},best:{},badges:[],days:{}});ST.days=ST.days||{};ST.badges=ST.badges||[];ST.best=ST.best||{};ST.wins=ST.wins||{};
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
var NOTES=[587,698,880,1047];
function setMute(m){muted=m;sv('ss-mute',m);var b=$('ss-mute');b.textContent=m?'🔕 Sound off':'🔔 Sound on';b.setAttribute('aria-pressed',m?'true':'false')}
$('ss-mute').onclick=function(){setMute(!muted)};setMute(muted);
// ---------- scene ----------
function flame(x,y,s,cls,col){return '<path class="ss-flame '+(cls||'')+'" d="M'+x+' '+y+' c'+(-7*s)+' '+(-6*s)+' '+(-7*s)+' '+(-15*s)+' 0 '+(-24*s)+' c'+(7*s)+' '+(9*s)+' '+(7*s)+' '+(18*s)+' 0 '+(24*s)+'z" fill="'+(col||'#ffcc4d')+'"/>'}
function L(a){return a.join('')}
function P(pts,fill,ex){return '<polygon points="'+pts+'" fill="'+fill+'" '+(ex||'')+'/>'}
function lerp(a,b,t){return a+(b-a)*t}
var VX=400,VY=170;
function egg(cx,cy,rx,ry){return 'M'+cx+' '+(cy-ry)+' C'+(cx+rx*1.05)+' '+(cy-ry)+' '+(cx+rx*1.1)+' '+(cy+ry*.95)+' '+cx+' '+(cy+ry)+' C'+(cx-rx*1.1)+' '+(cy+ry*.95)+' '+(cx-rx*1.05)+' '+(cy-ry)+' '+cx+' '+(cy-ry)+'Z'}
var EGGC=['#ffd76a','#b7f0c8','#c9b6ff','#ffb3c6','#9ad9ff','#ffc48a'];
function deco(cx,cy,rx,ry,k){var c=EGGC[k%6],c2=EGGC[(k+2)%6],s='<path d="'+egg(cx,cy,rx,ry)+'" fill="'+c+'" stroke="#000" stroke-opacity=".15" stroke-width=".8"/>';
 if(k%3===0)s+='<path d="M'+(cx-rx*.95)+' '+cy+' q'+(rx*.48)+' '+(-ry*.25)+' '+(rx*.95)+' 0 t'+(rx*.95)+' 0" stroke="'+c2+'" stroke-width="'+(ry*.18)+'" fill="none"/>';
 else if(k%3===1)s+=L([[-.4,-.35],[.35,-.2],[-.2,.25],[.4,.35],[0,-.05]].map(function(d){return '<circle cx="'+(cx+d[0]*rx).toFixed(1)+'" cy="'+(cy+d[1]*ry).toFixed(1)+'" r="'+(rx*.14).toFixed(1)+'" fill="'+c2+'"/>'}));
 else s+='<path d="M'+(cx-rx*.98)+' '+(cy-ry*.15)+' h'+(rx*1.96)+' M'+(cx-rx*.98)+' '+(cy+ry*.2)+' h'+(rx*1.96)+'" stroke="'+c2+'" stroke-width="'+(ry*.12)+'"/>';
 return s+'<ellipse cx="'+(cx-rx*.35)+'" cy="'+(cy-ry*.45)+'" rx="'+(rx*.22)+'" ry="'+(ry*.14)+'" fill="#fff" opacity=".55"/>'}
function tulip(x,y,c){return '<path d="M'+x+' '+y+' v22" stroke="#3a9a4a" stroke-width="2"/><path d="M'+(x-6)+' '+y+' q0 -12 6 -12 q6 0 6 12 q-3 -4 -6 0 q-3 -4 -6 0z" fill="'+c+'"/>'}
function butterfly(id,path,dur,c){return '<g><g class="es-fly"><path d="M0 0 q-10 -12 -14 -2 q-2 8 14 2z" fill="'+c+'" class="es-wl"/><path d="M0 0 q10 -12 14 -2 q2 8 -14 2z" fill="'+c+'" class="es-wr"/><path d="M0 0 q-8 10 -10 4 q0 -6 10 -4z M0 0 q8 10 10 4 q0 -6 -10 -4z" fill="'+c+'" opacity=".8"/><line x1="0" y1="-5" x2="0" y2="5" stroke="#2a1f45" stroke-width="2"/></g><animateMotion dur="'+dur+'s" repeatCount="indefinite" rotate="auto" path="'+path+'"/></g>'}
function scene(){
 var i,petals='',bunting='',shelf='',boards='',stones='';
 for(i=0;i<24;i++){var x=478+((i*37)%130),d=(5+(i%5)*1.4).toFixed(1),dl=(-(i*0.8)%7).toFixed(1);petals+='<ellipse cx="'+x+'" cy="'+(56+(i*13)%30)+'" rx="'+(2+(i%3)*.6)+'" ry="'+(1.3+(i%2)*.5)+'" fill="'+['#fff','#ffd6e8','#ffe9f2'][i%3]+'" style="animation-duration:'+d+'s;animation-delay:'+dl+'s"/>'}
 for(i=0;i<22;i++){var bx=112+i*26.6,by=16+Math.sin(i*Math.PI/5.5)*8+12;bunting+='<path d="M'+bx.toFixed(1)+' '+by.toFixed(1)+' l13 0 l-6.5 16z" fill="'+EGGC[i%6]+'" class="es-flag" style="animation-delay:-'+((i*0.31)%2).toFixed(2)+'s"/>'}
 for(i=-8;i<=16;i++){var xf=-160+i*60;var xb=VX+(xf-VX)*(130/250);boards+='<line x1="'+xb.toFixed(1)+'" y1="300" x2="'+xf+'" y2="420" stroke="#4a2e18" stroke-width="1.4" opacity=".6"/>'}
 for(i=0;i<40;i++){stones+='<ellipse cx="'+(120+(i*53)%570)+'" cy="'+(24+(i*37)%200)+'" rx="'+(10+(i%4)*3)+'" ry="'+(6+(i%3)*2)+'" fill="#000" opacity=".06"/>'}
 var bc=function(x){var t=(100-x)/78;return {top:lerp(64,28,t),bot:lerp(296,335,t)}};
 for(var sh=0;sh<5;sh++){for(var b=0;b<4;b++){var x1=93-b*19,A=bc(x1),f2=(sh+1)/5-.03,yb=lerp(A.top,A.bot,f2),sz=lerp(1,1.25,(100-x1)/78);
   shelf+=deco(x1-6,yb-9*sz,6*sz,8.5*sz,b+sh*2)}
  var S=bc(100),Nn=bc(22),fy=(sh+1)/5;shelf+='<line x1="100" y1="'+lerp(S.top,S.bot,fy).toFixed(1)+'" x2="22" y2="'+lerp(Nn.top,Nn.bot,fy).toFixed(1)+'" stroke="#c89a62" stroke-width="3"/>'}
 return '<svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The Easter Bunny’s cosy burrow at sunrise, with painted eggs, a round window onto a spring meadow, butterflies, a sleeping hedgehog and a giant Golden Egg" id="ss-svg">'+
 '<defs>'+
  '<linearGradient id="es-wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b98a5a"/><stop offset=".45" stop-color="#a0724a"/><stop offset="1" stop-color="#7a5236"/></linearGradient>'+
  '<linearGradient id="ss-wallv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2210" stop-opacity=".5"/><stop offset=".35" stop-color="#3a2210" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="es-lwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a3a22"/><stop offset="1" stop-color="#a0724a"/></linearGradient>'+
  '<linearGradient id="es-rwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a603e"/><stop offset="1" stop-color="#4a2e18"/></linearGradient>'+
  '<linearGradient id="es-panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d6b4"/><stop offset="1" stop-color="#c8a878"/></linearGradient>'+
  '<linearGradient id="es-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a32"/><stop offset=".4" stop-color="#b07a46"/><stop offset="1" stop-color="#6a4224"/></linearGradient>'+
  '<linearGradient id="ss-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb3c6"/><stop offset=".55" stop-color="#ffd9a0"/><stop offset="1" stop-color="#fff2c4"/></linearGradient>'+
  '<radialGradient id="es-sun" cx="50%" cy="50%" r="50%"><stop offset=".35" stop-color="#fff6c4"/><stop offset=".6" stop-color="#ffe08a" stop-opacity=".7"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2b0" stop-opacity=".32"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></linearGradient>'+
  '<pattern id="es-gingham" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#fff"/><rect width="6" height="12" fill="#b7e4c7" opacity=".8"/><rect width="12" height="6" fill="#b7e4c7" opacity=".8"/></pattern>'+
  '<linearGradient id="ss-fo" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a14"/><stop offset="1" stop-color="#ff9a2a" stop-opacity=".2"/></linearGradient>'+
  '<radialGradient id="es-warm" cx="72%" cy="25%" r="70%"><stop offset="0" stop-color="#fff2b0" stop-opacity=".35"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-cglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd27a" stop-opacity=".45"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-case" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6a4224"/><stop offset=".3" stop-color="#b07a46"/><stop offset=".6" stop-color="#8a5a32"/><stop offset="1" stop-color="#5a3a22"/></linearGradient>'+
  '<linearGradient id="ss-caseside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a2e18"/><stop offset="1" stop-color="#2e1a0c"/></linearGradient>'+
  '<linearGradient id="ss-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a8"/><stop offset=".35" stop-color="#e8c45a"/><stop offset=".7" stop-color="#b8892c"/><stop offset="1" stop-color="#6e4e14"/></linearGradient>'+
  '<radialGradient id="ss-face" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#efe0c0"/></radialGradient>'+
  '<radialGradient id="es-gold" cx="35%" cy="28%" r="80%"><stop offset="0" stop-color="#fffbe0"/><stop offset=".25" stop-color="#ffe27a"/><stop offset=".6" stop-color="#e0a82a"/><stop offset="1" stop-color="#8a5a0a"/></radialGradient>'+
  '<radialGradient id="es-goldback" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#b8802a"/><stop offset="1" stop-color="#5a3a08"/></radialGradient>'+
  '<radialGradient id="ss-dial" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#c9b6ff"/><stop offset="1" stop-color="#6a4aa8"/></radialGradient>'+
  '<linearGradient id="es-wicker" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a86a"/><stop offset="1" stop-color="#8a5a2a"/></linearGradient>'+
  '<pattern id="es-weave" width="10" height="8" patternUnits="userSpaceOnUse"><rect width="10" height="8" fill="none"/><path d="M0 4 q2.5 -4 5 0 t5 0" stroke="#7a4a1e" stroke-width="1.2" fill="none" opacity=".6"/></pattern>'+
  '<linearGradient id="es-cloth" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#e6dcf6"/></linearGradient>'+
  '<radialGradient id="es-spine" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#a07a56"/><stop offset="1" stop-color="#4a3020"/></radialGradient>'+
  '<radialGradient id="ss-shadow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2a1608" stop-opacity=".55"/><stop offset="1" stop-color="#2a1608" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-vig" cx="50%" cy="48%" r="76%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0e04" stop-opacity=".7"/></radialGradient>'+
  '<linearGradient id="ss-ao" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a1608" stop-opacity=".45"/><stop offset="1" stop-color="#2a1608" stop-opacity="0"/></linearGradient>'+
  // characters
  '<radialGradient id="es-fur" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d6d0dc"/></radialGradient>'+
  '<radialGradient id="es-hen" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#e8955a"/><stop offset="1" stop-color="#9a4a1e"/></radialGradient>'+
  '<radialGradient id="es-chick" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#fff6a8"/><stop offset="1" stop-color="#f2c21e"/></radialGradient>'+
  '<radialGradient id="es-wool" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e0dccf"/></radialGradient>'+
  '<radialGradient id="es-glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff8d6" stop-opacity=".75"/><stop offset="1" stop-color="#fff8d6" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="es-vest" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a5aa8"/><stop offset=".5" stop-color="#6a8ae0"/><stop offset="1" stop-color="#2a4088"/></linearGradient>'+
  '<clipPath id="ss-win"><circle cx="542" cy="110" r="70"/></clipPath>'+
  '<clipPath id="es-floorclip"><polygon points="108,302 692,302 800,350 800,420 0,420 0,350"/></clipPath>'+
 '</defs>'+
 '<g id="ss-bg">'+
 // back wall (earth burrow with stones)
 '<rect x="108" y="0" width="584" height="302" fill="url(#es-wall)"/>'+stones+'<rect x="108" y="0" width="584" height="302" fill="url(#ss-wallv)"/>'+
 '<rect x="108" y="226" width="584" height="76" fill="url(#es-panel)"/><rect x="108" y="222" width="584" height="6" fill="#7a5236"/>'+
 L([0,1,2,3,4,5].map(function(k){return '<rect x="'+(118+k*96)+'" y="238" width="80" height="48" rx="3" fill="none" stroke="#a88658" stroke-width="1.5"/>'}))+
 '<rect x="108" y="293" width="584" height="9" fill="#6a4224"/>'+
 // roots from ceiling
 L([[150,0,30],[260,0,44],[420,0,26],[640,0,38]].map(function(r){return '<path d="M'+r[0]+' '+r[1]+' q-6 '+(r[2]*.5)+' 4 '+r[2]+' q8 12 -2 '+(r[2]*.4)+'" stroke="#5a3a1e" stroke-width="3" fill="none" stroke-linecap="round"/>'}))+
 // left wall + egg shelves
 P('0,-60 108,0 108,302 0,350','url(#es-lwall)')+P('0,254 108,226 108,302 0,350','#c8a878')+P('0,251 108,222 108,228 0,257','#7a5236')+
 P('22,28 100,64 100,296 22,335','#6a4224','stroke="#c89a62" stroke-width="3"')+shelf+P('100,64 108,62 108,298 100,296','#4a2e18')+
 // right wall + round door
 P('692,0 800,-60 800,350 692,302','url(#es-rwall)')+P('692,226 800,250 800,350 692,302','#a88658')+P('692,222 800,247 800,253 692,228','#6a4224')+
 '<ellipse cx="740" cy="215" rx="36" ry="88" fill="#5a3a1e" transform="skewY(-12) translate(0,157)"/><ellipse cx="740" cy="215" rx="30" ry="80" fill="#4a9a6a" transform="skewY(-12) translate(0,157)"/>'+
 '<path d="M716 302 v-140 M740 302 v-150 M764 302 v-140" stroke="#3a7a52" stroke-width="2" transform="skewY(-12) translate(0,157)"/>'+
 '<circle cx="752" cy="378" r="5" fill="url(#ss-brass)"/><path d="M724 330 q16 -12 32 0" stroke="#ffd76a" stroke-width="3" fill="none"/>'+
 '<rect x="108" y="0" width="18" height="302" fill="url(#ss-ao)"/><rect x="674" y="0" width="18" height="302" fill="url(#ss-ao)" transform="rotate(180 683 151)"/>'+
 // floor boards + rug
 P('108,302 692,302 800,350 800,420 0,420 0,350','url(#es-floor)')+'<g clip-path="url(#es-floorclip)">'+boards+'</g>'+P('108,302 692,302 700,310 100,310','#2a1608','opacity=".25"')+
 '<ellipse cx="420" cy="372" rx="190" ry="34" fill="#c9b6ff" opacity=".9"/><ellipse cx="420" cy="372" rx="170" ry="28" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 6" opacity=".8"/><ellipse cx="420" cy="372" rx="120" ry="18" fill="#b7f0c8" opacity=".75"/>'+
 // bunting
 '<path d="M108 28 '+L([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21].map(function(k){return 'L'+(112+k*26.6).toFixed(1)+' '+(16+Math.sin(k*Math.PI/5.5)*8+12).toFixed(1)+' '}))+'" fill="none" stroke="#fff" stroke-width="1.2"/><g>'+bunting+'</g>'+
 // egg-painting workbench (box with side)
 P('272,170 282,176 282,300 272,302','#4a2e18')+
 '<rect x="124" y="196" width="148" height="106" fill="url(#ss-case)" stroke="#4a2e18" stroke-width="2"/><rect x="132" y="212" width="62" height="78" rx="3" fill="none" stroke="#e8c45a" stroke-width="1.2" opacity=".6"/><rect x="204" y="212" width="60" height="78" rx="3" fill="none" stroke="#e8c45a" stroke-width="1.2" opacity=".6"/>'+
 P('120,196 276,196 284,186 112,186','#d9a86a')+'<rect x="112" y="186" width="172" height="10" fill="#8a5a32"/>'+
 L([['#ff7aa2',132],['#ffd76a',150],['#7ad9a0',168],['#9a8aff',186]].map(function(p){return '<ellipse cx="'+p[1]+'" cy="186" rx="7" ry="2.5" fill="'+p[0]+'"/><rect x="'+(p[1]-7)+'" y="170" width="14" height="16" fill="#f4f0e8"/><ellipse cx="'+p[1]+'" cy="170" rx="7" ry="2.5" fill="'+p[0]+'"/><path d="M'+(p[1]+4)+' 172 v8" stroke="'+p[0]+'" stroke-width="2"/>'}))+
 '<rect x="204" y="166" width="12" height="20" rx="3" fill="#cde6f0" opacity=".8"/><path d="M207 166 l-4 -18 M211 166 l2 -20 M214 166 l7 -16" stroke="#8a5a32" stroke-width="2"/><circle cx="203" cy="147" r="2.5" fill="#ff7aa2"/><circle cx="213" cy="145" r="2.5" fill="#7ad9a0"/><circle cx="221" cy="149" r="2.5" fill="#ffd76a"/>'+
 '<path d="M240 186 l6 -10 h12 l6 10z" fill="#e8c45a"/>'+deco(252,162,10,14,4)+
 // painting above bench: framed carrot portrait
 '<rect x="150" y="62" width="96" height="78" rx="3" fill="url(#ss-brass)"/><rect x="157" y="69" width="82" height="64" fill="#e8f6ff"/><path d="M157 133 q20 -20 41 -6 q20 -16 41 6z" fill="#7ad9a0"/><circle cx="216" cy="88" r="9" fill="#ffe08a"/>'+L([[178,118,'#ff7aa2'],[196,121,'#ffd76a'],[214,117,'#c9b6ff']].map(function(t){return tulip(t[0],t[1],t[2])}))+
 // cuckoo clock (box with side)
 '<ellipse cx="333" cy="302" rx="36" ry="5" fill="#2a1608" opacity=".35"/>'+P('357,42 365,46 365,300 357,302','url(#ss-caseside)')+
 '<path d="M298 48 l33 -30 l33 30z" fill="#6a4224"/><path d="M302 48 l29 -26 l29 26" fill="none" stroke="#e8c45a" stroke-width="2"/>'+
 '<g class="es-cuckoo"><circle cx="331" cy="36" r="6" fill="url(#es-chick)"/><path d="M336 35 l5 1.5 l-5 1.5z" fill="#f28a1e"/><circle cx="333" cy="34" r="1" fill="#2a1608"/></g>'+
 '<rect x="304" y="46" width="54" height="76" rx="3" fill="url(#ss-case)" stroke="#4a2e18" stroke-width="1.5"/><rect x="310" y="122" width="42" height="146" fill="url(#ss-case)" stroke="#4a2e18" stroke-width="1.5"/><rect x="302" y="268" width="58" height="34" fill="url(#ss-case)" stroke="#4a2e18" stroke-width="1.5"/>'+
 '<path d="M306 126 q8 -6 12 2 q4 -8 12 -2" fill="#4a9a6a"/><path d="M344 126 q8 -6 12 2" fill="#4a9a6a"/>'+
 '<circle cx="330" cy="100" r="23" fill="url(#ss-brass)"/><circle cx="330" cy="100" r="19.5" fill="url(#ss-face)"/>'+
 L([0,1,2,3,4,5,6,7,8,9,10,11].map(function(k){var a=k*Math.PI/6,big=k%3===0;return '<line x1="'+(330+(big?12:15)*Math.sin(a)).toFixed(1)+'" y1="'+(100-(big?12:15)*Math.cos(a)).toFixed(1)+'" x2="'+(330+17.5*Math.sin(a)).toFixed(1)+'" y2="'+(100-17.5*Math.cos(a)).toFixed(1)+'" stroke="#4a2e18" stroke-width="'+(big?2:1)+'"/>'}))+
 '<line id="ss-hh" x1="330" y1="100" x2="330" y2="89" stroke="#2a1608" stroke-width="3" stroke-linecap="round" style="transform:rotate(135deg)"/>'+
 '<line id="ss-mh" x1="330" y1="100" x2="330" y2="84" stroke="#2a1608" stroke-width="1.8" stroke-linecap="round" style="transform:rotate(270deg)"/><circle cx="330" cy="100" r="2.4" fill="#6e4e14"/>'+
 '<rect x="317" y="134" width="26" height="118" rx="12" fill="#3a2414"/><g id="ss-pend"><line x1="330" y1="128" x2="330" y2="222" stroke="url(#ss-brass)" stroke-width="2"/><path d="M324 222 q6 -4 12 0 l-6 24z" fill="#f28a1e"/><path d="M327 222 l-3 -7 M330 221 v-8 M333 222 l3 -7" stroke="#3a9a4a" stroke-width="2"/></g>'+
 '<rect x="317" y="134" width="26" height="118" rx="12" fill="#fff" opacity=".07"/>'+
 // round window with sunrise meadow
 '<circle cx="542" cy="110" r="80" fill="#5a3a1e"/><circle cx="542" cy="110" r="74" fill="#8a5a32"/>'+
 '<circle cx="542" cy="110" r="70" fill="url(#ss-sky)"/><g clip-path="url(#ss-win)">'+
 '<circle cx="572" cy="118" r="34" fill="url(#es-sun)" class="es-sun"/><circle cx="572" cy="118" r="13" fill="#fff6c4" class="es-sun"/>'+
 '<path d="M472 140 q40 -26 80 -6 q40 -24 80 2 V190 H472z" fill="#8fd18a"/><path d="M472 156 q50 -22 100 0 q30 -10 60 -4 V190 H472z" fill="#6ab86a"/>'+
 '<path d="M500 150 v-40" stroke="#6a4224" stroke-width="5"/><circle cx="492" cy="104" r="16" fill="#ffd6e8"/><circle cx="510" cy="100" r="14" fill="#ffc1da"/><circle cx="500" cy="90" r="13" fill="#ffe9f2"/>'+
 L([[540,170,'#ff7aa2'],[556,174,'#ffd76a'],[572,168,'#c9b6ff'],[588,176,'#ff7aa2']].map(function(t){return tulip(t[0],t[1],t[2])}))+
 '<g class="ss-snow">'+petals+'</g></g>'+
 '<line x1="542" y1="40" x2="542" y2="180" stroke="#5a3a1e" stroke-width="5"/><line x1="472" y1="110" x2="612" y2="110" stroke="#5a3a1e" stroke-width="5"/><circle cx="542" cy="110" r="70" fill="none" stroke="#3a2414" stroke-width="3"/>'+
 P('470,186 614,186 622,196 462,196','#d9a86a')+'<rect x="462" y="196" width="160" height="5" fill="#8a5a32"/>'+
 L([[478,186],[506,186],[580,186],[606,186]].map(function(p,k){return '<rect x="'+(p[0]-6)+'" y="'+(p[1]-12)+'" width="12" height="12" rx="2" fill="#c06a3a"/>'+tulip(p[0],p[1]-28,EGGC[k+1])}))+
 // gingham curtains
 '<rect x="446" y="14" width="192" height="8" rx="3" fill="url(#ss-brass)"/>'+
 '<path d="M450 20 q8 60 -4 130 q4 22 12 34 q12 2 18 -8 q-14 -56 -6 -156z" fill="url(#es-gingham)" stroke="#9ad0b0" stroke-width="1"/><path d="M634 20 q-8 60 4 130 q-4 22 -12 34 q-12 2 -18 -8 q14 -56 6 -156z" fill="url(#es-gingham)" stroke="#9ad0b0" stroke-width="1"/>'+
 '<path d="M452 140 q10 6 20 0" stroke="#ff7aa2" stroke-width="3" fill="none"/><path d="M612 140 q10 6 20 0" stroke="#ff7aa2" stroke-width="3" fill="none"/>'+
 P('478,196 610,196 724,420 380,420','url(#ss-beam)')+'<g class="ss-dust"></g>'+
 '<rect width="800" height="420" fill="url(#es-warm)" id="ss-glow"/>'+
 '</g>'+
 '<g id="ss-ghostwrap"><g id="ss-ghost"></g></g>'+
 // ===== mid: table with candle, egg cups and teapot =====
 '<g id="ss-mid">'+
 '<ellipse cx="440" cy="406" rx="70" ry="9" fill="url(#ss-shadow)"/>'+
 '<path d="M436 372 v30 M420 404 h40" stroke="#6a4224" stroke-width="6" stroke-linecap="round"/>'+
 '<ellipse cx="440" cy="370" rx="66" ry="10" fill="#c8b8e0"/><path d="M374 366 q66 26 132 0 v6 q-66 26 -132 0z" fill="#ddd0f0"/><ellipse cx="440" cy="364" rx="66" ry="13" fill="url(#es-cloth)"/><path d="M374 364 q66 30 132 0" fill="none" stroke="#b7e4c7" stroke-width="3" stroke-dasharray="5 4"/>'+
 // egg cups
 L([[396,0],[412,3]].map(function(e){return '<path d="M'+(e[0]-6)+' 362 h12 l-2 -8 h-8z" fill="#ffd76a"/>'+deco(e[0],348,6,8.5,e[1])}))+
 // teapot
 '<ellipse cx="484" cy="352" rx="14" ry="11" fill="#9ad9ff"/><path d="M470 350 q-10 -2 -12 -8" stroke="#9ad9ff" stroke-width="4" fill="none"/><path d="M498 346 q8 0 8 10" stroke="#9ad9ff" stroke-width="3" fill="none"/><ellipse cx="484" cy="341" rx="8" ry="3" fill="#7ac0ea"/><circle cx="484" cy="337" r="2.5" fill="#ffd76a"/><circle cx="480" cy="352" r="3" fill="#fff" opacity=".7"/>'+
 '<g id="ss-candle"><circle cx="440" cy="300" r="80" fill="url(#ss-cglow)" id="ss-chalo"/><ellipse cx="440" cy="363" rx="12" ry="3" fill="url(#ss-brass)"/><path d="M430 362 q10 -8 20 0z" fill="url(#ss-brass)"/>'+
 '<rect id="ss-wax" x="433" y="312" width="14" height="50" rx="2" fill="#fff6c4"/><rect x="433" y="312" width="5" height="50" fill="#fff" opacity=".35"/><path d="M436 318 q-2 8 0 12" stroke="#f2dca0" stroke-width="2" fill="none"/>'+
 '<g id="ss-cflame">'+flame(440,310,1.05,'','url(#ss-fo)')+flame(440,310,.55,'b','#fff3b8')+'<line x1="440" y1="311" x2="440" y2="306" stroke="#222" stroke-width="1"/></g></g>'+
 '</g>'+
 // ===== foreground: baskets, hedgehog, Golden Egg =====
 '<g id="ss-fg">'+
 '<ellipse cx="170" cy="414" rx="150" ry="12" fill="url(#ss-shadow)"/>'+
 // wicker baskets (3D)
 L([[138,396,46],[230,404,34]].map(function(b,k){var x=b[0],y=b[1],w=b[2],s='';
  s+='<path d="M'+(x-w)+' '+(y-40)+' a'+w+' '+(w*.28)+' 0 0 0 '+(2*w)+' 0" fill="none" stroke="#8a5a2a" stroke-width="4"/>';
  s+='<path d="M'+(x-w)+' '+(y-40)+' q'+w+' -'+(w*1.7)+' '+(2*w)+' 0" fill="none" stroke="#a87a42" stroke-width="5"/>';
  s+='<path d="M'+(x-w)+' '+(y-40)+' L'+(x-w*.78)+' '+y+' A'+(w*.78)+' '+(w*.2)+' 0 0 0 '+(x+w*.78)+' '+y+' L'+(x+w)+' '+(y-40)+'z" fill="url(#es-wicker)"/>';
  s+='<path d="M'+(x-w)+' '+(y-40)+' L'+(x-w*.78)+' '+y+' A'+(w*.78)+' '+(w*.2)+' 0 0 0 '+(x+w*.78)+' '+y+' L'+(x+w)+' '+(y-40)+'z" fill="url(#es-weave)"/>';
  s+='<ellipse cx="'+x+'" cy="'+(y-40)+'" rx="'+w+'" ry="'+(w*.28)+'" fill="#7ad9a0"/>';
  s+=L([[-.55,-.1],[-.18,-.25],[.2,-.18],[.55,-.05],[0,.05],[-.36,.08],[.38,.1]].map(function(d,j){return deco(+(x+d[0]*w).toFixed(1),+(y-46+d[1]*w).toFixed(1),w*.16,w*.22,j+k*3)}));
  s+='<path d="M'+(x-w*.9)+' '+(y-40)+' l4 -8 l3 7 l4 -9 l3 8 M'+(x+w*.5)+' '+(y-40)+' l3 -8 l3 7 l4 -9" stroke="#4aa86a" stroke-width="2" fill="none"/>';
  return s}))+
 // sleeping hedgehog
 '<g id="ss-scrooge"><ellipse cx="300" cy="404" rx="34" ry="7" fill="#2a1608" opacity=".25"/>'+
 '<path d="M270 400 q-4 -26 26 -32 q30 -2 38 24 q2 10 -6 10z" fill="url(#es-spine)"/>'+
 L([0,1,2,3,4,5,6,7,8].map(function(k){var a=Math.PI*(1.05+k*.1),cx=300+28*Math.cos(a),cy=396+26*Math.sin(a);return '<path d="M'+cx.toFixed(1)+' '+cy.toFixed(1)+' l'+(6*Math.cos(a)).toFixed(1)+' '+(6*Math.sin(a)).toFixed(1)+'" stroke="#3a2414" stroke-width="2"/>'}))+
 '<path d="M322 384 q18 2 20 14 q-10 4 -22 2z" fill="#e8c8a0"/><circle cx="342" cy="396" r="2.6" fill="#2a1608"/><path d="M328 389 q3 2 6 0" stroke="#2a1608" stroke-width="1.2" fill="none"/><circle cx="326" cy="394" r="2.5" fill="#ff9ab4" opacity=".6"/>'+
 '<text x="336" y="372" font-size="10" fill="#fff" opacity=".8" class="es-zzz">z z</text></g>'+
 // the Golden Egg vault (3D: back egg + front egg)
 '<ellipse cx="664" cy="406" rx="76" ry="11" fill="url(#ss-shadow)"/>'+
 '<g id="ss-safeimg"><path d="'+egg(652,338,50,66)+'" fill="url(#es-goldback)"/>'+
  '<path d="'+egg(664,340,50,66)+'" fill="url(#es-gold)" stroke="#8a5a0a" stroke-width="1.5"/>'+
  '<path d="M616 322 q48 16 96 0 v14 q-48 16 -96 0z" fill="#c9b6ff" opacity=".95"/><path d="M616 322 q48 16 96 0" stroke="#fff" stroke-width="1.2" fill="none" opacity=".8"/>'+
  L([0,1,2,3,4,5].map(function(k){return '<circle cx="'+(626+k*15)+'" cy="'+(331+Math.sin((k-2.5)*.6)*2).toFixed(1)+'" r="2.2" fill="#ffd76a"/>'}))+
  '<path d="M636 296 q14 -22 30 -18" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none" opacity=".55"/>'+
  '<circle cx="664" cy="360" r="17" fill="#6e4e14"/><circle cx="664" cy="360" r="14" fill="url(#ss-dial)"/>'+
  L([0,1,2,3,4,5,6,7,8,9].map(function(k){var a=k*Math.PI/5;return '<line x1="'+(664+9*Math.sin(a)).toFixed(1)+'" y1="'+(360-9*Math.cos(a)).toFixed(1)+'" x2="'+(664+13*Math.sin(a)).toFixed(1)+'" y2="'+(360-13*Math.cos(a)).toFixed(1)+'" stroke="#3a2a6a" stroke-width="1"/>'}))+
  '<circle cx="664" cy="360" r="4" fill="#ffd76a"/><path d="M664 342 l-3 -5 h6z" fill="#fff"/>'+
  '<g class="es-sparkle"><path d="M700 290 l2 6 l6 2 l-6 2 l-2 6 l-2 -6 l-6 -2 l6 -2z" fill="#fff"/><path d="M628 372 l1.5 4 l4 1.5 l-4 1.5 l-1.5 4 l-1.5 -4 l-4 -1.5 l4 -1.5z" fill="#fff"/></g>'+
 '</g>'+
 // butterflies
 butterfly('b1','M480 120 C 560 40, 700 120, 620 220 S 420 260, 360 160 S 420 60, 480 120',14,'#ff9ab4')+
 butterfly('b2','M240 120 C 180 60, 120 180, 220 220 S 360 180, 300 110 S 260 90, 240 120',11,'#9ad9ff')+
 '</g>'+
 '<rect width="800" height="420" fill="url(#ss-vig)" pointer-events="none"/>'+
 '</svg>'}
var GHOST_SVG={
 marley:'<g class="float"><circle cx="400" cy="200" r="150" fill="url(#es-glow)"/>'+
  // Barnaby Bunny
  '<path d="M384 112 q-22 -70 -4 -84 q18 6 16 84z" fill="url(#es-fur)"/><path d="M384 108 q-14 -54 -2 -66 q10 6 10 66z" fill="#ffc1d4"/>'+
  '<path d="M416 112 q22 -70 4 -84 q-18 6 -16 84z" fill="url(#es-fur)"/><path d="M416 108 q14 -54 2 -66 q-10 6 -10 66z" fill="#ffc1d4"/>'+
  '<ellipse cx="400" cy="250" rx="44" ry="70" fill="url(#es-fur)"/><path d="M368 200 h64 l6 70 h-76z" fill="url(#es-vest)"/><path d="M400 200 v70" stroke="#1e3a7a" stroke-width="1.5"/><circle cx="406" cy="222" r="2.5" fill="#ffd76a"/><circle cx="406" cy="240" r="2.5" fill="#ffd76a"/>'+
  '<path d="M388 196 l12 8 l12 -8 l-2 12 l-10 -4 l-10 4z" fill="#ff7aa2"/>'+
  '<circle cx="400" cy="150" r="36" fill="url(#es-fur)"/><ellipse cx="386" cy="146" rx="5" ry="6.5" fill="#2a1f45"/><ellipse cx="414" cy="146" rx="5" ry="6.5" fill="#2a1f45"/><circle cx="388" cy="144" r="1.8" fill="#fff"/><circle cx="416" cy="144" r="1.8" fill="#fff"/>'+
  '<path d="M396 160 h8 l-4 5z" fill="#ff7aa2"/><path d="M400 165 v5 q-6 6 -10 2 M400 170 q6 6 10 2" stroke="#8a6a7a" stroke-width="1.6" fill="none"/><rect x="396" y="172" width="8" height="7" rx="1" fill="#fff" stroke="#ddd"/>'+
  '<path d="M384 164 l-24 -4 M384 168 l-24 4 M416 164 l24 -4 M416 168 l24 4" stroke="#bbb" stroke-width="1"/><circle cx="378" cy="162" r="6" fill="#ffc1d4" opacity=".6"/><circle cx="422" cy="162" r="6" fill="#ffc1d4" opacity=".6"/>'+
  '<ellipse cx="380" cy="320" rx="18" ry="8" fill="url(#es-fur)"/><ellipse cx="420" cy="320" rx="18" ry="8" fill="url(#es-fur)"/>'+
  '<path d="M440 226 q30 6 40 28" stroke="url(#es-fur)" stroke-width="14" stroke-linecap="round" fill="none"/>'+
  '<path d="M462 256 a24 14 0 0 0 48 0" fill="url(#es-wicker)"/><path d="M462 256 q24 -36 48 0" stroke="#a87a42" stroke-width="3" fill="none"/>'+deco(476,250,6,8,0)+deco(492,248,6,8,4)+'</g>',
 past:'<g class="float"><circle cx="400" cy="210" r="140" fill="url(#es-glow)"/>'+
  // Henrietta Hen
  '<path d="M340 250 q-6 -70 60 -76 q64 4 64 76 q-4 60 -62 62 q-58 -2 -62 -62z" fill="url(#es-hen)"/><path d="M350 230 q-30 -30 -26 -60 q24 10 40 40z" fill="#8a3a12"/><path d="M358 236 q-26 -18 -32 -44 q20 6 36 30z" fill="#b8642a"/>'+
  '<path d="M380 250 q30 30 64 -6 q-10 40 -34 44 q-24 0 -30 -38z" fill="#c8743a"/>'+
  '<path d="M362 236 h76 l4 46 q-42 18 -84 0z" fill="#fff" opacity=".92"/><path d="M362 236 q38 10 76 0" stroke="#ff9ab4" stroke-width="3" fill="none"/>'+
  '<circle cx="410" cy="150" r="30" fill="url(#es-hen)"/><path d="M398 122 q4 -16 10 -4 q6 -14 10 2 q6 -10 8 6 z" fill="#e0233c"/>'+
  '<path d="M436 150 l16 6 l-16 6z" fill="#f2a21e"/><path d="M438 166 q4 12 -2 18 q-6 -4 -4 -16z" fill="#e0233c"/>'+
  '<circle cx="420" cy="146" r="4" fill="#2a1608"/><circle cx="421" cy="145" r="1.4" fill="#fff"/><circle cx="414" cy="160" r="5" fill="#ff9ab4" opacity=".5"/>'+
  '<path d="M388 310 v18 l-8 6 M388 328 l8 6 M412 310 v18 l-8 6 M412 328 l8 6" stroke="#f2a21e" stroke-width="4" stroke-linecap="round" fill="none"/>'+
  '<g><path d="'+egg(470,232,13,18)+'" fill="#fffaf0" stroke="#e0d0b0"/></g></g>',
 present:'<g class="float"><circle cx="400" cy="220" r="140" fill="url(#es-glow)"/>'+
  // Pip the Chick
  '<ellipse cx="400" cy="240" rx="62" ry="68" fill="url(#es-chick)"/>'+L([[352,214],[448,214],[358,268],[442,268]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="10" fill="#fff2a0" opacity=".7"/>'}))+
  '<path d="M342 236 q-26 -4 -30 22 q14 -6 32 -2z" fill="#f2c21e"/><path d="M458 236 q26 -4 30 22 q-14 -6 -32 -2z" fill="#f2c21e"/>'+
  '<ellipse cx="380" cy="222" rx="7" ry="9" fill="#2a1608"/><ellipse cx="420" cy="222" rx="7" ry="9" fill="#2a1608"/><circle cx="382" cy="219" r="2.6" fill="#fff"/><circle cx="422" cy="219" r="2.6" fill="#fff"/>'+
  '<path d="M390 236 l10 -4 l10 4 l-10 8z" fill="#f28a1e"/><circle cx="368" cy="240" r="7" fill="#ff9ab4" opacity=".55"/><circle cx="432" cy="240" r="7" fill="#ff9ab4" opacity=".55"/>'+
  '<path d="M346 188 q54 -50 108 0 l-10 -10 l-10 10 l-10 -12 l-10 12 l-10 -12 l-10 12 l-10 -12 l-10 12 l-10 -10 z" fill="#fffaf0" stroke="#e0d0b0"/>'+
  '<path d="M384 306 v14 l-7 6 M384 320 l7 6 M416 306 v14 l-7 6 M416 320 l7 6" stroke="#f28a1e" stroke-width="4" stroke-linecap="round" fill="none"/></g>',
 future:'<g class="float"><circle cx="400" cy="220" r="140" fill="url(#es-glow)"/>'+
  // Lottie the Lamb
  '<path d="M372 300 v34 M392 306 v30 M410 306 v30 M430 300 v34" stroke="#2a2430" stroke-width="8" stroke-linecap="round"/>'+
  L([[360,240],[380,214],[410,208],[438,222],[452,250],[440,280],[410,294],[378,292],[352,270],[400,250],[372,252],[426,256]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="26" fill="url(#es-wool)"/>'}))+
  '<ellipse cx="400" cy="168" rx="26" ry="30" fill="#2a2430"/>'+L([[384,140],[400,134],[416,140]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="12" fill="url(#es-wool)"/>'}))+
  '<path d="M374 160 q-20 -2 -24 10 q14 4 26 -2z M426 160 q20 -2 24 10 q-14 4 -26 -2z" fill="#2a2430"/><path d="M374 162 q-14 0 -18 8 q10 2 18 -2z" fill="#ff9ab4" opacity=".7"/>'+
  '<ellipse cx="390" cy="166" rx="5" ry="6" fill="#fff"/><ellipse cx="410" cy="166" rx="5" ry="6" fill="#fff"/><circle cx="391" cy="167" r="3" fill="#1a1420"/><circle cx="411" cy="167" r="3" fill="#1a1420"/>'+
  '<path d="M394 184 q6 5 12 0" stroke="#ff9ab4" stroke-width="2" fill="none"/>'+
  '<path d="M378 196 q22 12 44 0" stroke="#ff7aa2" stroke-width="6" fill="none"/><path d="M394 204 h12 l2 12 h-16z" fill="url(#ss-brass)"/><circle cx="400" cy="218" r="2.5" fill="#6e4e14"/>'+
  '<g class="vs-notes"><text x="460" y="170" font-size="22" fill="#fff">♪</text><text x="486" y="140" font-size="18" fill="#fff6c4">♫</text><text x="316" y="160" font-size="20" fill="#fff">♪</text></g></g>'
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
var DIFF={easy:{name:'Little Chick',sub:'Ages 6+ · gentle',target:6},normal:{name:'Busy Bunny',sub:'Ages 10+ · the classic',target:10},hard:{name:'Golden Hare',sub:'Teens & adults · the candle burns out in 20 minutes',target:15}};
var G=null,tick=null;
function gen(seed,diff){var r=rng(seed),g={diff:diff,hints:0,wrong:0,simonMiss:0,ch:0,got:[]};
 g.caesar={word:pick(r,['CARROT','BONNET','BLOSSOM','SPRING','DAFFODIL','BASKET','CHOCOLATE','MEADOW','PICNIC','RIBBON']),shift:diff==='easy'?ri(r,1,2):diff==='normal'?ri(r,2,4):ri(r,4,8)};
 g.caesar.enc=g.caesar.word.split('').map(function(c){return String.fromCharCode((c.charCodeAt(0)-65+g.caesar.shift)%26+65)}).join('');
 g.pig={word:pick(r,diff==='hard'?['DAFFODILS','BLOSSOMS','SIMNELCAKE','BUTTERFLY','HOTCROSSBUN']:diff==='easy'?['EGGS','NEST','HOPS','LAMB','CHICK']:['SPRING','BONNET','TULIPS','HATCHED','PUDDLE'])};
 var f={goose:ri(r,1,3),pudding:ri(r,2,4),candle:ri(r,2,5),orange:ri(r,2,6)};g.feast=f;
 var Q=diff==='easy'?[['How many eggs and tulips are in the basket altogether?',f.pudding+f.orange],['How many carrots and chicks are there altogether?',f.candle+f.goose]]
  :diff==='normal'?[['Multiply the carrots by the eggs, then add the chicks.',f.candle*f.pudding+f.goose],['Multiply the tulips by the chicks, then add the carrots.',f.orange*f.goose+f.candle]]
  :[['Add the tulips and carrots, multiply by the eggs, then take away the chicks.',(f.orange+f.candle)*f.pudding-f.goose],['Multiply the chicks by the eggs by the carrots, then add the tulips.',f.goose*f.pudding*f.candle+f.orange]];
 g.q=pick(r,Q);
 var n=diff==='easy'?4:diff==='normal'?5:7;g.seq=[];for(var i=0;i<n;i++)g.seq.push(ri(r,0,3));
 var ds=[1,2,3,4,5,6,7,8,9];g.d=[];while(g.d.length<4){var k=ri(r,0,ds.length-1);g.d.push(ds.splice(k,1)[0])}
 g.code=g.d.join('');return g}
var CH=[
 {id:'marley',who:'Barnaby the Easter Bunny',hour:5,say:function(){return 'Morning! I painted a secret word on my eggs for you, but I was so sleepy I shifted every letter '+G.caesar.shift+' place'+(G.caesar.shift>1?'s':'')+' along the alphabet. Unscramble it and I’ll give you the first number.'}},
 {id:'past',who:'Henrietta the Hen',hour:6,say:function(){return 'Bwaaak! Every egg in my henhouse has secret marks on it. Read them for me, dear, and the second number is yours.'}},
 {id:'present',who:'Pip the Chick',hour:7,say:function(){return 'Cheep cheep! I packed the Easter basket all by myself! Can you count everything in it? Then do the sum!'}},
 {id:'future',who:'Lottie the Lamb',hour:8,say:function(){return 'Baa! Listen to my spring bells. Watch which eggs light up, then ring them back in the same order.'}}];
var HINTS={
 marley:function(){var c=G.caesar;return ['Press “Slide ▶” until it says “Moved '+c.shift+' place(s) right”. Then read each egg letter on the top row and the real letter underneath.','The first letter, '+c.enc[0]+', is really '+c.word[0]+'.','The word is '+c.word+'.']},
 past:function(){return ['Find each shape in the key. A dot means the letter comes from the second grid or the second X.','The first letter is '+G.pig.word[0]+'.','The word is '+G.pig.word+'.']},
 present:function(){var f=G.feast;return ['Count each kind of thing carefully, using the key under the basket.','There are '+f.goose+' chicks, '+f.pudding+' eggs, '+f.candle+' carrots and '+f.orange+' tulips.','The answer is '+G.q[1]+'.']},
 future:function(){var c=['pink','green','lilac','yellow'];return ['Press “Ring them again” to watch the eggs once more.','The first bell is the '+c[G.seq[0]]+' egg.','The order is: '+G.seq.map(function(i){return c[i]}).join(', ')+'.']},
 safe:function(){return ['The visitors came in this order: Barnaby at 5, Henrietta at 6, Pip at 7 and Lottie at 8.','The code starts with '+G.d[0]+'.','The code is '+G.code+'.']}};
var hintStep={};
function elapsed(){return G?(G.end||Date.now())-G.t0+G.pen*60000:0}
function fmt(ms){ms=Math.max(0,ms);var s=Math.floor(ms/1000);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}
var LIMIT=20*60000;
function clock(){if(!G)return;var e=elapsed();
 if(G.diff==='hard'){var left=LIMIT-e;$('ss-clock').textContent=fmt(left)+' of candle';var fr=Math.max(0,left/LIMIT);var h=8+42*fr;$('ss-wax').setAttribute('y',362-h);$('ss-wax').setAttribute('height',h);$('ss-cflame').setAttribute('transform','translate(0,'+(50-h)+')');
   if(left<=0&&!G.out){G.out=1;$('ss-cflame').style.display='none';$('ss-chalo').style.display='none';say('','The candle burns out and the sun is up. In Golden Hare mode that means you’re too late… but you can keep going to finish the story.')}}
 else $('ss-clock').textContent=fmt(e)}
var typer=null;
function say(who,txt,cb){$('ss-who').textContent=who;var el=$('ss-txt');clearInterval(typer);var i=0;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){el.textContent=txt;cb&&cb();return}
 el.textContent='';typer=setInterval(function(){i+=2;el.textContent=txt.slice(0,i);if(i>=txt.length){clearInterval(typer);cb&&cb()}},28);
 el.parentNode.onclick=function(){if(i<txt.length){i=txt.length;el.textContent=txt;clearInterval(typer);cb&&cb()}}}
function ledger(){var names=[['Henrietta',1],['Lottie',3],['Pip',2],['Barnaby',0]];
 $('ss-ledger').innerHTML=names.map(function(n){var got=G.got.indexOf(n[1])>-1;return '<div class="slot'+(got?' got':'')+'">'+n[0]+(G.diff!=='hard'?' <span style="opacity:.6">('+[5,6,7,8][n[1]]+' am)</span>':'')+'<b>'+(got?G.d[n[1]]:'?')+'</b></div>'}).join('')}
function puz(h){$('ss-puz').innerHTML='<div class="ss-puz">'+h+'<p class="msg" id="ss-msg"></p></div>'}
function msg(t,ok){var m=$('ss-msg');if(m){m.textContent=t;m.className='msg '+(ok?'good':'bad')}}
function wrong(){G.wrong++;nope();var p=document.querySelector('.ss-puz');if(p){p.classList.remove('ss-shake');void p.offsetWidth;p.classList.add('ss-shake')}msg(pick(Math.random,['Oops, egg on your face! Try again.','Not quite, little bunny.','Hop back and try again.','Cheep! That’s not it.']))}
function answerBox(id,ph,num,check){return '<div class="ss-row"><input class="ss-in" id="'+id+'" placeholder="'+ph+'" autocomplete="off" '+(num?'inputmode="numeric"':'autocapitalize="characters" spellcheck="false"')+' aria-label="Your answer"><button class="ss-btn" id="'+id+'-go">Answer</button></div>'}
function wireAnswer(id,fn){var b=$(id+'-go'),i=$(id);var go=function(){var v=i.value.trim().toUpperCase().replace(/\s+/g,'');if(!v)return;if(fn(v))solved();else wrong()};b.onclick=go;i.onkeydown=function(e){if(e.key==='Enter')go()};setTimeout(function(){try{i.focus({preventScroll:true})}catch(e){}},50)}
function chapter(n){G.ch=n;hintStep={};$('ss-puz').innerHTML='';var c=CH[n];setHour(c.hour,0);bong(Math.min(3,c.hour-4));showGhost(c.id);
 setTimeout(function(){say(c.who,c.say(),function(){setTimeout(function(){PUZ[c.id]()},250)})},900)}
var off=0;
var PUZ={
 marley:function(){var c=G.caesar;off=0;
  var A='ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  puz('<h3>🥚 Barnaby’s painted eggs</h3><div class="ss-links">'+c.enc.split('').map(function(l){return '<div class="ss-link">'+l+'</div>'}).join('')+'</div>'+
   '<p style="margin:6px 0 0"><strong>Letter strip:</strong> the two rows start the same. Slide the bottom row <strong>'+c.shift+' place'+(c.shift>1?'s':'')+' to the right</strong> to read Barnaby’s eggs.</p><div class="ss-row" style="margin-top:6px"><button class="ss-btn small" id="ss-l" aria-label="Slide bottom row left">◀ Slide</button><button class="ss-btn small" id="ss-r" aria-label="Slide bottom row right">Slide ▶</button><span>Moved <strong id="ss-off">0</strong> place(s) right</span></div>'+
   '<div class="ss-wheel"><div class="ss-strip top"><span class="lab">Egg</span>'+A.split('').map(function(l){return '<span>'+l+'</span>'}).join('')+'</div><div class="ss-strip bot" id="ss-bot"><span class="lab">Real</span>'+A.split('').map(function(l){return '<span>'+l+'</span>'}).join('')+'</div></div>'+
   '<p style="margin:6px 0 0;font-size:.9rem">Find each letter from Barnaby’s eggs in the top row and read the real letter underneath it.</p><p style="margin:4px 0 0" id="ss-prev"></p>'+answerBox('ss-a','THE WORD'));
  var draw=function(){$('ss-off').textContent=off;var sp=$('ss-bot').children;for(var i=0;i<26;i++){sp[i+1].textContent=A[(i-off+26)%26]}
   var top=$('ss-bot').previousElementSibling.children;for(var j=0;j<26;j++){var on=c.enc.indexOf(A[j])>-1;top[j+1].style.background=on?'#ffe27a':'';sp[j+1].style.background=on?'#ffe9b3':''}
   $('ss-prev').innerHTML=off&&G.diff==='easy'?'With this setting the eggs read: <strong style="letter-spacing:.2em">'+c.enc.split('').map(function(l){return A[(l.charCodeAt(0)-65-off+26)%26]}).join('')+'</strong>':''};
  $('ss-r').onclick=function(){off=(off+1)%26;draw();tone(660,.05,'square',.03)};$('ss-l').onclick=function(){off=(off+25)%26;draw();tone(560,.05,'square',.03)};draw();
  wireAnswer('ss-a',function(v){return v===c.word})},
 past:function(){var w=G.pig.word,hard=G.diff==='hard';
  puz('<h3>🐔 The henhouse eggs</h3><p style="margin:0">Secret marks on the eggs in Henrietta’s henhouse:</p><div class="ss-glyphs">'+w.split('').map(function(l){return pigSVG(l)}).join('')+'</div>'+
   (hard?'<p><button class="ss-btn small" id="ss-keyb">Reveal the key (counts as a hint)</button></p><div id="ss-key" hidden>':'<div id="ss-key">')+
   '<p style="margin:6px 0 0;font-weight:700">The key</p><div class="ss-key">'+'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map(function(l){return '<div>'+pigSVG(l,30)+l+'</div>'}).join('')+'</div></div>'+answerBox('ss-a','THE WORD'));
  if(hard)$('ss-keyb').onclick=function(){G.hints++;G.pen++;$('ss-key').hidden=false;this.remove();$('ss-hint').textContent='💡 Hint ('+G.hints+')';clock()};
  wireAnswer('ss-a',function(v){return v===w})},
 present:function(){var f=G.feast,items=[];
  var add=function(e,n,l){for(var i=0;i<n;i++)items.push('<span title="'+l+'" style="animation-delay:-'+(Math.random()*2.6).toFixed(2)+'s">'+e+'</span>')};
  add('🐣',f.goose,'chick');add('🥚',f.pudding,'egg');add('🥕',f.candle,'carrot');add('🌷',f.orange,'tulip');
  var r=rng(hs(G.code+'x'));for(var i=items.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=items[i];items[i]=items[j];items[j]=t}
  puz('<h3>🧺 Pip’s Easter basket</h3><div class="ss-feast" aria-label="Pip’s Easter basket">'+items.join('')+'</div><p style="margin:10px 0 0;font-size:.9rem">🐣 chick · 🥚 egg · 🥕 carrot · 🌷 tulip</p><p style="font-weight:700;margin:8px 0 0">'+G.q[0]+'</p>'+answerBox('ss-a','?',true));
  wireAnswer('ss-a',function(v){return +v===G.q[1]})},
 future:function(){var cols=[['#ff7aa2','🔔'],['#4cc38a','🔔'],['#9b7bea','🔔'],['#f2c21e','🔔']],pos=0,busy=true;
  puz('<h3>🔔 Lottie’s spring bells</h3><p style="margin:0">Watch the eggs light up, then ring them in the same order ('+G.seq.length+' rings).</p><div class="ss-bells">'+cols.map(function(c,i){return '<button class="ss-bell" data-b="'+i+'" style="background:'+c[0]+';color:'+c[0]+'" aria-label="'+['Pink','Green','Lilac','Yellow'][i]+' egg bell" disabled>'+c[1]+'</button>'}).join('')+'</div><div class="ss-row"><button class="ss-btn ghost small" id="ss-again" style="color:#1d1a16;border-color:#c9b48a">Ring them again</button><span id="ss-prog" style="font-weight:700"></span></div>');
  var bells=[].slice.call(document.querySelectorAll('.ss-bell'));
  var light=function(i,d){bells[i].classList.add('lit');tone(NOTES[i],.5,'triangle',.25);setTimeout(function(){bells[i].classList.remove('lit')},d||380)};
  var play=function(){busy=true;pos=0;$('ss-prog').textContent='Watch…';bells.forEach(function(b){b.disabled=true});G.seq.forEach(function(b,k){setTimeout(function(){light(b)},600+k*620)});
   setTimeout(function(){busy=false;bells.forEach(function(b){b.disabled=false});$('ss-prog').textContent='Your turn: 0 / '+G.seq.length},600+G.seq.length*620)};
  bells.forEach(function(b){b.onclick=function(){if(busy)return;var i=+b.getAttribute('data-b');light(i,220);
   if(i===G.seq[pos]){pos++;$('ss-prog').textContent='Your turn: '+pos+' / '+G.seq.length;if(pos===G.seq.length){busy=true;setTimeout(solved,400)}}
   else{G.simonMiss++;wrong();setTimeout(play,900)}}});
  $('ss-again').onclick=function(){if(!busy)play()};setTimeout(play,300)}};
function solved(){var n=G.ch;G.got.push(n);yay();msg('🐣 Egg-cellent!',true);
 var c=CH[n];say(c.who,'“Here’s your number. Keep it safe in your basket: '+G.d[n]+'.”');ledger();
 setTimeout(function(){hideGhost();if(n<3)setTimeout(function(){chapter(n+1)},1300);else setTimeout(safe,1300)},2300)}
var dig=[0,0,0,0];
function safe(){G.ch=4;hintStep={};setHour(8,45);showGhost(null);
 say('Granny Hare','The sun is nearly up! Four numbers, in the order our visitors arrived… then the Easter egg hunt can begin!');
 dig=[0,0,0,0];
 puz('<h3>🥚 The Golden Egg</h3><p style="margin:0">Use your visitors’ numbers'+(G.diff==='easy'?' in the order they arrived: Barnaby first, then Henrietta, Pip and Lottie.':' in the order they arrived.')+'</p><div class="ss-safe" id="ss-dials">'+[0,1,2,3].map(function(i){return '<div class="ss-tum"><button data-u="'+i+'" aria-label="Wheel '+(i+1)+' up">▲</button><div class="win"><div class="roll" id="ss-roll'+i+'">'+[0,1,2,3,4,5,6,7,8,9].map(function(d){return '<div>'+d+'</div>'}).join('')+'</div></div><button data-d="'+i+'" aria-label="Wheel '+(i+1)+' down">▼</button></div>'}).join('')+'</div><div class="ss-row" style="justify-content:center"><button class="ss-btn" id="ss-turn">Crack open the Golden Egg</button></div>');
 var upd=function(i){$('ss-roll'+i).style.transform='translateY('+(-56*dig[i])+'px)';tone(900,.04,'square',.03)};
 document.querySelectorAll('[data-u]').forEach(function(b){b.onclick=function(){var i=+b.getAttribute('data-u');dig[i]=(dig[i]+1)%10;upd(i)}});
 document.querySelectorAll('[data-d]').forEach(function(b){b.onclick=function(){var i=+b.getAttribute('data-d');dig[i]=(dig[i]+9)%10;upd(i)}});
 $('ss-turn').onclick=function(){if(dig.join('')===G.code)win();else{wrong();var d=$('ss-dials');d.classList.remove('ss-shake');void d.offsetWidth;d.classList.add('ss-shake')}}}
function hint(){if(!G||G.end||!$('ss-msg'))return;var key=G.ch===4?'safe':CH[G.ch].id,L=HINTS[key](),n=hintStep[key]||0;if(n>=L.length)n=L.length-1;hintStep[key]=n+1;G.hints++;if(G.diff==='hard')G.pen++;
 $('ss-hint').textContent='💡 Hint ('+G.hints+')';clock();var m=$('ss-msg');if(m){m.className='msg';m.style.color='#5a1f12';m.textContent='💡 '+L[n]+(G.diff==='hard'?' (the candle burns a minute faster)':'')}}
$('ss-hint').onclick=hint;
var BADGES=[['first','🥚','Egg-cellent!','Open your first Golden Egg'],['nohint','🐣','Hatched It Alone','Escape without a hint'],['fast','🐇','Hare-raising Speed','Open an egg in under 5 minutes'],['memory','🔔','Bell Ringer','Ring Lottie’s bells with no mistakes'],['hard','🕯️','Golden Hare','Beat Golden Hare before the candle dies'],['all3','🌷','Spring Champion','Escape on all three difficulties'],['nights','🌅','Three Sunrises','Open the daily egg on 3 different days']];
function stars(){var t=DIFF[G.diff].target*60000;return G.hints===0&&elapsed()<t?3:G.hints<=2?2:1}
function coins(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;for(var i=0;i<34;i++){var c=document.createElement('span');c.className='ss-coin';c.textContent=pick(Math.random,['🥚','🐣','🌷','🍫','✨']);c.style.left=(Math.random()*96)+'%';c.style.animationDuration=(2.2+Math.random()*2.2)+'s';c.style.animationDelay=(Math.random()*.9)+'s';R.appendChild(c);setTimeout(function(x){return function(){x.remove()}}(c),5200)}}
function openSafe(){var g=$('ss-safeimg');g.innerHTML=
 '<path d="'+egg(652,338,50,66)+'" fill="url(#es-goldback)"/>'+
 '<path d="M614 340 C614 380 640 406 664 406 C688 406 714 380 714 340 l-10 8 l-10 -10 l-10 10 l-10 -10 l-10 10 l-10 -10 l-10 10 l-10 -10 l-10 10z" fill="url(#es-gold)" stroke="#8a5a0a" stroke-width="1.5"/>'+
 '<ellipse cx="664" cy="342" rx="44" ry="10" fill="#5a3a08"/><ellipse cx="664" cy="342" rx="40" ry="8" fill="#ffd76a" opacity=".35"><animate attributeName="opacity" values=".15;.5;.15" dur="1.6s" repeatCount="indefinite"/></ellipse>'+
 '<text x="664" y="338" font-size="22" text-anchor="middle">🐣🍫🥚</text>'+
 '<g class="es-lid"><path d="M614 340 C614 300 636 274 664 274 C692 274 714 300 714 340 l-10 8 l-10 -10 l-10 10 l-10 -10 l-10 10 l-10 -10 l-10 10 l-10 -10 l-10 10z" fill="url(#es-gold)" stroke="#8a5a0a" stroke-width="1.5"/><path d="M616 322 q48 16 96 0 v12 q-48 16 -96 0z" fill="#c9b6ff"/></g>'}
function win(){G.end=Date.now();clearInterval(tick);clock();yay();setTimeout(yay,450);bong(1);
 openSafe();
 coins();var e=elapsed(),st=stars(),t=fmt(e),dk=G.diff,newB=[];
 ST.wins[dk]=(ST.wins[dk]||0)+1;var pb=!ST.best[dk]||e<ST.best[dk];if(pb)ST.best[dk]=e;
 if(G.daily){var td=today();if(!ST.days[td]||e<ST.days[td].t)ST.days[td]={t:e,s:st,d:dk,h:G.hints}}
 var earn=function(id){if(ST.badges.indexOf(id)<0){ST.badges.push(id);newB.push(id)}};
 earn('first');if(G.hints===0)earn('nohint');if(e<5*60000)earn('fast');if(G.simonMiss===0)earn('memory');if(dk==='hard'&&!G.out)earn('hard');
 if(ST.wins.easy&&ST.wins.normal&&ST.wins.hard)earn('all3');if(Object.keys(ST.days).length>=3)earn('nights');sv('es-stats',ST);
  var share='🥚 The Golden Egg'+(G.daily?' · '+prettyDay():'')+' · '+DIFF[dk].name+'\n'+'⭐'.repeat(st)+'☆'.repeat(3-st)+' in '+t+(G.hints?', '+G.hints+' hint'+(G.hints>1?'s':''):', no hints')+'\n'+URLP;
 setTimeout(function(){$('ss-play').hidden=true;$('ss-timer').hidden=true;$('ss-hint').hidden=true;var E=$('ss-end');E.hidden=false;
  E.innerHTML='<div class="ss-win"><h2 style="margin:6px 0">The Golden Egg cracks open!</h2><p style="font-family:var(--serif,Georgia,serif);font-size:1.15rem;margin:0">Thousands of chocolate eggs tumble out, just in time for the Easter egg hunt. <em>Happy Easter!</em></p>'+
  '<div class="ss-stars" aria-label="'+st+' out of 3 stars">'+[0,1,2].map(function(i){return '<span>'+(i<st?'⭐':'☆')+'</span>'}).join('')+'</div>'+
  '<p><span class="ss-chip">⏱ '+t+'</span> <span class="ss-chip">💡 '+G.hints+' hint'+(G.hints===1?'':'s')+'</span> <span class="ss-chip">'+DIFF[dk].name+'</span>'+(pb?' <span class="ss-chip" style="border-color:#ffd76a">🏆 New best!</span>':'')+'</p>'+
  (st<3?'<p style="color:#d6ccf0;font-size:.9rem;margin:4px 0">For 3 stars: no hints and under '+DIFF[dk].target+' minutes.</p>':'')+
  (newB.length?'<h3 style="margin:14px 0 4px">New badge'+(newB.length>1?'s':'')+'!</h3><div class="ss-badges" style="justify-content:center">'+newB.map(function(id){var b=BADGES.filter(function(x){return x[0]===id})[0];return '<div class="ss-badge new"><i>'+b[1]+'</i><span><strong>'+b[2]+'</strong><br>'+b[3]+'</span></div>'}).join('')+'</div>':'')+
  '<div class="ss-row" style="justify-content:center;margin-top:14px"><button class="ss-btn" id="ss-share">📣 Share your result</button><a class="ss-btn ghost" href="../" style="text-decoration:none">🐣 More Easter games</a></div>'+
  '<p style="margin:10px 0 0">Enjoyed it? The Golden Egg is free. <br><a class="bmc" href="https://buymeacoffee.com/freesites" target="_blank" rel="noopener">☕ Buy me a coffee</a></p>'+
  '<div class="ss-row" style="justify-content:center"><button class="ss-btn ghost" id="ss-more">🎲 Play a new random egg</button><button class="ss-btn ghost" id="ss-home">Choose difficulty</button></div>'+
  (G.daily?'<p style="color:#d6ccf0;margin-top:12px">🌅 A new Golden Egg arrives every day. Come back tomorrow and see if you can beat your family and friends.</p>':'')+'</div>';
  $('ss-share').onclick=function(){var b=this;if(navigator.share){navigator.share({text:share}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(share).then(function(){b.textContent='✅ Copied! Paste it to your friends'})}else{prompt('Copy your result:',share)}};
  $('ss-more').onclick=function(){begin(G.diff,false)};$('ss-home').onclick=home;
  E.scrollIntoView({behavior:'smooth',block:'nearest'})},1600)}
function begin(diff,daily){var seed=daily?hs('es|'+today()+'|'+diff):hs(String(Date.now())+Math.random());
 G=gen(seed,diff);G.daily=daily;G.t0=Date.now();G.pen=0;ST.plays=(ST.plays||0)+1;sv('es-stats',ST);
 $('ss-start').hidden=true;$('ss-end').hidden=true;$('ss-play').hidden=false;$('ss-timer').hidden=false;$('ss-hint').hidden=false;$('ss-hint').textContent='💡 Hint';
 resetSafe();$('ss-cflame').style.display='';$('ss-chalo').style.display='';$('ss-wax').setAttribute('y',312);$('ss-wax').setAttribute('height',50);$('ss-cflame').removeAttribute('transform');
 ledger();clearInterval(tick);tick=setInterval(clock,500);clock();setHour(4,45);
 say('Granny Hare','Oh, carrots! It’s Easter morning and every chocolate egg in the world is locked inside the Golden Egg. The code was split between four friends, and they’ll all hop by before sunrise. Listen carefully to each one!',function(){setTimeout(function(){chapter(0)},500)});
 R.scrollIntoView({behavior:'smooth',block:'start'})}
function untilMidnight(){var n=new Date(),m=new Date(n);m.setHours(24,0,0,0);var s=Math.floor((m-n)/1000);return Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m'}
var tabDaily=true;
function home(){G=null;clearInterval(tick);showGhost(null);setHour(4,45);$('ss-play').hidden=true;$('ss-end').hidden=true;$('ss-timer').hidden=true;$('ss-hint').hidden=true;
 resetSafe();
 var td=ST.days[today()],best=function(d){return ST.best[d]?'<small>Your best: '+fmt(ST.best[d])+'</small>':''};
 var S=$('ss-start');S.hidden=false;
 S.innerHTML='<h2 style="margin:6px 0 4px">Easter morning. Can you crack the Golden Egg before sunrise?</h2>'+
 '<p style="margin:0;color:#d6ccf0">Four friends hop by the Easter Bunny’s burrow. Each sets you a puzzle and gives you one number for the Golden Egg. Every egg is different, so you can play again and again.</p>'+
 '<div class="ss-tabs" role="group" aria-label="Which safe"><button id="ss-td" aria-pressed="'+tabDaily+'">🌅 Today’s egg</button><button id="ss-tr" aria-pressed="'+(!tabDaily)+'">🎲 Random egg</button></div>'+
 '<p style="margin:2px 0 0;font-size:.9rem;color:#d6ccf0">'+(tabDaily?'Everyone gets the same Golden Egg today, so you can compare times with family and friends. A new one arrives in '+untilMidnight()+'.':'A brand-new egg with different puzzles every time you play.')+'</p>'+
 (tabDaily&&td?'<p class="ss-chip" style="margin-top:8px">✅ You cracked today’s egg in '+fmt(td.t)+' '+'⭐'.repeat(td.s)+'. Play again to beat it.</p>':'')+
 '<div class="ss-modes">'+['easy','normal','hard'].map(function(d){return '<button data-m="'+d+'"><strong>'+{easy:'🐣',normal:'🐰',hard:'🥇'}[d]+' '+DIFF[d].name+'</strong><small>'+DIFF[d].sub+'</small>'+best(d)+'</button>'}).join('')+'</div>'+
 '<h3 style="margin:14px 0 2px;font-size:1rem">Your badges ('+ST.badges.length+'/'+BADGES.length+')</h3><div class="ss-badges">'+BADGES.map(function(b){return '<div class="ss-badge'+(ST.badges.indexOf(b[0])<0?' locked':'')+'"><i>'+b[1]+'</i><span><strong>'+b[2]+'</strong><br>'+b[3]+'</span></div>'}).join('')+'</div>';
 $('ss-td').onclick=function(){tabDaily=true;home()};$('ss-tr').onclick=function(){tabDaily=false;home()};
 S.querySelectorAll('[data-m]').forEach(function(b){b.onclick=function(){begin(b.getAttribute('data-m'),tabDaily)}})}
home();
var wb=document.getElementById('ss-walk-btn');if(wb)wb.onclick=function(){document.getElementById('ss-walk').hidden=false;this.hidden=true};
window.__es={get G(){return G}};
})();
</script>"""


