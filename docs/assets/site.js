// Shared site behaviour
(function(){
  var btn=document.querySelector('.menu-btn'), nav=document.querySelector('.nav');
  if(btn&&nav){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)})}
  // Print buttons: fall back gracefully where printing is blocked
  document.querySelectorAll('[data-print]').forEach(function(b){
    b.addEventListener('click',function(){
      try{window.print()}catch(e){}
      var n=document.getElementById('print-note'); if(n){n.hidden=false}
    });
  });
  var y=document.getElementById('year'); if(y){y.textContent=new Date().getFullYear()}
})();

// Cookie consent: the ad only loads after a visitor accepts
(function(){
  var KEY='cer-consent', AD='https://bicea.org/21/af6b885ea396346909e7a36ef95cd8ab', POP='https://afders.org/1/42321ac58a84649af5096c5572dabf2c';
  var bar=document.getElementById('consent'), slot=document.querySelector('.ad-slot');
  function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  var loaded=false;
  function loadAd(){
    if(loaded||!slot)return; loaded=true; slot.hidden=false;
    var sc=document.createElement('script'); sc.async=true; sc.src=AD;
    sc.setAttribute('data-cfasync','false'); sc.setAttribute('fetchpriority','high');
    slot.appendChild(sc);
    var pu=document.createElement('script'); pu.src=POP; pu.setAttribute('data-cfasync','false');
    document.body.appendChild(pu);
  }
  function apply(v){
    if(v==='yes'){loadAd()}
    else if(slot){slot.hidden=true}
  }
  if(bar){
    bar.querySelectorAll('[data-consent]').forEach(function(b){
      b.addEventListener('click',function(){
        var v=b.getAttribute('data-consent'), prev=get(); set(v); bar.hidden=true;
        if(v==='no'&&prev==='yes'){location.reload()} else {apply(v)}
      });
    });
  }
  document.querySelectorAll('[data-consent-open]').forEach(function(b){
    b.addEventListener('click',function(){if(bar){bar.hidden=false}});
  });
  var c=get();
  if(c){apply(c)} else if(bar){bar.hidden=false}
})();
