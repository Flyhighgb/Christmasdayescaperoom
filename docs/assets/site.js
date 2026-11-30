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
  var KEY='cer-consent', AD='https://bicea.org/21/af6b885ea396346909e7a36ef95cd8ab';
  var bar=document.getElementById('consent'), slot=document.querySelector('.ad-slot');
  function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  var loaded=false;
  function loadAd(){
    if(loaded||!slot)return; loaded=true; slot.hidden=false;
    var sc=document.createElement('script'); sc.async=true; sc.src=AD;
    sc.setAttribute('data-cfasync','false'); sc.setAttribute('fetchpriority','high');
    slot.appendChild(sc);
    // Social Bar (Adsterra), appended at the end of the body
    var sb=document.createElement('script'); sb.src='https://bicea.org/14/5ec64358a6a2d20eb7f284fc9aeff55b';
    sb.setAttribute('data-cfasync','false'); document.body.appendChild(sb);
    // In-content 300x250 banner, rendered in its own frame
    var inl=document.querySelector('.ad-inline');
    if(inl){
      inl.hidden=false;
      var f=document.createElement('iframe');
      f.width=300; f.height=250; f.title='Advertisement'; f.loading='lazy'; f.setAttribute('scrolling','no');
      f.style.border='0';
      f.srcdoc='<!DOCTYPE html><html><body style="margin:0">'+
        '<script>atOptions={"key":"f41daf3c11e4b6e538707a3f13f43d85","format":"iframe","height":250,"width":300,"params":{}};<\/script>'+
        '<script data-cfasync="false" src="https://bicea.org/22/f41daf3c11e4b6e538707a3f13f43d85"><\/script></body></html>';
      inl.querySelector('.ad-inline-box').appendChild(f);
    }
  }
  function apply(v){
    if(v==='yes'){loadAd()}
    else{ if(slot){slot.hidden=true} var i2=document.querySelector('.ad-inline'); if(i2){i2.hidden=true} }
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
