"""Escape Santa's Workshop: illustrated point-and-click escape room (3 rooms, inventory, difficulty, hints)."""
from layout import page, faq_html, faq_schema, spec_table, byline, DOMAIN, PERSON_ID

PATH = "play-online/escape-santas-workshop/"
NAME = "Escape Santa’s Workshop"

CSS = """<style>
.sw{background:var(--paper);border:1px solid var(--line);border-radius:20px;padding:16px;box-shadow:0 10px 30px rgba(18,59,48,.08);margin-top:28px}
.sw-top{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;margin-bottom:10px}
.sw-top .timer-chip{font-variant-numeric:tabular-nums}
.sw-goal{font-size:.95rem;color:var(--muted);margin:0 0 8px}
.sw-scene{position:relative;border-radius:14px;overflow:hidden;background:#0b1d3a;line-height:0}
.sw-scene svg{width:100%;height:auto;display:block}
.sw-scene .hs{cursor:pointer;outline:none}
.sw-scene .hs:hover .hl,.sw-scene .hs:focus .hl{stroke:#ffe27a;stroke-width:4;stroke-dasharray:8 6}
.sw.easy .sw-scene .hl{stroke:#ffe27a;stroke-width:3;stroke-dasharray:6 6;animation:swp 1.6s ease-in-out infinite}
@keyframes swp{50%{stroke-opacity:.2}}
.sw-nav{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
.sw-look{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 0}
.sw-look button{font:inherit;font-size:.85rem;border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 11px;cursor:pointer}
.sw-inv{display:flex;gap:6px;flex-wrap:wrap;min-height:44px;align-items:center;background:var(--cream);border:1px dashed var(--line);border-radius:12px;padding:6px 8px;margin-top:10px}
.sw-inv .lab{font-size:.8rem;font-weight:700;color:var(--muted);margin-right:4px}
.sw-inv button{font:inherit;font-size:.9rem;border:2px solid var(--line);background:#fff;border-radius:10px;padding:5px 9px;cursor:pointer}
.sw-inv button[aria-pressed=true]{border-color:var(--berry);background:#fdeef0}
.sw-panel{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin-top:10px}
.sw-panel h3{margin:0 0 6px;font-size:1.1rem}
.sw-panel .close{float:right;border:0;background:none;font-size:1.3rem;cursor:pointer;line-height:1}
.sw-panel .uses{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.sw-panel .uses button{font:inherit;font-size:.85rem;border:1px solid var(--line);background:var(--cream);border-radius:999px;padding:5px 11px;cursor:pointer}
.sw-lock{display:flex;gap:8px;align-items:center;margin-top:10px;flex-wrap:wrap}
.sw-lock input{font:inherit;font-size:1.3rem;letter-spacing:.3em;width:7.5em;padding:6px 10px;border:2px solid var(--line);border-radius:10px;text-transform:uppercase}
.sw-close{font-size:1.6rem;letter-spacing:.15em;line-height:1.5}
.sw-gold{color:#b8860b;font-weight:800;text-decoration:underline}
.sw-list{border-collapse:collapse;margin-top:6px}.sw-list td,.sw-list th{border:1px solid var(--line);padding:4px 10px;text-align:left}
.sw-diff{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));margin:14px 0}
.sw-diff button{font:inherit;text-align:left;border:2px solid var(--line);background:#fff;border-radius:14px;padding:12px;cursor:pointer}
.sw-diff button strong{display:block;font-size:1.05rem}
.sw-diff button:hover,.sw-diff button:focus{border-color:var(--berry)}
.sw-fly{animation:swfly 3.2s ease-in forwards}
@keyframes swfly{0%{transform:translate(-160px,60px)}100%{transform:translate(880px,-140px)}}
</style>"""

GAME_HTML = """
<section class="sw" id="sw" aria-label="Escape Santa’s Workshop game">
<div id="sw-start">
<h2 style="margin-top:0">It’s Christmas Eve, and you’re locked in!</h2>
<p>You stayed late wrapping presents and the elves locked up without you. Santa’s sleigh leaves at midnight. Explore the workshop, collect useful items and find your way through the reindeer stables to the sleigh before it goes.</p>
<p><strong>Choose your difficulty:</strong></p>
<div class="sw-diff">
<button data-diff="easy"><strong>🧝 Elf (easy)</strong>Things you can tap sparkle. Free hints. Ages 6+.</button>
<button data-diff="normal"><strong>🦌 Reindeer (normal)</strong>Find things yourself. Hints are counted. Ages 9+.</button>
<button data-diff="hard"><strong>🎅 Santa (hard)</strong>15 minutes to midnight. Each hint costs a minute. Teens and adults.</button>
</div>
<p id="sw-resume" hidden><button class="btn ghost small" id="sw-continue">Continue your saved game</button></p>
</div>
<div id="sw-play" hidden>
<div class="sw-top"><strong id="sw-room">Santa’s Workshop</strong><span><span class="timer-chip">⏱ <span id="sw-clock">00:00</span></span> <button class="btn ghost small" id="sw-hint">💡 Hint</button></span></div>
<p class="sw-goal" id="sw-goal"></p>
<div class="sw-scene" id="sw-scene"></div>
<div class="sw-look" id="sw-look" aria-label="Things to look at"></div>
<div class="sw-nav" id="sw-nav"></div>
<div class="sw-inv" id="sw-inv" aria-label="Inventory"></div>
<div class="sw-panel" id="sw-panel" aria-live="polite"><p style="margin:0">Tap anything in the picture to look at it. Tap an item in your bag, then tap something in the picture to use it.</p></div>
<p style="margin:12px 0 0;text-align:right"><button class="linkbtn" id="sw-restart" style="color:var(--muted)">Restart game</button></p>
</div>
<div id="sw-end" hidden></div>
</section>"""

