(function(){
  document.documentElement.classList.add('js');
  var hd=document.querySelector('header');function sc(){hd&&hd.classList.toggle('sc',scrollY>8)}addEventListener('scroll',sc,{passive:true});sc();
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('seen');io.unobserve(e.target)}})},{threshold:.1}) : null;
  document.querySelectorAll('.rv').forEach(function(el){io?io.observe(el):el.classList.add('seen')});
  var list=document.getElementById('posts'); if(!list) return;
  var q=document.getElementById('q'), empty=document.getElementById('empty'), cat='';
  function apply(){var s=(q.value||'').toLowerCase(),n=0;list.querySelectorAll('.row').forEach(function(r){var ok=(!cat||r.dataset.c===cat)&&r.dataset.s.indexOf(s)>-1;r.hidden=!ok;if(ok){n++;r.classList.add('seen')}});empty.hidden=n>0}
  document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){cat=b.dataset.c;document.querySelectorAll('.chip').forEach(function(x){x.setAttribute('aria-pressed',x===b)});apply()})});
  q.addEventListener('input',apply);
})();
