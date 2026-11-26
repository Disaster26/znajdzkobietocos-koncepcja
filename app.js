(function(){
var b=document.body,bur=document.getElementById('burger');
bur.addEventListener('click',function(){var o=b.classList.toggle('otw');bur.setAttribute('aria-expanded',o);bur.setAttribute('aria-label',o?'Zamknij menu':'Otwórz menu')});
document.querySelectorAll('#menu a').forEach(function(a){a.addEventListener('click',function(){b.classList.remove('otw');bur.setAttribute('aria-expanded','false')})});

// tory przesuwane palcem, mysza i strzalkami
document.querySelectorAll('[data-tor]').forEach(function(t){
  var box=t.closest('section'),wst=box.querySelector('.wst'),nast=box.querySelector('.nast');
  function krok(){var k=t.firstElementChild;return k?k.getBoundingClientRect().width+parseFloat(getComputedStyle(t).columnGap||0):300}
  if(wst)wst.addEventListener('click',function(){t.scrollBy({left:-krok(),behavior:'smooth'})});
  if(nast)nast.addEventListener('click',function(){t.scrollBy({left:krok(),behavior:'smooth'})});
  var x0=0,s0=0,dn=false,ruch=false;
  t.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;dn=true;ruch=false;x0=e.clientX;s0=t.scrollLeft});
  window.addEventListener('pointermove',function(e){if(!dn)return;var d=e.clientX-x0;if(Math.abs(d)>5){ruch=true;t.classList.add('ciag')}t.scrollLeft=s0-d});
  window.addEventListener('pointerup',function(){if(!dn)return;dn=false;t.classList.remove('ciag');if(ruch){var k=krok();t.scrollTo({left:Math.round(t.scrollLeft/k)*k,behavior:'smooth'})}});
  t.addEventListener('click',function(e){if(ruch){e.preventDefault();e.stopPropagation();ruch=false}},true);
  t.addEventListener('dragstart',function(e){e.preventDefault()});
  if(t.hasAttribute('data-kropki')){
    var kr=box.querySelector('.kropki'),n=t.children.length,bt=[];
    for(var i=0;i<n;i++){(function(i){var x=document.createElement('button');x.type='button';x.setAttribute('aria-label','Zdjęcie '+(i+1)+' z '+n);x.addEventListener('click',function(){t.scrollTo({left:i*t.clientWidth,behavior:'smooth'})});kr.appendChild(x);bt.push(x)})(i)}
    function ak(){var i=Math.round(t.scrollLeft/t.clientWidth);bt.forEach(function(x,j){x.classList.toggle('on',j===i)})}
    t.addEventListener('scroll',ak,{passive:true});ak();
  }
});

// dolny pasek po przewinieciu za pierwszy ekran
var mob=document.getElementById('mob'),hero=document.getElementById('start');
if('IntersectionObserver' in window){
  new IntersectionObserver(function(e){mob.classList.toggle('widac',!e[0].isIntersecting)},{rootMargin:'-40% 0px 0px 0px'}).observe(hero);
  var m=document.querySelector('[data-mapa]');
  if(m)new IntersectionObserver(function(e,o){if(e[0].isIntersecting){var f=document.createElement('iframe');f.src=m.getAttribute('data-mapa');f.title='Mapa dojazdu do Łąkowego Zakątka';f.loading='lazy';m.innerHTML='';m.appendChild(f);o.disconnect()}},{rootMargin:'300px'}).observe(m);
}
document.getElementById('form').addEventListener('submit',function(e){e.preventDefault();document.getElementById('f-info').textContent='To podgląd strony, formularz zacznie wysyłać wiadomości na docelowej stronie.'});
var c=document.getElementById('cok');if(c)c.addEventListener('click',function(){document.getElementById('cookies').hidden=true;try{localStorage.setItem('zk-cok','1')}catch(e){}});
})();