GAME_JS = r"""<script>
(function(){
var NAME="Escape Santa’s Workshop", KEY="sw-save-v1";
var $=function(id){return document.getElementById(id)};
var root=$('sw'), S=null, tick=null, panelId=null;
var ITEMS={screwdriver:['🪛','Screwdriver'],key:['🗝️','Brass key'],oats:['🌾','Bag of oats'],matches:['🔥','Matches'],lantern:['🏮','Lit lantern'],carrot:['🥕','Carrot'],bells:['🔔','Sleigh bells']};
var ROOMS=['Santa’s Workshop','The Reindeer Stables','The Sleigh Yard'];
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function fresh(d){return {d:d,room:0,inv:[],sel:null,f:{},hints:0,hl:{},el:0,pen:0,done:false}}
function has(i){return S.inv.indexOf(i)>-1}
function give(i){if(!has(i))S.inv.push(i)}
function take(i){S.inv=S.inv.filter(function(x){return x!==i}); if(S.sel===i)S.sel=null}
function elapsed(){return S.el+(S.t0?Date.now()-S.t0:0)}
function fmt(ms){ms=Math.max(0,ms);var s=Math.floor(ms/1000);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}
var LIMIT=15*60*1000;
function clock(){
  if(S.d==='hard'&&!S.f.untimed){var left=LIMIT-elapsed()-S.pen*60000;$('sw-clock').textContent=fmt(left)+' to midnight';
    if(left<=0&&!S.f.late){S.f.late=1;save();showPanel('late')}}
  else $('sw-clock').textContent=fmt(elapsed());
}
// ---------- scenes ----------
function hs(id,label,shape){return '<g class="hs" data-id="'+id+'" tabindex="0" role="button" aria-label="'+label+'">'+shape+'</g>'}
function E(x,y,s,t){return '<text x="'+x+'" y="'+y+'" font-size="'+s+'" text-anchor="middle" dominant-baseline="central">'+t+'</text>'}
function svg(inner){return '<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">'+inner+'</svg>'}
function workshop(){var f=S.f;return svg(
 '<rect width="800" height="450" fill="#7d3b2f"/><rect y="0" width="800" height="18" fill="#5e2a20"/>'+
 '<g opacity=".18" stroke="#000">'+[60,140,220,300,380,460,540,620,700,780].map(function(x){return '<line x1="'+x+'" y1="18" x2="'+x+'" y2="340"/>'}).join('')+'</g>'+
 '<rect y="340" width="800" height="110" fill="#8b5a2b"/><g stroke="#6d431d" stroke-width="2">'+[370,400,430].map(function(y){return '<line x1="0" y1="'+y+'" x2="800" y2="'+y+'"/>'}).join('')+'</g>'+
 '<rect x="250" y="40" width="120" height="90" rx="6" fill="#0b1d3a" stroke="#c9a24a" stroke-width="6"/>'+E(330,70,26,'🌙')+'<circle cx="275" cy="60" r="2" fill="#fff"/><circle cx="300" cy="100" r="2" fill="#fff"/><circle cx="350" cy="110" r="1.5" fill="#fff"/><line x1="310" y1="40" x2="310" y2="130" stroke="#c9a24a" stroke-width="4"/>'+
 hs('shelf','Toy shelf','<rect class="hl" x="30" y="60" width="200" height="170" fill="#5a3518" stroke="none" rx="4"/><rect x="38" y="68" width="184" height="70" fill="#3f230e"/><rect x="38" y="148" width="184" height="72" fill="#3f230e"/>'+E(62,108,26,'🧸')+E(98,108,26,'🚂')+E(134,108,26,'🧸')+E(170,108,26,'🥁')+E(204,108,26,'🧸')+E(62,190,26,'🚂')+E(98,190,26,'🧸')+E(134,190,26,'🥁')+E(170,190,26,'🚂')+E(204,190,26,'🧸'))+
 hs('fire','Fireplace','<rect class="hl" x="400" y="180" width="160" height="160" fill="#9e3d2a" stroke="none"/><rect x="390" y="170" width="180" height="16" fill="#5e2a20"/><path d="M430 340 V250 a50 50 0 0 1 100 0 V340 Z" fill="#1c0f0a"/>'+E(480,310,40,'🔥')+E(420,205,24,'🧦')+E(540,205,24,'🧦'))+
 hs('tree','Christmas tree','<rect class="hl" x="585" y="120" width="70" height="220" fill="none" stroke="none"/><polygon points="620,120 580,200 660,200" fill="#1f6b45"/><polygon points="620,160 570,260 670,260" fill="#1a5c3b"/><polygon points="620,210 560,320 680,320" fill="#154d31"/><rect x="610" y="320" width="20" height="20" fill="#5a3518"/>'+E(620,118,22,'⭐')+'<circle cx="605" cy="240" r="7" fill="#b3263a"/><circle cx="640" cy="280" r="7" fill="#c9a24a"/><circle cx="600" cy="300" r="7" fill="#3a7bd5"/>')+
 hs('door','Door to the stables','<rect class="hl" x="680" y="120" width="105" height="220" fill="'+(f.door?'#2b1a0c':'#6d431d')+'" stroke="none" rx="4"/><rect x="694" y="150" width="78" height="22" fill="#fbf6ec" rx="3"/><text x="733" y="166" font-size="13" font-weight="700" text-anchor="middle" fill="#1d1a16">STABLES</text>'+(f.door?E(733,250,40,'🦌'):'<circle cx="765" cy="240" r="7" fill="#c9a24a"/><rect x="762" y="250" width="6" height="12" fill="#1c0f0a"/>'))+
 '<rect x="40" y="262" width="320" height="18" fill="#a0702f"/><rect x="50" y="280" width="16" height="60" fill="#7a521f"/><rect x="334" y="280" width="16" height="60" fill="#7a521f"/>'+
 hs('note','Note on the workbench','<rect class="hl" x="70" y="236" width="56" height="28" fill="#fffdf8" stroke="none" transform="rotate(-6 98 250)"/><line x1="78" y1="246" x2="118" y2="242" stroke="#999"/><line x1="78" y1="254" x2="112" y2="250" stroke="#999"/>')+
 hs('toolbox','Toolbox','<rect class="hl" x="200" y="222" width="110" height="42" fill="#b3263a" stroke="none" rx="5"/><rect x="235" y="212" width="40" height="12" fill="none" stroke="#6b1220" stroke-width="5" rx="4"/><rect x="243" y="232" width="24" height="18" fill="#c9a24a" rx="3"/>'+(f.toolbox?E(255,241,14,'✔'):''))+
 hs('panel','Panel under the workbench','<rect class="hl" x="140" y="290" width="120" height="48" fill="'+(f.panel?'#1c0f0a':'#7a521f')+'" stroke="none"/>'+(f.panel?'':'<circle cx="150" cy="300" r="3" fill="#ccc"/><circle cx="250" cy="300" r="3" fill="#ccc"/><circle cx="150" cy="328" r="3" fill="#ccc"/><circle cx="250" cy="328" r="3" fill="#ccc"/>'))
)}
function stables(){var f=S.f;return svg(
 '<rect width="800" height="450" fill="#6b4423"/><g stroke="#4e3018" stroke-width="3">'+[60,120,180,240].map(function(y){return '<line x1="0" y1="'+y+'" x2="800" y2="'+y+'"/>'}).join('')+'</g>'+
 '<rect y="340" width="800" height="110" fill="#d9b45a"/><g stroke="#b9923a">'+[20,90,170,260,330,410,500,580,660,740].map(function(x){return '<line x1="'+x+'" y1="350" x2="'+(x+30)+'" y2="440"/>'}).join('')+'</g>'+
 hs('stalls','Reindeer stalls','<rect class="hl" x="20" y="150" width="420" height="190" fill="#4e3018" stroke="none"/>'+[0,1,2,3].map(function(i){var x=30+i*104;return '<rect x="'+x+'" y="200" width="96" height="140" fill="#5c3a1c"/><rect x="'+x+'" y="200" width="96" height="10" fill="#3b230f"/><rect x="'+(x+10)+'" y="166" width="76" height="24" fill="#fbf6ec" rx="3"/><text x="'+(x+48)+'" y="183" font-size="12" font-weight="700" text-anchor="middle" fill="#1d1a16">'+['DASHER','BLITZEN','DANCER','PRANCER'][i]+'</text>'+(i===1&&!f.blitzen?'':E(x+48,280,46,'🦌'))}).join(''))+
 hs('lantern','Old lantern','<rect class="hl" x="470" y="40" width="60" height="110" fill="none" stroke="none"/><line x1="500" y1="0" x2="500" y2="70" stroke="#222" stroke-width="3"/>'+(f.lit?'<circle cx="500" cy="100" r="18" fill="#3b230f"/>':E(500,105,40,'🏮'))+(f.lit?'':''))+
 hs('bin','Feed bin','<rect class="hl" x="455" y="260" width="110" height="80" fill="#3a6b4a" stroke="none" rx="4"/><rect x="450" y="250" width="120" height="16" fill="#2c5238" rx="3"/><text x="510" y="300" font-size="14" font-weight="700" text-anchor="middle" fill="#fbf6ec">FEED</text>'+(f.bin?'':'<rect x="498" y="262" width="24" height="18" fill="#c9a24a" rx="3"/>'))+
 hs('corner','Dark corner of the hayloft','<rect class="hl" x="590" y="20" width="200" height="150" fill="'+(f.corner?'#8a6a33':'#0d0906')+'" stroke="none"/>'+(f.corner?E(690,110,40,'🌾')+E(640,120,30,'🌾'):'<text x="690" y="100" font-size="13" fill="#6b5a45" text-anchor="middle">too dark to see</text>')+'<g stroke="#7a521f" stroke-width="5"><line x1="610" y1="170" x2="620" y2="20"/><line x1="650" y1="170" x2="660" y2="20"/></g>')+
 hs('gate','Gate to the sleigh yard','<rect class="hl" x="590" y="180" width="200" height="160" fill="#2a3b55" stroke="none"/><g stroke="#8b5a2b" stroke-width="8"><line x1="600" y1="200" x2="780" y2="200"/><line x1="600" y1="260" x2="780" y2="260"/><line x1="600" y1="320" x2="780" y2="320"/><line x1="600" y1="200" x2="780" y2="320"/></g>'+E(700,230,20,'❄️'))+
 (f.blitzen?'':hs('blitzen','Blitzen the reindeer','<rect class="hl" x="600" y="250" width="180" height="90" fill="none" stroke="none"/>'+E(690,300,80,'🦌')+'<text x="690" y="250" font-size="16" text-anchor="middle">💤</text>'))
)}
function yard(){var f=S.f;return svg(
 '<rect width="800" height="450" fill="#0b1d3a"/>'+[[40,40],[120,90],[200,30],[330,70],[420,25],[520,60],[700,40],[760,110],[260,120],[600,120]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="2" fill="#fff"/>'}).join('')+
 '<circle cx="660" cy="80" r="44" fill="#f4efd8"/><circle cx="645" cy="70" r="7" fill="#e3dcbd"/>'+
 '<path d="M0 320 Q200 290 400 315 T800 305 V450 H0Z" fill="#eef4fb"/>'+
 hs('snowman','Snowman','<rect class="hl" x="30" y="150" width="140" height="190" fill="none" stroke="none"/><circle cx="100" cy="290" r="50" fill="#fff" stroke="#cfd8e3"/><circle cx="100" cy="210" r="36" fill="#fff" stroke="#cfd8e3"/><rect x="72" y="150" width="56" height="28" fill="#1d1a16"/><rect x="62" y="174" width="76" height="8" fill="#1d1a16"/><circle cx="88" cy="204" r="4" fill="#1d1a16"/><circle cx="112" cy="204" r="4" fill="#1d1a16"/>'+(f.snowman?'<polygon points="100,212 132,218 100,222" fill="#e8742a"/>':'')+'<rect x="66" y="238" width="68" height="10" fill="#b3263a"/>')+
 hs('list','Naughty and Nice list','<rect class="hl" x="200" y="190" width="100" height="150" fill="none" stroke="none"/><rect x="242" y="250" width="16" height="90" fill="#5a3518"/><rect x="205" y="200" width="90" height="60" fill="#fffdf8" stroke="#c9a24a" stroke-width="3" transform="rotate(-8 250 230)"/><text x="250" y="222" font-size="10" font-weight="700" text-anchor="middle" transform="rotate(-8 250 230)">NAUGHTY</text><text x="250" y="238" font-size="10" font-weight="700" text-anchor="middle" transform="rotate(-8 250 230)">&amp; NICE</text>')+
 '<g id="sw-sleigh">'+hs('sleigh','Santa’s sleigh','<rect class="hl" x="350" y="200" width="330" height="140" fill="none" stroke="none"/><path d="M370 230 H620 Q660 230 660 270 V300 H400 Q370 300 370 270Z" fill="#b3263a" stroke="#8f1c2d" stroke-width="4"/><path d="M360 330 H660 Q690 330 690 300" fill="none" stroke="#c9a24a" stroke-width="7"/><line x1="420" y1="300" x2="420" y2="330" stroke="#c9a24a" stroke-width="6"/><line x1="610" y1="300" x2="610" y2="330" stroke="#c9a24a" stroke-width="6"/>'+E(520,215,44,'🎁')+'<rect x="590" y="250" width="44" height="30" fill="#1d1a16" rx="4"/><text x="612" y="270" font-size="12" fill="#7CFC9A" text-anchor="middle">'+(f.fitted?'READY':'· · ·')+'</text>'+(f.fitted?E(400,250,22,'🔔'):''))+'</g>'+
 hs('sack','Sack of presents','<rect class="hl" x="700" y="250" width="90" height="90" fill="none" stroke="none"/>'+E(745,300,64,'🎁'))
)}
var SCENES=[workshop,stables,yard];
var LOOKS=[[['shelf','Toy shelf'],['note','Note'],['toolbox','Toolbox'],['panel','Panel under bench'],['fire','Fireplace'],['tree','Tree'],['door','Stables door']],
 [['stalls','Stalls'],['bin','Feed bin'],['lantern','Lantern'],['corner','Dark corner'],['blitzen','Blitzen'],['gate','Gate']],
 [['snowman','Snowman'],['list','Naughty & Nice list'],['sleigh','Sleigh'],['sack','Sack']]];
// ---------- panels ----------
function P(id){var f=S.f;switch(id){
 case 'shelf':return ['Toy shelf','The elves left some toys behind on the shelf.<div class="sw-close">🧸🚂🧸🥁🧸<br>🚂🧸🥁🚂🧸</div>'];
 case 'note':return ['A note from Elf Pepper','<em>“Toolbox code: count what’s left on the toy shelf. Trains first, then teddies, then drums. Don’t tell Santa I keep forgetting it! – Pepper”</em>'];
 case 'toolbox':return f.toolbox?['Toolbox','Empty now. You already took the screwdriver.']:['Toolbox','A red toolbox with a 3-digit lock.',{lock:'toolbox',len:3,num:1}];
 case 'panel':return f.panel?['Panel','The panel is off. Nothing else behind it.']:['Panel under the workbench','A wooden panel held on by four screws. Something rattles behind it.'];
 case 'fire':return ['Fireplace','Toasty! Two stockings hang above it, both empty. Better not search in there.'];
 case 'tree':return ['Christmas tree','A gold bauble is engraved: <em>“The sleigh leaves at midnight. Bells on, or it won’t fly!”</em>'];
 case 'door':return f.door?['Stables door','The door is unlocked. You can hear reindeer snoring.',{go:1}]:['Stables door','A heavy door marked STABLES with a brass keyhole. Locked.'];
 case 'stalls':return ['Reindeer stalls','Four nameplates. Some letters are painted gold:<div class="sw-close">DA<span class="sw-gold">S</span>HER · BLI<span class="sw-gold">T</span>ZEN · D<span class="sw-gold">A</span>NCER · P<span class="sw-gold">R</span>ANCER</div>'];
 case 'bin':return f.bin?['Feed bin','Open. You already took what was inside.']:['Feed bin','A feed bin with a 4-letter lock. A label says: <em>“Only the gold will open me.”</em>',{lock:'bin',len:4}];
 case 'lantern':return f.lit?['Lantern hook','You took the lantern.']:['Old lantern','An unlit lantern hanging from a hook. You need something to light it.'];
 case 'corner':return f.corner?['Hayloft corner','Just hay now.']:['Dark corner','It’s pitch black up here. You can’t see a thing.'];
 case 'blitzen':return ['Blitzen','Blitzen is fast asleep across the gate. A sign on his stall says: <em>“BLITZEN: OATS ONLY. Carrots give him hiccups!”</em>'];
 case 'gate':return f.blitzen?['Gate','The gate is clear. Snow is falling in the sleigh yard.',{go:2}]:['Gate','Blitzen is lying right across the gate. You can’t get past him.'];
 case 'snowman':return f.snowman?['Snowman','He looks very pleased with his new nose.']:['Snowman','A snowman with no nose. His top hat looks oddly heavy, but he won’t let go of it.'];
 case 'list':return ['Naughty and Nice list','<table class="sw-list"><tr><th>Name</th><th>Age</th><th></th></tr><tr><td>Amira</td><td>7</td><td>✅ Nice</td></tr><tr><td>Ben</td><td>5</td><td>❌ Naughty</td></tr><tr><td>Chloe</td><td>4</td><td>✅ Nice</td></tr><tr><td>Dev</td><td>8</td><td>❌ Naughty</td></tr><tr><td>Ellie</td><td>9</td><td>✅ Nice</td></tr><tr><td>Finn</td><td>6</td><td>❌ Naughty</td></tr></table><p style="margin:8px 0 0">At the bottom: <em>“LAUNCH CODE: the ages of the nice children, top to bottom.”</em></p>'];
 case 'sleigh':return f.fitted?['Santa’s sleigh','The bells are on and the keypad is glowing. Enter the 3-digit launch code.',{lock:'sleigh',len:3,num:1}]:['Santa’s sleigh','The sleigh is packed with presents. There’s an empty bell hook on the harness, and the keypad is dark. It won’t fly without its bells.'];
 case 'sack':return ['Sack of presents','A spare sack. Every present has a tag. Even the naughty children get a little something this year.'];
}}
var USE={
 panel:{screwdriver:function(){S.f.panel=1;give('key');return 'You unscrew the panel. A brass key falls out! 🗝️'}},
 door:{key:function(){S.f.door=1;take('key');return 'Click! The stables door swings open.'}},
 lantern:{matches:function(){S.f.lit=1;take('matches');give('lantern');return 'You light the lantern and take it off its hook. 🏮'}},
 corner:{lantern:function(){S.f.corner=1;give('carrot');return 'The lantern lights up the hayloft. There’s a carrot in the hay! 🥕'}},
 blitzen:{oats:function(){S.f.blitzen=1;take('oats');return 'Blitzen wakes up, munches the oats and trots back to his stall. The gate is clear!'},
          carrot:function(){return 'Blitzen sniffs it and shakes his head. The sign says oats only.'}},
 snowman:{carrot:function(){S.f.snowman=1;take('carrot');give('bells');return 'You give the snowman a carrot nose. He tips his hat in thanks and out fall Santa’s sleigh bells! 🔔'}},
 sleigh:{bells:function(){S.f.fitted=1;take('bells');return 'You hang the bells on the harness. Jingle! The keypad lights up.'}}
};
var LOCKS={toolbox:['MzUy',function(){S.f.toolbox=1;give('screwdriver');return 'The lock pops open. Inside: a screwdriver! 🪛'}],
 bin:['U1RBUg==',function(){S.f.bin=1;give('oats');give('matches');return 'The lid lifts. Inside: a bag of oats and a box of matches.'}],
 sleigh:['NzQ5',function(){finish();return ''}]};
function showPanel(id,msg){
  panelId=id;var el=$('sw-panel');
  if(id==='late'){el.innerHTML='<h3>🕛 Midnight!</h3><p>The clock struck twelve. In hard mode the sleigh would have gone, but you can keep playing without the timer.</p><div class="btn-row"><button class="btn small" id="sw-keep">Keep playing</button><button class="btn ghost small" id="sw-again">Start again</button></div>';
    $('sw-keep').onclick=function(){S.f.untimed=1;save();clock();showPanel(null)};$('sw-again').onclick=restart;return}
  if(!id){el.innerHTML='<p style="margin:0">'+(msg||'Tap anything in the picture to look at it.')+'</p>';return}
  var p=P(id),o=p[2]||{},h='<button class="close" aria-label="Close">×</button><h3>'+p[0]+'</h3><div>'+p[1]+'</div>';
  if(o.lock)h+='<div class="sw-lock"><input id="sw-code" maxlength="'+o.len+'" '+(o.num?'inputmode="numeric"':'autocapitalize="characters"')+' autocomplete="off" aria-label="Code" placeholder="'+(o.num?'000'.slice(0,o.len):'????'.slice(0,o.len))+'"><button class="btn small" id="sw-try">Try</button></div>';
  if(o.go!==undefined)h+='<p><button class="btn small" id="sw-go">Go to '+ROOMS[o.go]+' →</button></p>';
  if(S.inv.length)h+='<div class="uses"><span style="font-size:.85rem;color:var(--muted);align-self:center">Use:</span>'+S.inv.map(function(i){return '<button data-use="'+i+'">'+ITEMS[i][0]+' '+ITEMS[i][1]+'</button>'}).join('')+'</div>';
  h+='<p class="msg" id="sw-msg">'+(msg||'')+'</p>';
  el.innerHTML=h;
  el.querySelector('.close').onclick=function(){showPanel(null)};
  if(o.lock){var inp=$('sw-code');var tr=function(){var v=inp.value.trim().toUpperCase();if(!v){return}
      if(btoa(v)===LOCKS[o.lock][0]){var m=LOCKS[o.lock][1]();if(S.done)return;save();render();showPanel(id,m);$('sw-msg').className='msg good'}
      else{$('sw-msg').className='msg bad';$('sw-msg').textContent='Not quite. Try again.'}};
    $('sw-try').onclick=tr;inp.onkeydown=function(e){if(e.key==='Enter')tr()}}
  if(o.go!==undefined)$('sw-go').onclick=function(){goRoom(o.go)};
  el.querySelectorAll('[data-use]').forEach(function(b){b.onclick=function(){useItem(b.getAttribute('data-use'),id)}});
}
function useItem(item,id){
  var fn=USE[id]&&USE[id][item];var m=fn?fn():'Nothing happens when you use the '+ITEMS[item][1].toLowerCase()+' there.';
  S.sel=null;save();render();showPanel(id,m);var e=$('sw-msg');if(e)e.className='msg '+(fn?'good':'bad');
}
function tap(id){ if(S.sel){useItem(S.sel,id)} else showPanel(id) }
function goRoom(r){S.room=r;S.sel=null;save();render();showPanel(null,r===1?'You’re in the stables. Mind the reindeer!':r===2?'Brrr! You’re in the sleigh yard. The sleigh is right there!':'Back in the workshop.')}
// ---------- hints ----------
var STEPS=[
 [function(){return S.f.toolbox},'Open the toolbox.',['Read the note on the workbench.','Count the toys on the shelf: trains, then teddies, then drums.','The toolbox code is 352.']],
 [function(){return S.f.panel},'Find out what’s rattling.',['You have a screwdriver. Is anything screwed shut?','Look at the panel under the workbench.','Use the screwdriver on the panel under the workbench.']],
 [function(){return S.f.door},'Get into the stables.',['Something you found opens a door.','Use the brass key on the stables door.']],
 [function(){return S.room>0||S.f.bin},'Go through to the stables.',['Tap the open stables door and go through.']],
 [function(){return S.f.bin},'Open the feed bin.',['Read the label on the feed bin.','Look at the nameplates on the reindeer stalls. Some letters are gold.','The gold letters spell STAR.']],
 [function(){return S.f.lit},'Get some light.',['You have matches. What needs lighting?','Use the matches on the lantern.']],
 [function(){return S.f.corner},'Search the dark hayloft.',['A lit lantern helps you see in the dark.','Use the lantern on the dark corner.']],
 [function(){return S.f.blitzen},'Get Blitzen out of the way.',['Read the sign about Blitzen.','Use the bag of oats on Blitzen.']],
 [function(){return S.room>1||S.f.snowman},'Go out to the sleigh yard.',['Tap the gate and go through.']],
 [function(){return S.f.snowman},'Find Santa’s sleigh bells.',['The snowman is missing something.','Use the carrot on the snowman.']],
 [function(){return S.f.fitted},'Fit the bells to the sleigh.',['The sleigh won’t fly without its bells.','Use the sleigh bells on the sleigh.']],
 [function(){return false},'Launch the sleigh!',['The launch code is on the Naughty and Nice list.','The sign says: the ages of the nice children, top to bottom.','The launch code is 749.']]];
function step(){for(var i=0;i<STEPS.length;i++)if(!STEPS[i][0]())return i;return STEPS.length-1}
function hint(){var i=step(),L=STEPS[i][2],n=S.hl[i]||0;var t=L[Math.min(n,L.length-1)];S.hl[i]=n+1;S.hints++;if(S.d==='hard'&&!S.f.untimed)S.pen++;save();
  showPanel(null,'💡 <strong>Hint '+(Math.min(n,L.length-1)+1)+' of '+L.length+':</strong> '+t+(S.d==='hard'&&!S.f.untimed?' <em>(1 minute taken off)</em>':''));clock();render()}
// ---------- render ----------
function render(){
  root.className='sw '+S.d;['sw-look','sw-nav','sw-inv'].forEach(function(i){$(i).style.display=''});
  $('sw-room').textContent=ROOMS[S.room];
  $('sw-scene').innerHTML=SCENES[S.room]();
  $('sw-scene').querySelectorAll('.hs').forEach(function(g){var id=g.getAttribute('data-id');g.onclick=function(){tap(id)};g.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tap(id)}}});
  $('sw-look').innerHTML='<span style="font-size:.8rem;font-weight:700;color:var(--muted);align-self:center">Look at:</span>'+LOOKS[S.room].filter(function(l){return !(l[0]==='blitzen'&&S.f.blitzen)}).map(function(l){return '<button data-l="'+l[0]+'">'+l[1]+'</button>'}).join('');
  $('sw-look').querySelectorAll('button').forEach(function(b){b.onclick=function(){tap(b.getAttribute('data-l'))}});
  var nav='';if(S.room>0)nav+='<button class="btn ghost small" data-r="'+(S.room-1)+'">← '+ROOMS[S.room-1]+'</button>';
  if(S.room===0&&S.f.door||S.room===1&&S.f.blitzen)nav+='<button class="btn ghost small" data-r="'+(S.room+1)+'">'+ROOMS[S.room+1]+' →</button>';
  $('sw-nav').innerHTML=nav;$('sw-nav').querySelectorAll('button').forEach(function(b){b.onclick=function(){goRoom(+b.getAttribute('data-r'))}});
  $('sw-inv').innerHTML='<span class="lab">🎒 Bag:</span>'+(S.inv.length?S.inv.map(function(i){return '<button data-i="'+i+'" aria-pressed="'+(S.sel===i)+'">'+ITEMS[i][0]+' '+ITEMS[i][1]+'</button>'}).join(''):'<span style="font-size:.85rem;color:var(--muted)">empty</span>')+(S.sel?'<span style="font-size:.85rem;color:var(--berry);margin-left:4px">Now tap where to use it</span>':'');
  $('sw-inv').querySelectorAll('button').forEach(function(b){b.onclick=function(){var i=b.getAttribute('data-i');S.sel=S.sel===i?null:i;render()}});
  $('sw-goal').innerHTML=S.d==='easy'?'🎯 <strong>Goal:</strong> '+STEPS[step()][1]:'🎯 Reach Santa’s sleigh and launch it before midnight.';
  $('sw-hint').textContent='💡 Hint'+(S.hints?' ('+S.hints+')':'');
}
function begin(st){S=st;$('sw-start').hidden=true;$('sw-end').hidden=true;$('sw-play').hidden=false;S.t0=Date.now();
  clearInterval(tick);tick=setInterval(function(){clock()},500);render();clock();showPanel(null);save()}
function restart(){clearInterval(tick);try{localStorage.removeItem(KEY)}catch(e){}S=null;$('sw-play').hidden=true;$('sw-end').hidden=true;$('sw-start').hidden=false;$('sw-resume').hidden=true;root.className='sw'}
function finish(){
  S.done=true;S.el=elapsed();S.t0=0;clearInterval(tick);var t=fmt(S.el);
  try{localStorage.removeItem(KEY);localStorage.setItem('cer-last',JSON.stringify({game:NAME,time:t}))}catch(e){}
  $('sw-panel').innerHTML='<p style="margin:0">🔔 Jingle jingle… the sleigh is taking off!</p>';
  $('sw-scene').innerHTML=svg('<rect width="800" height="450" fill="#0b1d3a"/>'+[[40,40],[120,90],[200,30],[330,70],[420,25],[520,60],[700,40],[760,110],[260,120],[600,120]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="2" fill="#fff"/>'}).join('')+'<circle cx="560" cy="150" r="90" fill="#f4efd8"/><path d="M0 360 Q200 330 400 355 T800 345 V450 H0Z" fill="#eef4fb"/><g class="sw-fly">'+E(160,330,44,'🦌')+E(110,335,44,'🦌')+E(60,340,52,'🛷')+'</g><text x="400" y="420" font-size="26" font-weight="700" text-anchor="middle" fill="#123b30">Ho ho ho! The sleigh is away!</text>');
  ['sw-look','sw-nav','sw-inv'].forEach(function(i){$(i).style.display='none'});$('sw-goal').textContent='';
  var dn={easy:'Elf (easy)',normal:'Reindeer (normal)',hard:'Santa (hard)'}[S.d];
  var beat=S.d==='hard'&&!S.f.untimed&&(S.el+S.pen*60000)<LIMIT;
  setTimeout(function(){$('sw-panel').innerHTML='<div class="win"><h2>🎄 You escaped Santa’s Workshop!</h2><p>You got the sleigh away just in time. Christmas is saved!</p><p><span class="timer-chip">Time: '+t+'</span> <span class="timer-chip">Hints: '+S.hints+'</span> <span class="timer-chip">'+dn+'</span>'+(beat?' <span class="timer-chip">🕛 Beat midnight!</span>':'')+'</p><div class="btn-row" style="justify-content:center"><a class="btn" href="../../tools/certificate-maker/">Make your certificate</a><button class="btn ghost" id="sw-replay">Play again</button><a class="btn ghost" href="../">More games</a></div><p style="margin:14px 0 0">Enjoyed it? This game is free. <a href="https://buymeacoffee.com/freesites" target="_blank" rel="noopener">☕ Buy me a coffee</a> to help keep it that way.</p></div>';
    $('sw-replay').onclick=restart;$('sw-panel').scrollIntoView({behavior:'smooth',block:'nearest'})},1200);
}
root.querySelectorAll('[data-diff]').forEach(function(b){b.onclick=function(){begin(fresh(b.getAttribute('data-diff')))}});
$('sw-hint').onclick=hint;$('sw-restart').onclick=function(){if(S&&!S.done){showPanel(null,'Start again from the beginning? <button class="btn small" id="sw-yes">Yes, restart</button>');$('sw-yes').onclick=restart}else restart()};
try{var sv=JSON.parse(localStorage.getItem(KEY)||'null');if(sv&&!sv.done&&sv.d){$('sw-resume').hidden=false;$('sw-continue').onclick=function(){begin(sv)}}}catch(e){}
window.addEventListener('pagehide',function(){if(S&&!S.done&&S.t0){S.el=elapsed();S.t0=Date.now();save()}});
document.addEventListener('visibilitychange',function(){if(S&&!S.done&&S.t0&&document.hidden){S.el=elapsed();S.t0=Date.now();save()}});
document.getElementById('sw-walk-btn').onclick=function(){document.getElementById('sw-walk').hidden=false;this.hidden=true};
})();
</script>"""


