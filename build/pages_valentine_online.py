"""Cupid's Heart Lock: animated, randomised Valentine's online escape room (nightly box, 3 difficulties, badges)."""
from layout import page, faq_html, faq_schema, spec_table, byline, DOMAIN, PERSON_ID

PATH = "valentines/cupids-heart-lock/"
NAME = "Cupid’s Heart Lock"

CSS = r"""<style>
.ss{background:#1e0b16;color:#fbe9ef;border-radius:22px;padding:14px;margin-top:28px;box-shadow:0 18px 40px rgba(0,0,0,.25);position:relative;overflow:hidden}
.ss a{color:#ffb3c6}
.ss h2,.ss h3{color:#ffd6e0;font-family:var(--serif,Georgia,serif)}
.ss-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:2px 4px 10px}
.ss-chip{display:inline-flex;align-items:center;gap:6px;background:#3a1428;border:1px solid #6a2a4a;border-radius:999px;padding:4px 12px;font-size:.9rem;font-variant-numeric:tabular-nums}
.ss-btn{font:600 .95rem var(--sans);border:0;border-radius:999px;padding:10px 18px;cursor:pointer;background:#ff8fab;color:#2a0a18;transition:transform .15s,background .15s}
.ss-btn:hover{transform:translateY(-1px);background:#ffb3c6}
.ss-btn.ghost{background:transparent;color:#fbe9ef;border:1px solid #8a3a5a}
.ss-btn.small{padding:6px 12px;font-size:.85rem}
.ss-btn:disabled{opacity:.45;cursor:default;transform:none}
.ss.fs{position:fixed;inset:0;z-index:2000;border-radius:0;margin:0;overflow-y:auto;padding:10px 14px;-webkit-overflow-scrolling:touch}
.ss:fullscreen{width:100%;height:100%}
.ss.fs .ss-bar{position:sticky;top:-10px;z-index:4;background:#1e0b16;padding-top:6px}
@media (min-width:900px){.ss.fs .ss-stage{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(340px,1fr);gap:16px;align-items:start}.ss.fs .ss-scene{position:sticky;top:52px}.ss.fs .ss-side .ss-say{margin-top:0}}
@media (max-width:899px){.ss.fs .ss-scene{position:sticky;top:44px;z-index:3}}
.ss-scene{border-radius:14px;overflow:hidden;line-height:0;position:relative;background:#000}
.ss-scene svg{width:100%;height:auto;display:block}
.ss-say{background:#3a1428;border:1px solid #6a2a4a;border-radius:14px;padding:12px 16px;margin-top:10px;min-height:64px}
.ss-say .who{font-weight:800;color:#ffb3c6;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase}
.ss-say .txt{font-family:var(--serif,Georgia,serif);font-size:1.1rem;line-height:1.5}
.ss-puz{background:#fff3f6;color:#1d1a16;border-radius:14px;padding:16px;margin-top:10px;animation:ssup .5s ease both}
.ss-puz h3{color:#8a1538;margin:0 0 6px}
.ss-puz .msg{min-height:1.4em;font-weight:700;margin:8px 0 0}
.ss-puz .msg.good{color:#1f6b45}.ss-puz .msg.bad{color:#b3263a}
.ss-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:10px}
.ss-in{font:700 1.3rem var(--sans);letter-spacing:.2em;text-transform:uppercase;padding:8px 12px;border:2px solid #e8a0b4;border-radius:10px;width:11em;max-width:100%;background:#fff}
.ss-ledger{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.ss-ledger .slot{background:#3a1428;border:1px dashed #8a3a5a;border-radius:10px;padding:6px 10px;font-size:.85rem;min-width:120px}
.ss-ledger .slot b{display:block;font-size:1.4rem;color:#ffb3c6;font-family:var(--serif,Georgia,serif)}
.ss-ledger .slot.got{border-style:solid;border-color:#ff8fab;animation:sspop .6s ease}
.ss-links{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:10px 0}
.ss-link{width:46px;height:54px;border:2px solid #e8a0b4;border-radius:8px;display:grid;place-items:center;font:700 1.4rem var(--serif,Georgia,serif);color:#8a1538;background:#fffaf0;box-shadow:0 3px 0 #f2c8d4;animation:ssswing 2.4s ease-in-out infinite;transform-origin:50% -10px}
.ss-link:nth-child(2n){animation-delay:-.6s}.ss-link:nth-child(3n){animation-delay:-1.2s}
.ss-wheel{overflow-x:auto;margin-top:8px;padding-bottom:4px}
.ss-strip{display:flex;font:700 .95rem var(--mono,monospace)}
.ss-strip span{flex:0 0 26px;text-align:center;padding:4px 0;border:1px solid #f0c8d4;background:#fff}
.ss-strip.bot span{background:#ffe6ee;transition:transform .35s cubic-bezier(.3,1.4,.6,1)}
.ss-strip.top span{background:#e9eef3}
.ss-strip span.lab{flex:0 0 46px;font:700 .7rem var(--sans);background:#8a1538!important;color:#fff;text-transform:uppercase;display:flex;align-items:center;justify-content:center}
.ss-glyphs{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin:10px 0}
.ss-glyphs svg{width:44px;height:44px;background:#fff;border:2px solid #c9a24a;border-radius:10px 10px 14px 14px}
.ss-key{display:grid;grid-template-columns:repeat(auto-fill,minmax(52px,1fr));gap:6px;margin-top:8px}
.ss-key div{text-align:center;font:700 .8rem var(--sans);background:#fff;border:1px solid #f0c8d4;border-radius:6px;padding:3px}
.ss-key svg{width:30px;height:30px;display:block;margin:0 auto}
.ss-feast{background:linear-gradient(#f6ebe0,#e8d6c8);border-radius:16px;padding:16px;display:flex;flex-wrap:wrap;gap:6px;justify-content:center;font-size:2rem;box-shadow:inset 0 -12px 0 rgba(0,0,0,.18)}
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
.ss-modes button{text-align:left;font:inherit;color:#fbe9ef;background:#3a1428;border:2px solid #6a2a4a;border-radius:14px;padding:12px;cursor:pointer;transition:border-color .15s,transform .15s}
.ss-modes button:hover,.ss-modes button:focus{border-color:#ff8fab;transform:translateY(-2px)}
.ss-modes strong{display:block;color:#ffb3c6;font-size:1.05rem}
.ss-modes small{display:block;color:#e8c4d0;margin-top:4px}
.ss-badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ss-badge{display:flex;gap:8px;align-items:center;background:#3a1428;border:1px solid #6a2a4a;border-radius:12px;padding:6px 10px;font-size:.82rem;max-width:240px}
.ss-badge i{font-style:normal;font-size:1.4rem}
.ss-badge.locked{opacity:.38;filter:grayscale(1)}
.ss-badge.new{border-color:#ffb3c6;animation:sspop .8s ease}
.ss-tabs{display:flex;gap:6px;margin:6px 0 4px}
.ss-tabs button{font:600 .85rem var(--sans);border:1px solid #8a3a5a;background:transparent;color:#fbe9ef;border-radius:999px;padding:5px 12px;cursor:pointer}
.ss-tabs button[aria-pressed=true]{background:#ff8fab;color:#2a0a18;border-color:#ff8fab}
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
.ss-snow ellipse{animation:vspetal linear infinite}
.vs-bulb{animation:vstwinkle 1.8s ease-in-out infinite alternate}
.vs-notes text{animation:vsnote 2.4s ease-in-out infinite}
.vs-zzz{animation:vszzz 3s ease-in-out infinite}
.vs-lid{transform-box:fill-box;transform-origin:50% 0;animation:vslid 1.1s cubic-bezier(.3,1.3,.6,1) both}
@keyframes vspetal{from{transform:translate(0,-20px) rotate(0)}to{transform:translate(-30px,170px) rotate(240deg)}}
@keyframes vstwinkle{from{opacity:.45}to{opacity:1}}
@keyframes vsnote{0%,100%{transform:translateY(0);opacity:.6}50%{transform:translateY(-12px);opacity:1}}
@keyframes vszzz{0%,100%{transform:translateY(0);opacity:.3}50%{transform:translateY(-6px);opacity:.8}}
@keyframes vslid{from{transform:scaleY(1)}to{transform:scaleY(.22) translateY(-200px)}}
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
#ss-scrooge.scared .vs-zzz{display:none}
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
<section class="ss" id="ss" aria-label="Cupid’s Heart Lock online game">
<div class="ss-bar"><strong style="font-family:var(--serif,Georgia,serif);color:#ffd6e0">💘 Cupid’s Heart Lock</strong>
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
var URLP='christmasescaperoom.co.uk/valentines/cupids-heart-lock/';
function ld(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}
function sv(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var ST=ld('vs-stats',{plays:0,wins:{},best:{},badges:[],days:{}});ST.days=ST.days||{};ST.badges=ST.badges||[];ST.best=ST.best||{};ST.wins=ST.wins||{};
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
var NOTES=[523,659,784,988];
function setMute(m){muted=m;sv('ss-mute',m);var b=$('ss-mute');b.textContent=m?'🔕 Sound off':'🔔 Sound on';b.setAttribute('aria-pressed',m?'true':'false')}
$('ss-mute').onclick=function(){setMute(!muted)};setMute(muted);
// ---------- scene ----------
function flame(x,y,s,cls,col){return '<path class="ss-flame '+(cls||'')+'" d="M'+x+' '+y+' c'+(-7*s)+' '+(-6*s)+' '+(-7*s)+' '+(-15*s)+' 0 '+(-24*s)+' c'+(7*s)+' '+(9*s)+' '+(7*s)+' '+(18*s)+' 0 '+(24*s)+'z" fill="'+(col||'#ffcc4d')+'"/>'}
function L(a){return a.join('')}
function P(pts,fill,ex){return '<polygon points="'+pts+'" fill="'+fill+'" '+(ex||'')+'/>'}
function lerp(a,b,t){return a+(b-a)*t}
var VX=400,VY=170;
function heart(cx,cy,s){return 'M'+cx+' '+(cy+38*s)+' C'+(cx-60*s)+' '+(cy-2*s)+' '+(cx-60*s)+' '+(cy-57*s)+' '+(cx-30*s)+' '+(cy-57*s)+' C'+(cx-12*s)+' '+(cy-57*s)+' '+cx+' '+(cy-45*s)+' '+cx+' '+(cy-35*s)+' C'+cx+' '+(cy-45*s)+' '+(cx+12*s)+' '+(cy-57*s)+' '+(cx+30*s)+' '+(cy-57*s)+' C'+(cx+60*s)+' '+(cy-57*s)+' '+(cx+60*s)+' '+(cy-2*s)+' '+cx+' '+(cy+38*s)+'Z'}
function rose(x,y,r,c){return '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/><path d="M'+(x-r*.5)+' '+y+' q'+(r*.5)+' '+(-r*.8)+' '+r+' 0 M'+(x-r*.3)+' '+(y+r*.3)+' q'+(r*.4)+' '+(-r*.5)+' '+(r*.7)+' 0" stroke="#000" stroke-opacity=".28" fill="none" stroke-width="'+(r*.18)+'"/>'}
function scene(){
 var i,petals='',lights='',shelf='',tiles='',notes='';
 for(i=0;i<26;i++){var x=468+((i*37)%154),d=(5+(i%5)*1.4).toFixed(1),dl=(-(i*0.8)%7).toFixed(1);petals+='<ellipse cx="'+x+'" cy="'+(40+(i*13)%30)+'" rx="'+(2+(i%3)*.7)+'" ry="'+(1.3+(i%2)*.6)+'" fill="'+['#ffb3c6','#ff8fab','#ffd6e0'][i%3]+'" style="animation-duration:'+d+'s;animation-delay:'+dl+'s"/>'}
 for(i=0;i<=22;i++){var lx=112+i*26.4,ly=18+Math.sin(i*Math.PI/5.5)*9+12;lights+='<circle cx="'+lx.toFixed(1)+'" cy="'+ly.toFixed(1)+'" r="3.2" fill="'+['#ffe08a','#ffb3c6','#fff4d6'][i%3]+'" class="vs-bulb" style="animation-delay:-'+((i*0.37)%2).toFixed(2)+'s"/>'}
 // floor tiles in perspective
 var N=18,R=7,f=function(t){return Math.pow(t,1.55)};
 for(var r=0;r<R;r++){for(var c=0;c<N;c++){var t1=f(r/R),t2=f((r+1)/R);
   var p=function(cc,t){var xb=110+580*cc/N,xf=-158+1116*cc/N;return [lerp(xb,xf,t).toFixed(1),(302+118*t).toFixed(1)]};
   var a=p(c,t1),b=p(c+1,t1),cc2=p(c+1,t2),d2=p(c,t2);
   tiles+=P(a.join(',')+' '+b.join(',')+' '+cc2.join(',')+' '+d2.join(','),(r+c)%2?'#efe6dc':'#2a1a22')}}
 // chocolate boxes on left-wall shelves (far x=100, near x=22)
 var bc=function(x){var t=(100-x)/78;return {top:lerp(64,28,t),bot:lerp(296,335,t)}};
 var cols=['#8a1538','#d4577a','#5a2a1a','#c9a24a','#f2b8c6','#3a1428','#a0522d'];
 for(var sh=0;sh<5;sh++){for(var b=0;b<4;b++){var x1=96-b*19,x2=x1-15,A=bc(x1),B=bc(x2),f1=sh/5+.05,f2=(sh+1)/5-.03;
   var y2a=lerp(A.top,A.bot,f2),y2b=lerp(B.top,B.bot,f2),ta=y2a-(y2a-lerp(A.top,A.bot,f1))*.62,tb=y2b-(y2b-lerp(B.top,B.bot,f1))*.62,col=cols[(b+sh*3)%7];
   shelf+=P(x1.toFixed(1)+','+ta.toFixed(1)+' '+x2.toFixed(1)+','+tb.toFixed(1)+' '+x2.toFixed(1)+','+y2b.toFixed(1)+' '+x1.toFixed(1)+','+y2a.toFixed(1),col,'stroke="#1a0a10" stroke-width=".6"')+
   '<line x1="'+((x1+x2)/2).toFixed(1)+'" y1="'+((ta+tb)/2).toFixed(1)+'" x2="'+((x1+x2)/2).toFixed(1)+'" y2="'+((y2a+y2b)/2).toFixed(1)+'" stroke="#ffd6e0" stroke-width="1.6" opacity=".8"/>'}
  var S=bc(100),Nn=bc(22),fy=(sh+1)/5;shelf+='<line x1="100" y1="'+lerp(S.top,S.bot,fy).toFixed(1)+'" x2="22" y2="'+lerp(Nn.top,Nn.bot,fy).toFixed(1)+'" stroke="#f3e3d3" stroke-width="3"/>'}
 return '<svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A Paris chocolate and flower shop at night before Valentine’s Day, with a heart-shaped lockbox, a sleeping cat, roses and the Eiffel Tower outside the window" id="ss-svg">'+
 '<defs>'+
  '<linearGradient id="vs-wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a3550"/><stop offset=".45" stop-color="#5e2440"/><stop offset="1" stop-color="#3a1630"/></linearGradient>'+
  '<pattern id="vs-stripe" width="24" height="10" patternUnits="userSpaceOnUse"><rect width="12" height="10" fill="#fff" opacity=".05"/></pattern>'+
  '<pattern id="vs-hearts" width="40" height="44" patternUnits="userSpaceOnUse"><path d="'+heart(20,24,.13)+'" fill="#ffd6e0" opacity=".14"/></pattern>'+
  '<linearGradient id="ss-wallv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".35" stop-color="#000" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="vs-lwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a0e1e"/><stop offset="1" stop-color="#5e2440"/></linearGradient>'+
  '<linearGradient id="vs-rwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a1a38"/><stop offset="1" stop-color="#1e0a18"/></linearGradient>'+
  '<linearGradient id="vs-cream" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6ebe0"/><stop offset="1" stop-color="#cbb7a6"/></linearGradient>'+
  '<linearGradient id="ss-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140a2a"/><stop offset="1" stop-color="#5a2a5e"/></linearGradient>'+
  '<radialGradient id="ss-moon" cx="50%" cy="50%" r="50%"><stop offset=".4" stop-color="#fff0f4" stop-opacity=".6"/><stop offset="1" stop-color="#fff0f4" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-moonface" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#fffef4"/><stop offset="1" stop-color="#e8d8c4"/></radialGradient>'+
  '<linearGradient id="ss-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd6e8" stop-opacity=".16"/><stop offset="1" stop-color="#ffd6e8" stop-opacity="0"/></linearGradient>'+
  '<linearGradient id="vs-curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a1838"/><stop offset=".25" stop-color="#e8708f"/><stop offset=".5" stop-color="#a8284e"/><stop offset=".75" stop-color="#f08aa5"/><stop offset="1" stop-color="#7a1838"/></linearGradient>'+
  '<linearGradient id="ss-fo" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a14"/><stop offset="1" stop-color="#ff9a2a" stop-opacity=".2"/></linearGradient>'+
  '<radialGradient id="vs-pinkglow" cx="50%" cy="10%" r="70%"><stop offset="0" stop-color="#ffb3c6" stop-opacity=".28"/><stop offset="1" stop-color="#ffb3c6" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-cglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd27a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="ss-case" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9c6b4"/><stop offset=".3" stop-color="#fbf3ea"/><stop offset=".6" stop-color="#eadbcb"/><stop offset="1" stop-color="#b9a593"/></linearGradient>'+
  '<linearGradient id="ss-caseside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a8676"/><stop offset="1" stop-color="#6a584a"/></linearGradient>'+
  '<linearGradient id="ss-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a8"/><stop offset=".35" stop-color="#d9b25a"/><stop offset=".7" stop-color="#9a7430"/><stop offset="1" stop-color="#5e4416"/></linearGradient>'+
  '<radialGradient id="ss-face" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#e9d9c3"/></radialGradient>'+
  '<linearGradient id="vs-glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".4" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity=".18"/></linearGradient>'+
  '<linearGradient id="vs-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a3a2a"/><stop offset="1" stop-color="#3a1a14"/></linearGradient>'+
  '<linearGradient id="vs-bucket" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d868f"/><stop offset=".4" stop-color="#d8dde2"/><stop offset=".7" stop-color="#9aa3ab"/><stop offset="1" stop-color="#5a6168"/></linearGradient>'+
  '<linearGradient id="vs-velvet" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a7a"/><stop offset=".45" stop-color="#c8102e"/><stop offset="1" stop-color="#6a0418"/></linearGradient>'+
  '<linearGradient id="vs-velvetback" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a0a22"/><stop offset="1" stop-color="#3a0210"/></linearGradient>'+
  '<radialGradient id="ss-dial" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#fff0a8"/><stop offset=".5" stop-color="#c9a24a"/><stop offset="1" stop-color="#6a4c18"/></radialGradient>'+
  '<linearGradient id="vs-cloth" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#e8d6dc"/></linearGradient>'+
  '<radialGradient id="vs-fur" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#ffb066"/><stop offset="1" stop-color="#c8641e"/></radialGradient>'+
  '<radialGradient id="ss-shadow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'+
  '<radialGradient id="ss-vig" cx="50%" cy="48%" r="74%"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#100008" stop-opacity=".8"/></radialGradient>'+
  '<linearGradient id="ss-ao" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'+
  // character gradients
  '<radialGradient id="vs-skin" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#ffe0c8"/><stop offset="1" stop-color="#e0a882"/></radialGradient>'+
  '<radialGradient id="vs-skin2" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#d9a07a"/><stop offset="1" stop-color="#9a6040"/></radialGradient>'+
  '<radialGradient id="vs-cupglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd6e0" stop-opacity=".9"/><stop offset=".45" stop-color="#ffb3c6" stop-opacity=".3"/><stop offset="1" stop-color="#ffb3c6" stop-opacity="0"/></radialGradient>'+
  '<linearGradient id="vs-wing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#e6d6ee"/></linearGradient>'+
  '<linearGradient id="vs-skirt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a8506a"/><stop offset=".45" stop-color="#e892a8"/><stop offset="1" stop-color="#8a3a52"/></linearGradient>'+
  '<linearGradient id="vs-chef" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfc6c0"/><stop offset=".45" stop-color="#ffffff"/><stop offset="1" stop-color="#b8afa8"/></linearGradient>'+
  '<pattern id="vs-breton" width="10" height="12" patternUnits="userSpaceOnUse"><rect width="10" height="12" fill="#f4f1ea"/><rect y="0" width="10" height="5" fill="#1e2a5a"/></pattern>'+
  '<linearGradient id="vs-accord" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6a0418"/><stop offset=".5" stop-color="#d4243e"/><stop offset="1" stop-color="#6a0418"/></linearGradient>'+
  '<radialGradient id="ss-warm" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffcf70" stop-opacity=".35"/><stop offset="1" stop-color="#ffcf70" stop-opacity="0"/></radialGradient>'+
  '<clipPath id="ss-win"><path d="M466 176 V96 a76 56 0 0 1 152 0 V176z"/></clipPath>'+
  '<clipPath id="vs-floorclip"><polygon points="108,302 692,302 800,350 800,420 0,420 0,350"/></clipPath>'+
 '</defs>'+
 '<g id="ss-bg">'+
 // back wall
 '<rect x="108" y="0" width="584" height="302" fill="url(#vs-wall)"/><rect x="108" y="0" width="584" height="232" fill="url(#vs-stripe)"/><rect x="108" y="0" width="584" height="232" fill="url(#vs-hearts)"/><rect x="108" y="0" width="584" height="302" fill="url(#ss-wallv)"/>'+
 '<rect x="108" y="230" width="584" height="70" fill="url(#vs-cream)"/><rect x="108" y="226" width="584" height="6" fill="#c9a24a"/>'+
 L([0,1,2,3,4,5].map(function(k){return '<rect x="'+(118+k*96)+'" y="242" width="80" height="44" rx="2" fill="none" stroke="#b9a593" stroke-width="1.5"/>'}))+
 '<rect x="108" y="293" width="584" height="9" fill="#8a7464"/>'+
 // left wall + chocolate shelves
 P('0,-60 108,0 108,302 0,350','url(#vs-lwall)')+P('0,254 108,230 108,302 0,350','#a8927e')+P('0,251 108,226 108,232 0,257','#c9a24a')+
 P('22,28 100,64 100,296 22,335','#3a1a14','stroke="#f3e3d3" stroke-width="3"')+shelf+P('100,64 108,62 108,298 100,296','#2a1010')+
 // right wall + door with heart window
 P('692,0 800,-60 800,350 692,302','url(#vs-rwall)')+P('692,230 800,254 800,350 692,302','#8a7464')+P('692,226 800,251 800,257 692,232','#c9a24a')+
 P('706,70 772,48 772,336 706,306','#e8708f','stroke="#5a1a30" stroke-width="3"')+P('714,206 764,202 764,318 714,296','#d45a7a','stroke="#8a2a48" stroke-width="1.5"')+
 '<path d="'+heart(739,128,.62)+'" fill="#2a1040" stroke="#fbe3ea" stroke-width="3" transform="skewY(-9) translate(0,118)"/>'+
 '<rect x="716" y="150" width="40" height="16" rx="2" fill="#fbf3ea" transform="skewY(-12) translate(0,160)"/><text x="736" y="161" font-size="8" text-anchor="middle" font-family="Georgia,serif" fill="#8a1538" transform="skewY(-12) translate(0,160)">FERMÉ</text>'+
 '<circle cx="758" cy="220" r="3.5" fill="url(#ss-brass)"/>'+
 '<rect x="108" y="0" width="18" height="302" fill="url(#ss-ao)"/><rect x="674" y="0" width="18" height="302" fill="url(#ss-ao)" transform="rotate(180 683 151)"/>'+
 // floor: checker tiles
 P('108,302 692,302 800,350 800,420 0,420 0,350','#efe6dc')+'<g clip-path="url(#vs-floorclip)">'+tiles+'</g>'+P('108,302 692,302 700,310 100,310','#000','opacity=".3"')+
 // string lights
 '<path d="M108 30 '+L([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22].map(function(k){return 'L'+(112+k*26.4).toFixed(1)+' '+(18+Math.sin(k*Math.PI/5.5)*9+12).toFixed(1)+' '}))+'" fill="none" stroke="#2a1020" stroke-width="1.2"/><g>'+lights+'</g>'+
 // shop sign
 '<rect x="138" y="54" width="124" height="34" rx="4" fill="#1e0a18" stroke="url(#ss-brass)" stroke-width="3"/><text x="200" y="71" font-size="13" text-anchor="middle" font-family="Georgia,serif" font-style="italic" fill="#ffd6e0">La Petite Rose</text><text x="200" y="83" font-size="7" text-anchor="middle" font-family="Georgia,serif" fill="#c9a24a" letter-spacing="1.5">CHOCOLATIER · FLEURISTE</text>'+
 // display cabinet (box with side face)
 P('272,122 282,128 282,300 272,302','#3a1a14')+
 '<rect x="128" y="200" width="144" height="102" fill="url(#vs-wood)" stroke="#2a1010" stroke-width="2"/><rect x="136" y="214" width="58" height="76" rx="2" fill="none" stroke="#c9a24a" stroke-width="1.2" opacity=".7"/><rect x="206" y="214" width="58" height="76" rx="2" fill="none" stroke="#c9a24a" stroke-width="1.2" opacity=".7"/>'+
 '<rect x="128" y="120" width="144" height="80" fill="#2a1020"/>'+
 '<line x1="130" y1="160" x2="270" y2="160" stroke="#f3e3d3" stroke-width="2"/>'+
 L([0,1,2,3,4,5,6,7,8].map(function(k){return '<circle cx="'+(140+k*15)+'" cy="'+(153-(k%2))+'" r="5" fill="'+['#5a2a1a','#c9a24a','#d4577a','#3a1408'][k%4]+'"/><circle cx="'+(138.5+k*15)+'" cy="'+(151-(k%2))+'" r="1.5" fill="#fff" opacity=".4"/>'}))+
 '<path d="M150 194 h40 v-14 h-40z" fill="#fff0f4"/><path d="M150 180 q20 -16 40 0" fill="#ffb3c6"/><circle cx="170" cy="170" r="4" fill="#d4243e"/><rect x="214" y="178" width="40" height="16" rx="3" fill="#5a2a1a"/><path d="M214 178 q20 -12 40 0" fill="#7a3a22"/><path d="'+heart(234,182,.12)+'" fill="#ff8fab"/>'+
 '<rect x="128" y="120" width="144" height="80" fill="url(#vs-glass)" stroke="#e8d8c8" stroke-width="3"/>'+P('128,120 272,120 280,114 120,114','#f3e3d3')+'<rect x="120" y="108" width="160" height="7" fill="#c9a24a"/>'+
 // wall clock (white & gold)
 '<ellipse cx="333" cy="302" rx="36" ry="5" fill="#000" opacity=".35"/>'+P('357,42 365,46 365,300 357,302','url(#ss-caseside)')+
 '<path d="M302 46 q28 -30 58 0z" fill="#e9dccb"/><path d="'+heart(331,28,.18)+'" fill="#d4243e"/>'+
 '<rect x="304" y="46" width="54" height="76" rx="3" fill="url(#ss-case)" stroke="#8a7464" stroke-width="1.5"/><rect x="310" y="122" width="42" height="146" fill="url(#ss-case)" stroke="#8a7464" stroke-width="1.5"/><rect x="302" y="268" width="58" height="34" fill="url(#ss-case)" stroke="#8a7464" stroke-width="1.5"/>'+
 '<circle cx="330" cy="100" r="23" fill="url(#ss-brass)"/><circle cx="330" cy="100" r="19.5" fill="url(#ss-face)"/>'+
 L([0,1,2,3,4,5,6,7,8,9,10,11].map(function(k){var a=k*Math.PI/6,big=k%3===0;return '<line x1="'+(330+(big?12:15)*Math.sin(a)).toFixed(1)+'" y1="'+(100-(big?12:15)*Math.cos(a)).toFixed(1)+'" x2="'+(330+17.5*Math.sin(a)).toFixed(1)+'" y2="'+(100-17.5*Math.cos(a)).toFixed(1)+'" stroke="#5a2a1a" stroke-width="'+(big?2:1)+'"/>'}))+
 '<line id="ss-hh" x1="330" y1="100" x2="330" y2="89" stroke="#3a1408" stroke-width="3" stroke-linecap="round" style="transform:rotate(240deg)"/>'+
 '<line id="ss-mh" x1="330" y1="100" x2="330" y2="84" stroke="#3a1408" stroke-width="1.8" stroke-linecap="round" style="transform:rotate(0deg)"/><circle cx="330" cy="100" r="2.4" fill="#7d5f22"/>'+
 '<rect x="317" y="134" width="26" height="118" rx="12" fill="#3a1630"/><g id="ss-pend"><line x1="330" y1="128" x2="330" y2="226" stroke="url(#ss-brass)" stroke-width="2"/><path d="'+heart(330,236,.2)+'" fill="url(#ss-brass)"/></g>'+
 '<rect x="317" y="134" width="26" height="118" rx="12" fill="#fff" opacity=".08"/>'+
 // arched window with Eiffel Tower
 '<path d="M458 184 V96 a84 62 0 0 1 168 0 V184z" fill="#2a1010"/>'+
 '<path d="M466 176 V96 a76 56 0 0 1 152 0 V176z" fill="url(#ss-sky)"/><g clip-path="url(#ss-win)"><circle cx="590" cy="76" r="40" fill="url(#ss-moon)"/><circle cx="590" cy="76" r="15" fill="url(#ss-moonface)"/>'+
 L([[480,60],[500,90],[612,110],[530,56],[560,100]].map(function(s){return '<circle cx="'+s[0]+'" cy="'+s[1]+'" r="1.2" fill="#fff"/>'}))+
 '<g fill="#140814"><path d="M532 176 L538 140 L541 112 L543 82 L544 60 L545 82 L547 112 L550 140 L556 176 h-6 q-6 -16 -12 0z"/><rect x="536" y="138" width="16" height="3"/><rect x="539" y="110" width="10" height="3"/><path d="M544 60 v-10" stroke="#140814" stroke-width="1.5"/></g>'+
 '<circle cx="544" cy="50" r="2" fill="#ffd6e0" class="vs-bulb"/>'+
 '<path d="M466 176 V158 h22 v-8 h4 v8 h30 v-6 h50 v10 h20 v-14 h6 v14 h20 V176z" fill="#1e0e24"/><rect x="474" y="162" width="4" height="5" fill="#ffcf70" opacity=".8"/><rect x="590" y="164" width="4" height="5" fill="#ffcf70" opacity=".7"/>'+
 '<g class="ss-snow">'+petals+'</g></g>'+
 P('458,96 466,96 466,176 458,184','#5a2a1a')+'<line x1="542" y1="44" x2="542" y2="176" stroke="#2a1010" stroke-width="5"/><line x1="466" y1="120" x2="618" y2="120" stroke="#2a1010" stroke-width="5"/>'+
 P('452,184 632,184 640,194 444,194','#f3e3d3')+'<rect x="444" y="194" width="196" height="6" fill="#b9a593"/>'+
 L([[462,184],[490,184],[580,184],[612,184]].map(function(p,k){return '<rect x="'+(p[0]-5)+'" y="'+(p[1]-14)+'" width="10" height="12" rx="2" fill="#c06a3a"/>'+rose(p[0],p[1]-18,5,['#d4243e','#ff8fab','#e8708f','#d4243e'][k])}))+
 // curtains
 '<rect x="440" y="18" width="204" height="10" rx="3" fill="url(#ss-brass)"/>'+
 '<path d="M442 26 q8 70 -2 150 q2 24 10 40 q14 4 22 -6 q-16 -60 -8 -184z" fill="url(#vs-curt)"/><path d="M642 26 q-8 70 2 150 q-2 24 -10 40 q-14 4 -22 -6 q16 -60 8 -184z" fill="url(#vs-curt)"/>'+
 '<path d="M450 160 q12 6 22 0" stroke="#c9a24a" stroke-width="3" fill="none"/><path d="M612 160 q12 6 22 0" stroke="#c9a24a" stroke-width="3" fill="none"/>'+
 P('470,196 620,196 724,420 400,420','url(#ss-beam)')+'<g class="ss-dust"></g>'+
 '<rect width="800" height="420" fill="url(#vs-pinkglow)" id="ss-glow"/>'+
 '</g>'+
 '<g id="ss-ghostwrap"><g id="ss-ghost"></g></g>'+
 // ===== mid: bistro table with candle, chocolates and roses =====
 '<g id="ss-mid">'+
 '<ellipse cx="440" cy="406" rx="70" ry="9" fill="url(#ss-shadow)"/>'+
 '<path d="M436 372 v30 M420 404 h40" stroke="#2a2a2e" stroke-width="5" stroke-linecap="round"/><path d="M426 404 q14 -10 28 0" stroke="#2a2a2e" stroke-width="3" fill="none"/>'+
 '<ellipse cx="440" cy="370" rx="66" ry="10" fill="#c8b8ae"/><path d="M374 366 q66 26 132 0 v6 q-66 26 -132 0z" fill="#e0d2c8"/><ellipse cx="440" cy="364" rx="66" ry="13" fill="url(#vs-cloth)"/><path d="M374 364 q66 30 132 0" fill="none" stroke="#e8a0b4" stroke-width="2" stroke-dasharray="4 3"/>'+
 // chocolate box (heart)
 '<path d="'+heart(400,362,.24)+'" fill="#8a0a22" transform="translate(0,-2) scale(1,.55) translate(0,296)"/><path d="'+heart(400,358,.22)+'" fill="#c8102e" transform="scale(1,.55) translate(0,293)"/>'+
 L([[392,357],[400,355],[408,357],[396,361],[404,361]].map(function(c){return '<circle cx="'+c[0]+'" cy="'+c[1]+'" r="2.6" fill="#4a1a0a"/>'}))+
 // cups
 '<path d="M470 352 h14 v6 q0 6 -7 6 q-7 0 -7 -6z" fill="#fff"/><ellipse cx="477" cy="352" rx="7" ry="2" fill="#5a2a1a"/><path d="M484 354 q5 1 0 6" stroke="#fff" stroke-width="2" fill="none"/>'+
 // bud vase + rose
 '<path d="M456 360 q-4 -10 2 -22 h4 q6 12 2 22z" fill="#cde6f0" opacity=".8"/><path d="M460 338 v-18" stroke="#2f7d3a" stroke-width="2"/>'+rose(460,316,6,'#d4243e')+'<path d="M460 330 q-8 -2 -10 -8 q8 0 10 6z" fill="#3a9a4a"/>'+
 '<g id="ss-candle"><circle cx="440" cy="300" r="90" fill="url(#ss-cglow)" id="ss-chalo"/><ellipse cx="440" cy="363" rx="12" ry="3" fill="url(#ss-brass)"/><path d="M430 362 q10 -8 20 0z" fill="url(#ss-brass)"/>'+
 '<rect id="ss-wax" x="433" y="312" width="14" height="50" rx="2" fill="#ffe0e8"/><rect x="433" y="312" width="5" height="50" fill="#fff" opacity=".3"/><path d="M436 318 q-2 8 0 12" stroke="#f2b8c6" stroke-width="2" fill="none"/>'+
 '<g id="ss-cflame">'+flame(440,310,1.05,'','url(#ss-fo)')+flame(440,310,.55,'b','#fff3b8')+'<line x1="440" y1="311" x2="440" y2="306" stroke="#222" stroke-width="1"/></g></g>'+
 '</g>'+
 // ===== foreground: flower buckets, cat, heart box =====
 '<g id="ss-fg">'+
 '<ellipse cx="170" cy="414" rx="150" ry="12" fill="url(#ss-shadow)"/>'+
 // flower buckets (3D cylinders)
 L([[150,370,34,'#d4243e'],[226,380,30,'#ff8fab'],[96,392,26,'#f2c94c']].map(function(b,k){var x=b[0],y=b[1],w=b[2],s='';
  s+='<path d="M'+(x-w)+' '+(y-44)+' L'+(x-w*.8)+' '+y+' A'+(w*.8)+' '+(w*.22)+' 0 0 0 '+(x+w*.8)+' '+y+' L'+(x+w)+' '+(y-44)+'z" fill="url(#vs-bucket)"/>';
  s+='<ellipse cx="'+x+'" cy="'+(y-44)+'" rx="'+w+'" ry="'+(w*.26)+'" fill="#4a5056"/><ellipse cx="'+x+'" cy="'+(y-44)+'" rx="'+w+'" ry="'+(w*.26)+'" fill="none" stroke="#e8edf0" stroke-width="2"/>';
  s+='<path d="M'+(x-w*.9)+' '+(y-26)+' q'+w*.9+' '+(w*.2)+' '+(w*1.8)+' 0" stroke="#5a6168" stroke-width="1.5" fill="none"/>';
  for(var j=0;j<9;j++){var rx=x-w*.75+(j%5)*w*.38+((j/5|0)*w*.18),ry=y-52-(j/5|0)*12-(j%2)*6;s+='<path d="M'+rx.toFixed(1)+' '+(ry+6).toFixed(1)+' v16" stroke="#2f7d3a" stroke-width="2"/>'+(k===2?'<path d="M'+(rx-5).toFixed(1)+' '+ry.toFixed(1)+' q5 -12 10 0 q-5 6 -10 0z" fill="'+b[3]+'"/>':rose(+rx.toFixed(1),+ry.toFixed(1),7,j%3?b[3]:'#a80c2a'))}
  s+='<path d="M'+(x-w*.6)+' '+(y-48)+' q-10 -8 -6 -18 q6 8 6 18z M'+(x+w*.6)+' '+(y-48)+' q10 -8 6 -18 q-6 8 -6 18z" fill="#3a9a4a"/>';
  return s}))+
 // sleeping cat on a cushion
 '<g id="ss-scrooge"><ellipse cx="282" cy="404" rx="42" ry="10" fill="#8a1538"/><ellipse cx="282" cy="400" rx="40" ry="9" fill="#d4577a"/>'+
 '<ellipse cx="282" cy="388" rx="32" ry="15" fill="url(#vs-fur)"/><path d="M256 386 q-14 10 2 18 q22 4 40 -2" stroke="#c8641e" stroke-width="8" fill="none" stroke-linecap="round"/>'+
 '<circle cx="304" cy="380" r="12" fill="url(#vs-fur)"/><path d="M296 372 l2 -10 l6 7z M308 370 l5 -9 l2 10z" fill="#e07a2e"/><path d="M298 370 l1 -5 l3 4z" fill="#ffb3c6"/>'+
 '<path d="M298 381 q3 2 6 0 M306 381 q3 2 6 0" stroke="#5a2a0a" stroke-width="1.4" fill="none"/><path d="M306 386 l-1.5 1.5 l3 0z" fill="#d4577a"/><path d="M312 386 h8 M312 388 l8 2" stroke="#fff" stroke-width=".6" opacity=".8"/>'+
 '<path d="M270 380 q6 -4 12 0 M282 378 q6 -4 12 0" stroke="#c8641e" stroke-width="2" fill="none"/><text x="318" y="362" font-size="10" fill="#fff" opacity=".7" class="vs-zzz">z z</text></g>'+
 // heart lockbox (3D: back heart + front heart)
 '<ellipse cx="664" cy="404" rx="80" ry="11" fill="url(#ss-shadow)"/>'+
 '<g id="ss-safeimg"><path d="'+heart(650,340,1.05)+'" fill="url(#vs-velvetback)"/>'+
  '<path d="'+heart(664,350,1.05)+'" fill="url(#vs-velvet)" stroke="url(#ss-brass)" stroke-width="3"/>'+
  '<path d="M616 318 q8 -16 24 -16" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".35"/>'+
  '<path d="M652 340 v-14 a12 12 0 0 1 24 0 v14" fill="none" stroke="url(#ss-brass)" stroke-width="5"/>'+
  '<rect x="644" y="338" width="40" height="34" rx="6" fill="url(#ss-brass)" stroke="#5e4416" stroke-width="1.5"/><circle cx="664" cy="355" r="11" fill="#3a2a0a"/><circle cx="664" cy="355" r="9" fill="url(#ss-dial)"/>'+
  L([0,1,2,3,4,5,6,7,8,9].map(function(k){var a=k*Math.PI/5;return '<line x1="'+(664+6*Math.sin(a)).toFixed(1)+'" y1="'+(355-6*Math.cos(a)).toFixed(1)+'" x2="'+(664+8.5*Math.sin(a)).toFixed(1)+'" y2="'+(355-8.5*Math.cos(a)).toFixed(1)+'" stroke="#4a3410" stroke-width=".8"/>'}))+
  '<circle cx="664" cy="355" r="2.5" fill="#7d5f22"/><text x="664" y="392" font-size="9" text-anchor="middle" font-family="Georgia,serif" font-style="italic" fill="#ffd6e0">Cupid</text>'+
 '</g>'+
 '</g>'+
 '<rect width="800" height="420" fill="url(#ss-vig)" pointer-events="none"/>'+
 '</svg>'}
var GHOST_SVG={
 marley:'<g class="float"><circle cx="400" cy="190" r="150" fill="url(#vs-cupglow)"/>'+
  // wings
  '<path d="M370 176 q-70 -40 -84 20 q20 -8 34 4 q-22 6 -26 26 q22 -10 40 0 q-16 12 -12 28 q30 -26 48 -52z" fill="url(#vs-wing)" stroke="#d8c8e0" stroke-width="1"/>'+
  '<path d="M430 176 q70 -40 84 20 q-20 -8 -34 4 q22 6 26 26 q-22 -10 -40 0 q16 12 12 28 q-30 -26 -48 -52z" fill="url(#vs-wing)" stroke="#d8c8e0" stroke-width="1"/>'+
  // body
  '<ellipse cx="400" cy="214" rx="34" ry="40" fill="url(#vs-skin)"/><path d="M370 214 q30 30 60 0 q-4 26 -30 30 q-26 -4 -30 -30z" fill="#fff" opacity=".9"/><path d="M372 190 l56 40" stroke="#d4243e" stroke-width="7"/>'+
  '<ellipse cx="384" cy="262" rx="11" ry="16" fill="url(#vs-skin)"/><ellipse cx="416" cy="262" rx="11" ry="16" fill="url(#vs-skin)"/>'+
  // head
  '<circle cx="400" cy="150" r="30" fill="url(#vs-skin)"/>'+L([[378,128],[388,120],[400,117],[412,120],[422,128],[372,140],[428,140]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="8" fill="#f2c94c"/><circle cx="'+(p[0]-2)+'" cy="'+(p[1]-2)+'" r="3" fill="#ffe680"/>'}))+
  '<circle cx="390" cy="152" r="3.5" fill="#3a2010"/><circle cx="410" cy="152" r="3.5" fill="#3a2010"/><circle cx="391" cy="151" r="1.2" fill="#fff"/><circle cx="411" cy="151" r="1.2" fill="#fff"/><circle cx="384" cy="162" r="5" fill="#ff8fab" opacity=".6"/><circle cx="416" cy="162" r="5" fill="#ff8fab" opacity=".6"/><path d="M393 166 q7 6 14 0" stroke="#a8405a" stroke-width="2" fill="none"/>'+
  // bow and arrow
  '<path d="M452 170 q34 40 0 90" stroke="url(#ss-brass)" stroke-width="5" fill="none"/><line x1="452" y1="170" x2="452" y2="260" stroke="#fff" stroke-width="1"/><circle cx="440" cy="214" r="6" fill="url(#vs-skin)"/>'+
  '<line x1="420" y1="214" x2="500" y2="214" stroke="#8a5a2a" stroke-width="3"/><path d="'+heart(506,216,.14)+'" fill="#d4243e" transform="rotate(90 506 214)"/><path d="M420 214 l-8 -6 M420 214 l-8 6" stroke="#fff" stroke-width="3"/></g>',
 past:'<g class="float"><ellipse cx="400" cy="210" rx="140" ry="150" fill="url(#ss-warm)"/>'+
  '<path d="M350 340 q-4 -90 26 -130 h48 q30 40 26 130z" fill="url(#vs-skirt)"/><path d="M370 214 h60 l8 96 q-38 10 -76 0z" fill="#fff" opacity=".92"/><path d="M372 214 q28 8 56 0" stroke="#d4577a" stroke-width="3" fill="none"/>'+
  '<path d="M376 160 h48 l4 54 h-56z" fill="#f6ebe0"/><path d="M376 166 q-26 30 -18 70" stroke="#f6ebe0" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M424 166 q30 26 30 62" stroke="#f6ebe0" stroke-width="12" stroke-linecap="round" fill="none"/>'+
  '<circle cx="400" cy="132" r="25" fill="url(#vs-skin)"/><path d="M374 130 q2 -30 26 -32 q24 2 26 32 q-6 -16 -26 -18 q-20 2 -26 18z" fill="#4a2410"/><circle cx="400" cy="100" r="11" fill="#4a2410"/>'+
  '<path d="M370 114 q30 -26 60 0 q-30 -6 -60 0z" fill="#c8102e"/><circle cx="400" cy="104" r="2" fill="#c8102e"/>'+
  '<circle cx="391" cy="134" r="2.6" fill="#3a2010"/><circle cx="409" cy="134" r="2.6" fill="#3a2010"/><path d="M393 145 q7 5 14 0" stroke="#c0505a" stroke-width="2" fill="none"/><circle cx="386" cy="141" r="4" fill="#ff8fab" opacity=".5"/><circle cx="414" cy="141" r="4" fill="#ff8fab" opacity=".5"/>'+
  // basket of roses
  '<path d="M440 232 q20 30 52 0" stroke="#8a5a2a" stroke-width="3" fill="none"/><path d="M432 232 h68 l-8 30 h-52z" fill="#b07a40"/><path d="M436 240 h60 M438 250 h56" stroke="#7a5020" stroke-width="2"/>'+
  L([[442,228],[456,224],[470,227],[484,223],[496,229],[462,216],[478,214]].map(function(p,k){return rose(p[0],p[1],7,['#d4243e','#ff8fab','#d4243e','#e8708f','#a80c2a','#ff8fab','#d4243e'][k])}))+'</g>',
 present:'<g class="float"><ellipse cx="400" cy="210" rx="140" ry="150" fill="url(#ss-warm)"/>'+
  '<path d="M352 340 q-6 -110 22 -160 h52 q28 50 22 160z" fill="url(#vs-chef)"/>'+L([0,1,2].map(function(k){return '<circle cx="392" cy="'+(214+k*24)+'" r="3" fill="#c9a24a"/><circle cx="408" cy="'+(214+k*24)+'" r="3" fill="#c9a24a"/>'}))+
  '<path d="M374 182 q26 14 52 0" stroke="#d4243e" stroke-width="7" fill="none"/>'+
  '<circle cx="400" cy="144" r="27" fill="url(#vs-skin2)"/><path d="M376 120 q-14 -30 4 -42 q6 -22 20 -16 q14 -6 20 16 q18 12 4 42z" fill="#fff" stroke="#e0dcd6"/><rect x="376" y="116" width="48" height="10" fill="#f4f1ea"/>'+
  '<circle cx="391" cy="141" r="3" fill="#2a1408"/><circle cx="409" cy="141" r="3" fill="#2a1408"/><path d="M384 156 q8 -6 16 0 q8 -6 16 0 q-6 8 -16 2 q-10 6 -16 -2z" fill="#3a1a0a"/><path d="M384 156 q-6 -4 -8 -10 M416 156 q6 -4 8 -10" stroke="#3a1a0a" stroke-width="3" fill="none"/>'+
  // tray of chocolates
  '<path d="M372 196 q-30 20 -26 40" stroke="url(#vs-chef)" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M428 196 q34 10 50 30" stroke="url(#vs-chef)" stroke-width="12" stroke-linecap="round" fill="none"/>'+
  '<ellipse cx="490" cy="226" rx="46" ry="10" fill="url(#ss-brass)"/><ellipse cx="490" cy="223" rx="42" ry="8" fill="#e8d8b8"/>'+
  L([[462,218],[476,216],[490,215],[504,216],[518,218],[470,224],[484,223],[498,223],[512,224]].map(function(p,k){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="5.5" fill="'+['#4a1a0a','#7a3a1a','#d4577a','#c9a24a'][k%4]+'"/><circle cx="'+(p[0]-1.5)+'" cy="'+(p[1]-2)+'" r="1.6" fill="#fff" opacity=".45"/>'}))+'</g>',
 future:'<g class="float"><ellipse cx="400" cy="210" rx="140" ry="150" fill="url(#vs-cupglow)" opacity=".7"/>'+
  '<path d="M356 340 q-4 -90 22 -130 h44 q26 40 22 130z" fill="#1e2a5a"/>'+
  '<path d="M372 164 h56 l6 56 h-68z" fill="url(#vs-breton)"/><path d="M372 166 q-28 26 -16 60" stroke="url(#vs-breton)" stroke-width="13" stroke-linecap="round" fill="none"/><path d="M428 166 q28 26 16 60" stroke="url(#vs-breton)" stroke-width="13" stroke-linecap="round" fill="none"/>'+
  '<path d="M386 164 q14 10 28 0" stroke="#d4243e" stroke-width="5" fill="none"/>'+
  '<circle cx="400" cy="136" r="25" fill="url(#vs-skin)"/><ellipse cx="404" cy="112" rx="28" ry="10" fill="#14141a"/><circle cx="408" cy="104" r="3" fill="#14141a"/>'+
  '<circle cx="391" cy="137" r="2.6" fill="#2a1408"/><circle cx="409" cy="137" r="2.6" fill="#2a1408"/><path d="M392 148 q8 6 16 0" stroke="#a8405a" stroke-width="2" fill="none"/><path d="M386 145 q-4 2 -2 6 M414 145 q4 2 2 6" stroke="#5a2a1a" stroke-width="2" fill="none"/>'+
  // accordion
  '<rect x="350" y="214" width="26" height="54" rx="4" fill="#1a1a1a"/><rect x="424" y="214" width="26" height="54" rx="4" fill="#1a1a1a"/>'+L([0,1,2,3,4,5,6].map(function(k){return '<circle cx="'+(437+(k%2)*6)+'" cy="'+(220+k*7)+'" r="2.2" fill="#f4f1ea"/>'}))+
  '<path d="M376 214 '+L([0,1,2,3,4,5,6,7].map(function(k){return 'l3.5 '+(k%2?-6:6)+' '}))+'V268 '+L([0,1,2,3,4,5,6,7].map(function(k){return 'l-3.5 '+(k%2?6:-6)+' '}))+'z" fill="url(#vs-accord)"/>'+
  '<path d="M380 214 v54 M388 214 v54 M396 214 v54 M404 214 v54 M412 214 v54 M420 214 v54" stroke="#4a0210" stroke-width="1.2"/>'+
  '<g class="vs-notes"><text x="470" y="170" font-size="22" fill="#ffd6e0">♪</text><text x="494" y="140" font-size="18" fill="#ffb3c6">♫</text><text x="318" y="160" font-size="20" fill="#ffd6e0">♪</text></g></g>'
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
var DIFF={easy:{name:'Sweetheart',sub:'Ages 8+ · gentle',target:6},normal:{name:'Romantic',sub:'Ages 12+ · the classic',target:10},hard:{name:'Heartbreaker',sub:'Teens & adults · the candle burns out in 20 minutes',target:15}};
var G=null,tick=null;
function gen(seed,diff){var r=rng(seed),g={diff:diff,hints:0,wrong:0,simonMiss:0,ch:0,got:[]};
 g.caesar={word:pick(r,['ROSES','DARLING','KISSES','ROMANCE','PROMISE','CHOCOLATE','SWEETHEART','TRUELOVE','CUPCAKE','ADMIRER']),shift:diff==='easy'?ri(r,1,2):diff==='normal'?ri(r,2,4):ri(r,4,8)};
 g.caesar.enc=g.caesar.word.split('').map(function(c){return String.fromCharCode((c.charCodeAt(0)-65+g.caesar.shift)%26+65)}).join('');
 g.pig={word:pick(r,diff==='hard'?['VALENTINE','TOGETHER','ADORATION','SOULMATE','ROMANTIC']:diff==='easy'?['LOVE','HEART','ROSES','TULIP','HUGS']:['FOREVER','CHERISH','PROMISE','DARLING','SWEETIE'])};
 var f={goose:ri(r,1,3),pudding:ri(r,2,4),candle:ri(r,2,5),orange:ri(r,2,6)};g.feast=f;
 var Q=diff==='easy'?[['How many chocolates and love letters are on the counter altogether?',f.pudding+f.orange],['How many roses and cupcakes are there altogether?',f.candle+f.goose]]
  :diff==='normal'?[['Multiply the roses by the chocolates, then add the cupcakes.',f.candle*f.pudding+f.goose],['Multiply the love letters by the cupcakes, then add the roses.',f.orange*f.goose+f.candle]]
  :[['Add the love letters and roses, multiply by the chocolates, then take away the cupcakes.',(f.orange+f.candle)*f.pudding-f.goose],['Multiply the cupcakes by the chocolates by the roses, then add the love letters.',f.goose*f.pudding*f.candle+f.orange]];
 g.q=pick(r,Q);
 var n=diff==='easy'?4:diff==='normal'?5:7;g.seq=[];for(var i=0;i<n;i++)g.seq.push(ri(r,0,3));
 var ds=[1,2,3,4,5,6,7,8,9];g.d=[];while(g.d.length<4){var k=ri(r,0,ds.length-1);g.d.push(ds.splice(k,1)[0])}
 g.code=g.d.join('');return g}
var CH=[
 {id:'marley',who:'Cupid',hour:8,say:function(){return 'Bonsoir! I wrote a love letter to help you, but my arrows knocked every letter '+G.caesar.shift+' place'+(G.caesar.shift>1?'s':'')+' along the alphabet. Unscramble it and I will give you the first number.'}},
 {id:'past',who:'Amélie the Florist',hour:9,say:function(){return 'Every couple in Paris leaves a padlock on the lovers’ bridge. Someone scratched secret marks on these. Can you read them?'}},
 {id:'present',who:'Monsieur Gâteau the Chocolatier',hour:10,say:function(){return 'Ah, my Valentine’s counter! Count my treats very carefully, mon ami. Not one chocolate goes missing tonight!'}},
 {id:'future',who:'Henri the Accordion Player',hour:11,say:function(){return 'Listen to my love song. Watch the hearts light up, then play the notes back in the same order.'}}];
var HINTS={
 marley:function(){var c=G.caesar;return ['Press “Slide ▶” until it says “Moved '+c.shift+' place(s) right”. Then read each letter of Cupid’s note on the top row and the real letter underneath.','The first letter, '+c.enc[0]+', is really '+c.word[0]+'.','The word is '+c.word+'.']},
 past:function(){return ['Find each shape in the key. A dot means the letter comes from the second grid or the second X.','The first letter is '+G.pig.word[0]+'.','The word is '+G.pig.word+'.']},
 present:function(){var f=G.feast;return ['Count each kind of treat carefully, using the key under the counter.','There are '+f.goose+' cupcakes, '+f.pudding+' chocolates, '+f.candle+' roses and '+f.orange+' love letters.','The answer is '+G.q[1]+'.']},
 future:function(){var c=['red','pink','purple','gold'];return ['Press “Play it again” to watch the hearts once more.','The first note is the '+c[G.seq[0]]+' heart.','The order is: '+G.seq.map(function(i){return c[i]}).join(', ')+'.']},
 safe:function(){return ['The visitors came in this order: Cupid at 8, Amélie the Florist at 9, Monsieur Gâteau at 10 and Henri at 11.','The code starts with '+G.d[0]+'.','The code is '+G.code+'.']}};
var hintStep={};
function elapsed(){return G?(G.end||Date.now())-G.t0+G.pen*60000:0}
function fmt(ms){ms=Math.max(0,ms);var s=Math.floor(ms/1000);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}
var LIMIT=20*60000;
function clock(){if(!G)return;var e=elapsed();
 if(G.diff==='hard'){var left=LIMIT-e;$('ss-clock').textContent=fmt(left)+' of candle';var fr=Math.max(0,left/LIMIT);var h=8+42*fr;$('ss-wax').setAttribute('y',362-h);$('ss-wax').setAttribute('height',h);$('ss-cflame').setAttribute('transform','translate(0,'+(50-h)+')');
   if(left<=0&&!G.out){G.out=1;$('ss-cflame').style.display='none';$('ss-chalo').style.display='none';say('','The candle flickers out. In Heartbreaker mode the night is over… but you can keep going to finish the story.')}}
 else $('ss-clock').textContent=fmt(e)}
var typer=null;
function say(who,txt,cb){$('ss-who').textContent=who;var el=$('ss-txt');clearInterval(typer);var i=0;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){el.textContent=txt;cb&&cb();return}
 el.textContent='';typer=setInterval(function(){i+=2;el.textContent=txt.slice(0,i);if(i>=txt.length){clearInterval(typer);cb&&cb()}},28);
 el.parentNode.onclick=function(){if(i<txt.length){i=txt.length;el.textContent=txt;clearInterval(typer);cb&&cb()}}}
function ledger(){var names=[['Amélie',1],['Cupid',0],['Henri',3],['Monsieur Gâteau',2]];
 $('ss-ledger').innerHTML=names.map(function(n){var got=G.got.indexOf(n[1])>-1;return '<div class="slot'+(got?' got':'')+'">'+n[0]+(G.diff!=='hard'?' <span style="opacity:.6">('+[8,9,10,11][n[1]]+' pm)</span>':'')+'<b>'+(got?G.d[n[1]]:'?')+'</b></div>'}).join('')}
function puz(h){$('ss-puz').innerHTML='<div class="ss-puz">'+h+'<p class="msg" id="ss-msg"></p></div>'}
function msg(t,ok){var m=$('ss-msg');if(m){m.textContent=t;m.className='msg '+(ok?'good':'bad')}}
function wrong(){G.wrong++;nope();var p=document.querySelector('.ss-puz');if(p){p.classList.remove('ss-shake');void p.offsetWidth;p.classList.add('ss-shake')}msg(pick(Math.random,['Not quite, mon amour.','Cupid frowns. Try again.','Non, non, non! Try again.','A rose petal falls. Try again.']))}
function answerBox(id,ph,num,check){return '<div class="ss-row"><input class="ss-in" id="'+id+'" placeholder="'+ph+'" autocomplete="off" '+(num?'inputmode="numeric"':'autocapitalize="characters" spellcheck="false"')+' aria-label="Your answer"><button class="ss-btn" id="'+id+'-go">Answer</button></div>'}
function wireAnswer(id,fn){var b=$(id+'-go'),i=$(id);var go=function(){var v=i.value.trim().toUpperCase().replace(/\s+/g,'');if(!v)return;if(fn(v))solved();else wrong()};b.onclick=go;i.onkeydown=function(e){if(e.key==='Enter')go()};setTimeout(function(){try{i.focus({preventScroll:true})}catch(e){}},50)}
function chapter(n){G.ch=n;hintStep={};$('ss-puz').innerHTML='';var c=CH[n];setHour(c.hour,0);bong(Math.min(3,c.hour-7));showGhost(c.id);
 setTimeout(function(){say(c.who,c.say(),function(){setTimeout(function(){PUZ[c.id]()},250)})},900)}
var off=0;
var PUZ={
 marley:function(){var c=G.caesar;off=0;
  var A='ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  puz('<h3>💌 Cupid’s love letter</h3><div class="ss-links">'+c.enc.split('').map(function(l){return '<div class="ss-link">'+l+'</div>'}).join('')+'</div>'+
   '<p style="margin:6px 0 0"><strong>Letter strip:</strong> the two rows start the same. Slide the bottom row <strong>'+c.shift+' place'+(c.shift>1?'s':'')+' to the right</strong> to unscramble the letter.</p><div class="ss-row" style="margin-top:6px"><button class="ss-btn small" id="ss-l" aria-label="Slide bottom row left">◀ Slide</button><button class="ss-btn small" id="ss-r" aria-label="Slide bottom row right">Slide ▶</button><span>Moved <strong id="ss-off">0</strong> place(s) right</span></div>'+
   '<div class="ss-wheel"><div class="ss-strip top"><span class="lab">Letter</span>'+A.split('').map(function(l){return '<span>'+l+'</span>'}).join('')+'</div><div class="ss-strip bot" id="ss-bot"><span class="lab">Real</span>'+A.split('').map(function(l){return '<span>'+l+'</span>'}).join('')+'</div></div>'+
   '<p style="margin:6px 0 0;font-size:.9rem">Find each letter from Cupid’s note in the top row and read the real letter underneath it.</p><p style="margin:4px 0 0" id="ss-prev"></p>'+answerBox('ss-a','THE WORD'));
  var draw=function(){$('ss-off').textContent=off;var sp=$('ss-bot').children;for(var i=0;i<26;i++){sp[i+1].textContent=A[(i-off+26)%26]}
   var top=$('ss-bot').previousElementSibling.children;for(var j=0;j<26;j++){var on=c.enc.indexOf(A[j])>-1;top[j+1].style.background=on?'#ffe27a':'';sp[j+1].style.background=on?'#ffe9b3':''}
   $('ss-prev').innerHTML=off&&G.diff==='easy'?'With this setting the letter reads: <strong style="letter-spacing:.2em">'+c.enc.split('').map(function(l){return A[(l.charCodeAt(0)-65-off+26)%26]}).join('')+'</strong>':''};
  $('ss-r').onclick=function(){off=(off+1)%26;draw();tone(660,.05,'square',.03)};$('ss-l').onclick=function(){off=(off+25)%26;draw();tone(560,.05,'square',.03)};draw();
  wireAnswer('ss-a',function(v){return v===c.word})},
 past:function(){var w=G.pig.word,hard=G.diff==='hard';
  puz('<h3>🔒 The love locks</h3><p style="margin:0">Marks scratched on the padlocks of the lovers’ bridge:</p><div class="ss-glyphs">'+w.split('').map(function(l){return pigSVG(l)}).join('')+'</div>'+
   (hard?'<p><button class="ss-btn small" id="ss-keyb">Reveal the key (counts as a hint)</button></p><div id="ss-key" hidden>':'<div id="ss-key">')+
   '<p style="margin:6px 0 0;font-weight:700">The key</p><div class="ss-key">'+'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map(function(l){return '<div>'+pigSVG(l,30)+l+'</div>'}).join('')+'</div></div>'+answerBox('ss-a','THE WORD'));
  if(hard)$('ss-keyb').onclick=function(){G.hints++;G.pen++;$('ss-key').hidden=false;this.remove();$('ss-hint').textContent='💡 Hint ('+G.hints+')';clock()};
  wireAnswer('ss-a',function(v){return v===w})},
 present:function(){var f=G.feast,items=[];
  var add=function(e,n,l){for(var i=0;i<n;i++)items.push('<span title="'+l+'" style="animation-delay:-'+(Math.random()*2.6).toFixed(2)+'s">'+e+'</span>')};
  add('🧁',f.goose,'cupcake');add('🍫',f.pudding,'chocolate');add('🌹',f.candle,'rose');add('💌',f.orange,'love letter');
  var r=rng(hs(G.code+'x'));for(var i=items.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=items[i];items[i]=items[j];items[j]=t}
  puz('<h3>🍫 The chocolate counter</h3><div class="ss-feast" aria-label="Monsieur Gâteau’s Valentine’s counter">'+items.join('')+'</div><p style="margin:10px 0 0;font-size:.9rem">🧁 cupcake · 🍫 chocolate · 🌹 rose · 💌 love letter</p><p style="font-weight:700;margin:8px 0 0">'+G.q[0]+'</p>'+answerBox('ss-a','?',true));
  wireAnswer('ss-a',function(v){return +v===G.q[1]})},
 future:function(){var cols=[['#e0233c','❤️'],['#ff7aa2','💗'],['#9b4dca','💜'],['#e0b23c','💛']],pos=0,busy=true;
  puz('<h3>🎶 Henri’s love song</h3><p style="margin:0">Watch the hearts light up, then play them in the same order ('+G.seq.length+' notes).</p><div class="ss-bells">'+cols.map(function(c,i){return '<button class="ss-bell" data-b="'+i+'" style="background:'+c[0]+';color:'+c[0]+'" aria-label="'+['Red','Pink','Purple','Gold'][i]+' heart" disabled>'+c[1]+'</button>'}).join('')+'</div><div class="ss-row"><button class="ss-btn ghost small" id="ss-again" style="color:#1d1a16;border-color:#c9b48a">Play it again</button><span id="ss-prog" style="font-weight:700"></span></div>');
  var bells=[].slice.call(document.querySelectorAll('.ss-bell'));
  var light=function(i,d){bells[i].classList.add('lit');tone(NOTES[i],.5,'triangle',.25);setTimeout(function(){bells[i].classList.remove('lit')},d||380)};
  var play=function(){busy=true;pos=0;$('ss-prog').textContent='Watch…';bells.forEach(function(b){b.disabled=true});G.seq.forEach(function(b,k){setTimeout(function(){light(b)},600+k*620)});
   setTimeout(function(){busy=false;bells.forEach(function(b){b.disabled=false});$('ss-prog').textContent='Your turn: 0 / '+G.seq.length},600+G.seq.length*620)};
  bells.forEach(function(b){b.onclick=function(){if(busy)return;var i=+b.getAttribute('data-b');light(i,220);
   if(i===G.seq[pos]){pos++;$('ss-prog').textContent='Your turn: '+pos+' / '+G.seq.length;if(pos===G.seq.length){busy=true;setTimeout(solved,400)}}
   else{G.simonMiss++;wrong();setTimeout(play,900)}}});
  $('ss-again').onclick=function(){if(!busy)play()};setTimeout(play,300)}};
function solved(){var n=G.ch;G.got.push(n);yay();msg('💘 Parfait!',true);
 var c=CH[n];say(c.who,'“Keep this number close to your heart: '+G.d[n]+'.”');ledger();
 setTimeout(function(){hideGhost();if(n<3)setTimeout(function(){chapter(n+1)},1300);else setTimeout(safe,1300)},2300)}
var dig=[0,0,0,0];
function safe(){G.ch=4;hintStep={};setHour(11,45);showGhost(null);
 say('Madame Rose','Quick, before midnight! Four numbers, in the order our visitors arrived… then Cupid can have his arrows back!');
 dig=[0,0,0,0];
 puz('<h3>💝 The heart box</h3><p style="margin:0">Use your visitors’ numbers'+(G.diff==='easy'?' in the order they arrived: Cupid first, then Amélie, Monsieur Gâteau and Henri.':' in the order they arrived.')+'</p><div class="ss-safe" id="ss-dials">'+[0,1,2,3].map(function(i){return '<div class="ss-tum"><button data-u="'+i+'" aria-label="Wheel '+(i+1)+' up">▲</button><div class="win"><div class="roll" id="ss-roll'+i+'">'+[0,1,2,3,4,5,6,7,8,9].map(function(d){return '<div>'+d+'</div>'}).join('')+'</div></div><button data-d="'+i+'" aria-label="Wheel '+(i+1)+' down">▼</button></div>'}).join('')+'</div><div class="ss-row" style="justify-content:center"><button class="ss-btn" id="ss-turn">Open the heart box</button></div>');
 var upd=function(i){$('ss-roll'+i).style.transform='translateY('+(-56*dig[i])+'px)';tone(900,.04,'square',.03)};
 document.querySelectorAll('[data-u]').forEach(function(b){b.onclick=function(){var i=+b.getAttribute('data-u');dig[i]=(dig[i]+1)%10;upd(i)}});
 document.querySelectorAll('[data-d]').forEach(function(b){b.onclick=function(){var i=+b.getAttribute('data-d');dig[i]=(dig[i]+9)%10;upd(i)}});
 $('ss-turn').onclick=function(){if(dig.join('')===G.code)win();else{wrong();var d=$('ss-dials');d.classList.remove('ss-shake');void d.offsetWidth;d.classList.add('ss-shake')}}}
function hint(){if(!G||G.end||!$('ss-msg'))return;var key=G.ch===4?'safe':CH[G.ch].id,L=HINTS[key](),n=hintStep[key]||0;if(n>=L.length)n=L.length-1;hintStep[key]=n+1;G.hints++;if(G.diff==='hard')G.pen++;
 $('ss-hint').textContent='💡 Hint ('+G.hints+')';clock();var m=$('ss-msg');if(m){m.className='msg';m.style.color='#5a1f12';m.textContent='💡 '+L[n]+(G.diff==='hard'?' (the candle burns a minute faster)':'')}}
$('ss-hint').onclick=hint;
var BADGES=[['first','💘','First Love','Open your first heart box'],['nohint','💪','All By Myself','Escape without a hint'],['fast','⚡','Love at First Sight','Open a box in under 5 minutes'],['memory','🪗','Perfect Pitch','Play Henri’s song with no mistakes'],['hard','🕯️','Heartbreaker','Beat Heartbreaker before the candle dies'],['all3','💞','Head Over Heels','Escape on all three difficulties'],['nights','🌙','Three Dates','Open the nightly box on 3 different days']];
function stars(){var t=DIFF[G.diff].target*60000;return G.hints===0&&elapsed()<t?3:G.hints<=2?2:1}
function coins(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;for(var i=0;i<34;i++){var c=document.createElement('span');c.className='ss-coin';c.textContent=pick(Math.random,['💖','💘','🌹','💗','✨']);c.style.left=(Math.random()*96)+'%';c.style.animationDuration=(2.2+Math.random()*2.2)+'s';c.style.animationDelay=(Math.random()*.9)+'s';R.appendChild(c);setTimeout(function(x){return function(){x.remove()}}(c),5200)}}
function openSafe(){var g=$('ss-safeimg');g.innerHTML=
 '<path d="'+heart(650,340,1.05)+'" fill="url(#vs-velvetback)"/><path d="'+heart(664,350,1.05)+'" fill="#3a0210" stroke="url(#ss-brass)" stroke-width="3"/>'+
 '<path d="'+heart(664,352,.88)+'" fill="#ffcc4d" opacity=".22"><animate attributeName="opacity" values=".12;.4;.12" dur="1.6s" repeatCount="indefinite"/></path>'+
 '<text x="664" y="346" font-size="24" text-anchor="middle">💘💌</text><text x="664" y="372" font-size="16" text-anchor="middle">💍🌹</text>'+
 '<g class="vs-lid"><path d="'+heart(664,350,1.05)+'" fill="url(#vs-velvet)" stroke="url(#ss-brass)" stroke-width="3"/></g>'}
function win(){G.end=Date.now();clearInterval(tick);clock();yay();setTimeout(yay,450);bong(1);
 openSafe();
 coins();var e=elapsed(),st=stars(),t=fmt(e),dk=G.diff,newB=[];
 ST.wins[dk]=(ST.wins[dk]||0)+1;var pb=!ST.best[dk]||e<ST.best[dk];if(pb)ST.best[dk]=e;
 if(G.daily){var td=today();if(!ST.days[td]||e<ST.days[td].t)ST.days[td]={t:e,s:st,d:dk,h:G.hints}}
 var earn=function(id){if(ST.badges.indexOf(id)<0){ST.badges.push(id);newB.push(id)}};
 earn('first');if(G.hints===0)earn('nohint');if(e<5*60000)earn('fast');if(G.simonMiss===0)earn('memory');if(dk==='hard'&&!G.out)earn('hard');
 if(ST.wins.easy&&ST.wins.normal&&ST.wins.hard)earn('all3');if(Object.keys(ST.days).length>=3)earn('nights');sv('vs-stats',ST);
  var share='💘 Cupid’s Heart Lock'+(G.daily?' · '+prettyDay():'')+' · '+DIFF[dk].name+'\n'+'⭐'.repeat(st)+'☆'.repeat(3-st)+' in '+t+(G.hints?', '+G.hints+' hint'+(G.hints>1?'s':''):', no hints')+'\n'+URLP;
 setTimeout(function(){$('ss-play').hidden=true;$('ss-timer').hidden=true;$('ss-hint').hidden=true;var E=$('ss-end');E.hidden=false;
  E.innerHTML='<div class="ss-win"><h2 style="margin:6px 0">The heart box springs open!</h2><p style="font-family:var(--serif,Georgia,serif);font-size:1.15rem;margin:0">Cupid grabs his golden arrows and flies off over the rooftops of Paris. <em>Joyeuse Saint-Valentin!</em></p>'+
  '<div class="ss-stars" aria-label="'+st+' out of 3 stars">'+[0,1,2].map(function(i){return '<span>'+(i<st?'⭐':'☆')+'</span>'}).join('')+'</div>'+
  '<p><span class="ss-chip">⏱ '+t+'</span> <span class="ss-chip">💡 '+G.hints+' hint'+(G.hints===1?'':'s')+'</span> <span class="ss-chip">'+DIFF[dk].name+'</span>'+(pb?' <span class="ss-chip" style="border-color:#ff8fab">🏆 New best!</span>':'')+'</p>'+
  (st<3?'<p style="color:#e8c4d0;font-size:.9rem;margin:4px 0">For 3 stars: no hints and under '+DIFF[dk].target+' minutes.</p>':'')+
  (newB.length?'<h3 style="margin:14px 0 4px">New badge'+(newB.length>1?'s':'')+'!</h3><div class="ss-badges" style="justify-content:center">'+newB.map(function(id){var b=BADGES.filter(function(x){return x[0]===id})[0];return '<div class="ss-badge new"><i>'+b[1]+'</i><span><strong>'+b[2]+'</strong><br>'+b[3]+'</span></div>'}).join('')+'</div>':'')+
  '<div class="ss-row" style="justify-content:center;margin-top:14px"><button class="ss-btn" id="ss-share">📣 Share your result</button><a class="ss-btn ghost" href="../" style="text-decoration:none">💝 More Valentine’s games</a></div>'+
  '<p style="margin:10px 0 0">Enjoyed it? Cupid’s Heart Lock is free. <br><a class="bmc" href="https://buymeacoffee.com/freesites" target="_blank" rel="noopener">☕ Buy me a coffee</a></p>'+
  '<div class="ss-row" style="justify-content:center"><button class="ss-btn ghost" id="ss-more">🎲 Play a new random box</button><button class="ss-btn ghost" id="ss-home">Choose difficulty</button></div>'+
  (G.daily?'<p style="color:#e8c4d0;margin-top:12px">🌙 A new heart box unlocks at midnight. Come back tomorrow and see if you can beat your friends (or your Valentine).</p>':'')+'</div>';
  $('ss-share').onclick=function(){var b=this;if(navigator.share){navigator.share({text:share}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(share).then(function(){b.textContent='✅ Copied! Paste it to your friends'})}else{prompt('Copy your result:',share)}};
  $('ss-more').onclick=function(){begin(G.diff,false)};$('ss-home').onclick=home;
  E.scrollIntoView({behavior:'smooth',block:'nearest'})},1600)}
function begin(diff,daily){var seed=daily?hs('vs|'+today()+'|'+diff):hs(String(Date.now())+Math.random());
 G=gen(seed,diff);G.daily=daily;G.t0=Date.now();G.pen=0;ST.plays=(ST.plays||0)+1;sv('vs-stats',ST);
 $('ss-start').hidden=true;$('ss-end').hidden=true;$('ss-play').hidden=false;$('ss-timer').hidden=false;$('ss-hint').hidden=false;$('ss-hint').textContent='💡 Hint';
 resetSafe();$('ss-cflame').style.display='';$('ss-chalo').style.display='';$('ss-wax').setAttribute('y',312);$('ss-wax').setAttribute('height',50);$('ss-cflame').removeAttribute('transform');
 ledger();clearInterval(tick);tick=setInterval(clock,500);clock();setHour(7,45);
 say('Madame Rose','Oh là là! It’s the night before Valentine’s Day and Cupid has locked his golden arrows in my heart box… and forgotten the code! Four visitors will call before midnight. Listen carefully to each one.',function(){setTimeout(function(){chapter(0)},500)});
 R.scrollIntoView({behavior:'smooth',block:'start'})}
function untilMidnight(){var n=new Date(),m=new Date(n);m.setHours(24,0,0,0);var s=Math.floor((m-n)/1000);return Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m'}
var tabDaily=true;
function home(){G=null;clearInterval(tick);showGhost(null);setHour(7,45);$('ss-play').hidden=true;$('ss-end').hidden=true;$('ss-timer').hidden=true;$('ss-hint').hidden=true;
 resetSafe();
 var td=ST.days[today()],best=function(d){return ST.best[d]?'<small>Your best: '+fmt(ST.best[d])+'</small>':''};
 var S=$('ss-start');S.hidden=false;
 S.innerHTML='<h2 style="margin:6px 0 4px">Paris, 13 February. Can you open Cupid’s heart box before midnight?</h2>'+
 '<p style="margin:0;color:#f3d6e0">Four visitors call at Madame Rose’s chocolate shop. Each sets you a puzzle and gives you one number for the lock. Every box is different, so you can play again and again.</p>'+
 '<div class="ss-tabs" role="group" aria-label="Which safe"><button id="ss-td" aria-pressed="'+tabDaily+'">🌙 Tonight’s box</button><button id="ss-tr" aria-pressed="'+(!tabDaily)+'">🎲 Random box</button></div>'+
 '<p style="margin:2px 0 0;font-size:.9rem;color:#e8c4d0">'+(tabDaily?'Everyone gets the same heart box today, so you can compare times with your Valentine or friends. A new one unlocks in '+untilMidnight()+'.':'A brand-new box with different puzzles every time you play.')+'</p>'+
 (tabDaily&&td?'<p class="ss-chip" style="margin-top:8px">✅ You opened tonight’s box in '+fmt(td.t)+' '+'⭐'.repeat(td.s)+'. Play again to beat it.</p>':'')+
 '<div class="ss-modes">'+['easy','normal','hard'].map(function(d){return '<button data-m="'+d+'"><strong>'+{easy:'💗',normal:'🌹',hard:'💔'}[d]+' '+DIFF[d].name+'</strong><small>'+DIFF[d].sub+'</small>'+best(d)+'</button>'}).join('')+'</div>'+
 '<h3 style="margin:14px 0 2px;font-size:1rem">Your badges ('+ST.badges.length+'/'+BADGES.length+')</h3><div class="ss-badges">'+BADGES.map(function(b){return '<div class="ss-badge'+(ST.badges.indexOf(b[0])<0?' locked':'')+'"><i>'+b[1]+'</i><span><strong>'+b[2]+'</strong><br>'+b[3]+'</span></div>'}).join('')+'</div>';
 $('ss-td').onclick=function(){tabDaily=true;home()};$('ss-tr').onclick=function(){tabDaily=false;home()};
 S.querySelectorAll('[data-m]').forEach(function(b){b.onclick=function(){begin(b.getAttribute('data-m'),tabDaily)}})}
home();
var wb=document.getElementById('ss-walk-btn');if(wb)wb.onclick=function(){document.getElementById('ss-walk').hidden=false;this.hidden=true};
window.__vs={get G(){return G}};
})();
</script>"""