def build():
    faq = [
        ("Is there a free online point-and-click Christmas escape game?", "Yes. Escape Santa’s Workshop is a free point-and-click Christmas escape room that plays in your web browser. You explore three illustrated rooms, collect items and use them to escape. There is no download, account or payment."),
        ("How long does Escape Santa’s Workshop take?", "Most players finish in 15–30 minutes. In Santa (hard) mode you have 15 minutes before midnight, and each hint costs a minute."),
        ("Can children play it?", "Yes. Elf (easy) mode is for ages 6 and up: everything you can tap sparkles, the next goal is always shown and hints are free. Younger children can play with an adult reading the clues aloud."),
        ("Does it work on a phone or tablet?", "Yes. Tap things in the picture to look at them, tap an item in your bag and then tap where to use it. It also works with a mouse or keyboard on a laptop."),
        ("Can we play it together over Zoom or Microsoft Teams?", "Yes. One person shares their screen and everyone else calls out what to tap. For a work Christmas party, give each team the link and compare finishing times, or see our Christmas team-building games for work."),
        ("Does the game save my progress?", "Yes. Your progress is saved in your browser, so if you close the page you can choose ‘Continue your saved game’ when you come back on the same device."),
        ("Is there a walkthrough?", "Yes. The full walkthrough is further down this page, hidden behind a button so it doesn’t spoil the game. The in-game hint button gives one small clue at a time first."),
    ]
    walk = [
        "<strong>Workshop:</strong> read Elf Pepper’s note on the workbench, then count the toys on the shelf: 3 trains, 5 teddies, 2 drums. The toolbox code is <strong>352</strong>, and inside is a screwdriver.",
        "Use the <strong>screwdriver</strong> on the panel under the workbench to find a <strong>brass key</strong>. Use the key on the stables door and go through.",
        "<strong>Stables:</strong> the gold letters on the stall nameplates (DA<b>S</b>HER, BLI<b>T</b>ZEN, D<b>A</b>NCER, P<b>R</b>ANCER) spell <strong>STAR</strong>, which opens the feed bin. Take the oats and the matches.",
        "Use the <strong>matches</strong> on the lantern, then use the <strong>lit lantern</strong> on the dark hayloft corner to find a <strong>carrot</strong>.",
        "Blitzen’s sign says oats only, so use the <strong>oats</strong> on Blitzen. He moves, and you can go through the gate.",
        "<strong>Sleigh yard:</strong> use the <strong>carrot</strong> on the snowman. He drops the <strong>sleigh bells</strong>. Use the bells on the sleigh.",
        "The Naughty and Nice list says the launch code is the ages of the nice children, top to bottom: Amira 7, Chloe 4, Ellie 9. Enter <strong>749</strong> on the sleigh keypad to escape.",
    ]
    walk_html = "".join(f"<li>{w}</li>" for w in walk)
    body = f"""
<div class="wrap narrow">
<p class="eyebrow">Play online · Free · Point and click</p>
<h1>Escape Santa’s Workshop: a free point-and-click Christmas escape room</h1>
{byline().replace("2026-11-22", "2026-12-11").replace("22 November 2026", "11 December 2026")}
<p class="answer">Escape Santa’s Workshop is a free point-and-click Christmas escape room you play in your browser. Explore three rooms (the workshop, the reindeer stables and the sleigh yard), collect and use items, crack three locks and launch Santa’s sleigh before midnight. It takes 15–30 minutes, needs no download or sign-up, and has easy, normal and hard modes for ages 6 to adult.</p>
{spec_table([("Players", "1–6 (share one screen)"), ("Ages", "6+ on easy, 9+ on normal, teens and adults on hard"), ("Time", "15–30 minutes"), ("Rooms", "3: workshop, reindeer stables, sleigh yard"), ("Works on", "Phone, tablet or computer, nothing to download"), ("Cost", "Free, no account")])}
{GAME_HTML}
<h2>How to play</h2>
<ol class="steps">
<li><strong>Choose a difficulty:</strong> Elf, Reindeer or Santa.</li>
<li><strong>Tap anything in the picture</strong> to look at it, or use the “Look at” buttons underneath.</li>
<li><strong>Pick up items</strong> as you solve things. They go into your bag.</li>
<li><strong>Tap an item in your bag, then tap where to use it.</strong> You can also use items from the “Use” buttons when you look at something.</li>
<li><strong>Crack the codes</strong> for the toolbox, the feed bin and the sleigh keypad.</li>
<li><strong>Launch the sleigh</strong>, then print a “You saved Christmas!” certificate with your time.</li>
</ol>

<h2>Difficulty levels</h2>
<table class="compare"><thead><tr><th>Mode</th><th>Best for</th><th>What changes</th></tr></thead><tbody>
<tr><td>🧝 Elf (easy)</td><td>Ages 6+, families</td><td>Things you can tap sparkle, the next goal is always shown, hints are free</td></tr>
<tr><td>🦌 Reindeer (normal)</td><td>Ages 9+</td><td>No sparkles or goals; hints are counted on your certificate</td></tr>
<tr><td>🎅 Santa (hard)</td><td>Teens, adults, office teams</td><td>15-minute countdown to midnight; each hint costs a minute</td></tr>
</tbody></table>

<h2>What’s in the game</h2>
<ul>
<li><strong>Santa’s Workshop:</strong> a toy shelf, a note from an elf, a locked toolbox and a screwed-shut panel.</li>
<li><strong>The Reindeer Stables:</strong> nameplates with gold letters, a locked feed bin, a lantern, a dark hayloft and a very sleepy Blitzen.</li>
<li><strong>The Sleigh Yard:</strong> a snowman with no nose, the Naughty and Nice list and Santa’s sleigh with its launch keypad.</li>
</ul>
<p>Puzzle types: counting, a hidden word, item combinations and reading a list carefully. No general knowledge is needed, so children and adults can play on equal terms.</p>

<h2>Playing as a family, class or team</h2>
<p>Put the game on the TV or share your screen on a video call and let everyone shout out what to tap. Teachers can run it on the classroom whiteboard on Elf mode. For a work Christmas party, play on Santa mode and compare finishing times, or see our <a href="../christmas-team-building-games/">Christmas team-building games for work</a>.</p>

<h2>Walkthrough</h2>
<p>Try the 💡 Hint button first: it gives one small clue at a time.</p>
<button class="btn ghost small" id="sw-walk-btn">Show the full walkthrough</button>
<ol id="sw-walk" hidden>{walk_html}</ol>
{faq_html(faq)}
<h2>Try next</h2>
<ul>
<li><a href="../the-missing-sleigh-key/">The Missing Sleigh Key</a>: 5 festive locks online, ages 8+</li>
<li><a href="../ten-minute-christmas-escape-room/">The 10-Minute Workshop Escape</a>: 3 quick puzzles</li>
<li><a href="../reindeer-team-race/">Reindeer Rescue: Team Race</a>: for teams with a free leaderboard</li>
<li><a href="../../printable/the-great-pudding-heist/">The Great Pudding Heist</a>: printable, hide clues round the house</li>
</ul>
</div>
{GAME_JS}"""
    schema = {"@type": ["Game", "CreativeWork"], "name": NAME, "url": DOMAIN + "/" + PATH,
              "description": "A free point-and-click Christmas escape room with three rooms, inventory items, hints and three difficulty levels.",
              "genre": ["Escape room", "Point-and-click", "Puzzle"], "gamePlatform": "Web browser",
              "isAccessibleForFree": True, "inLanguage": "en-GB", "typicalAgeRange": "6-",
              "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 6},
              "timeRequired": "PT30M", "author": {"@id": PERSON_ID}, "publisher": {"@id": DOMAIN + "/#org"},
              "image": f"{DOMAIN}/assets/og/escape-santas-workshop.png", "datePublished": "2026-12-11", "dateModified": "2026-12-11"}
    page(PATH, "Escape Santa’s Workshop: Free Online Christmas Escape Game",
         "Play Escape Santa’s Workshop free: a point-and-click Christmas escape room with 3 rooms, items to collect, hints and 3 difficulty levels. No download, ages 6+.",
         body, crumbs=[("Play online", "play-online/"), (NAME, PATH)],
         schema=[schema, faq_schema(faq)], active="Play online", extra_head=CSS,
         og_image="assets/og/escape-santas-workshop.png")
