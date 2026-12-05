(function(){
  /* ---- trạng thái học (localStorage, có try/catch để file:// hoặc chế độ riêng tư không làm hỏng trang) ---- */
  var KEY='ab100.v1', warned=false;
  function load(){try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return{}}}
  var st=load(); st.done=st.done||{}; st.quiz=st.quiz||{}; st.mode=st.mode||'beginner';
  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){if(!warned){warned=true;var t=document.getElementById('pgtxt');if(t)t.title='Trình duyệt không cho lưu tiến độ'}}}

  /* ---- điều hướng theo hash ---- */
  var views=[].slice.call(document.querySelectorAll('.view'));
  var links=[].slice.call(document.querySelectorAll('nav a'));
  function route(){
    var id=decodeURIComponent((location.hash||'').slice(1));
    var el=id?document.getElementById(id):null;
    var view=el?(el.classList.contains('view')?el:el.closest('.view')):null;
    if(!view){view=views[0];el=null;}
    views.forEach(function(v){v.classList.toggle('on',v===view)});
    links.forEach(function(a){a.removeAttribute('aria-current');if(a.getAttribute('href')==='#'+(id||'tong-quan'))a.setAttribute('aria-current','page');});
    links.forEach(function(a){
      if(!a.classList.contains('sub2'))return;
      var t=document.getElementById(a.getAttribute('href').slice(1));
      var v=t?t.closest('.view'):null;
      a.hidden=!(v&&v===view);
    });
    requestAnimationFrame(function(){
      if(el&&!el.classList.contains('view')){el.scrollIntoView({block:'start',behavior:'instant'});}
      else{window.scrollTo({top:0,behavior:'instant'});}
    });
  }
  window.addEventListener('hashchange',route);
  route();

  /* ---- tiến độ ---- */
  var secs=[].slice.call(document.querySelectorAll('.lm-done'));
  var quizzes=[].slice.call(document.querySelectorAll('.lm-quiz .qz'));
  var allQuiz=[].slice.call(document.querySelectorAll('.qz'));
  function renderProgress(){
    var d=secs.filter(function(b){return st.done[b.dataset.sec]}).length;
    var q=quizzes.filter(function(z){return st.quiz[z.dataset.id]}).length;
    var total=secs.length+quizzes.length, pct=total?Math.round((d+q)/total*100):0;
    var t=document.getElementById('pgtxt'); if(t)t.textContent=pct+'%';
    var b=document.querySelector('.pgbar'); if(b){b.setAttribute('aria-valuenow',pct);b.firstChild.style.width=pct+'%';}
    links.forEach(function(a){var h=a.getAttribute('href').slice(1);a.classList.toggle('ok',!!st.done[h])});
    secs.forEach(function(btn){var o=!!st.done[btn.dataset.sec];btn.setAttribute('aria-pressed',o);btn.textContent=o?'Đã học':'Đánh dấu đã học'});
  }

  /* ---- chế độ người mới / ôn thi ---- */
  function applyMode(){
    document.documentElement.dataset.mode=st.mode;
    [].forEach.call(document.querySelectorAll('details.deep'),function(d){d.open=(st.mode==='exam')});
    var b=document.getElementById('mode');
    if(b){b.textContent='Chế độ: '+(st.mode==='beginner'?'Người mới':'Ôn thi');b.setAttribute('aria-pressed',st.mode==='beginner');}
  }

  /* ---- quiz ---- */
  function mark(q,pick,silent){
    var opts=[].slice.call(q.querySelectorAll('.opts li')), ans=+q.dataset.answer, ok=pick===ans;
    opts.forEach(function(li){li.querySelector('button').disabled=true});
    opts[pick].classList.add(ok?'right':'wrong');
    if(!ok)opts[ans].classList.add('right');
    q.dataset.locked='1';
    q.querySelector('.why').hidden=false;
    q.querySelector('.qres').textContent=ok?'Đúng':'Chưa đúng, đáp án đúng được tô xanh';
    if(!silent){st.quiz[q.dataset.id]={ok:ok,pick:pick};save();renderProgress();}
    score();
  }
  function score(){
    [].forEach.call(document.querySelectorAll('.qscore'),function(s){
      var qs=[].slice.call(document.querySelectorAll('.qz[data-id^="'+s.dataset.scope+'"]'));
      var ok=qs.filter(function(q){var r=st.quiz[q.dataset.id];return r&&r.ok}).length;
      var n=qs.filter(function(q){return st.quiz[q.dataset.id]}).length;
      s.textContent=n?('Đã làm '+n+'/'+qs.length+', đúng '+ok):'';
    });
  }
  allQuiz.forEach(function(q){var r=st.quiz[q.dataset.id];if(r&&typeof r.pick==='number')mark(q,r.pick,true)});

  /* ---- thuật ngữ: popover khi bấm hoặc nhấn Enter ---- */
  var G={};try{G=JSON.parse(document.getElementById('gloss').textContent)}catch(e){}
  var pop=document.createElement('div');pop.className='pop';pop.setAttribute('role','dialog');pop.setAttribute('aria-label','Giải thích thuật ngữ');pop.hidden=true;document.body.appendChild(pop);
  [].forEach.call(document.querySelectorAll('dfn[data-term]'),function(d){d.tabIndex=0;d.setAttribute('role','button')});
  function openPop(d){
    var t=G[d.dataset.term];if(!t)return;
    pop.textContent='';
    var b=document.createElement('b');b.textContent=t.t;
    var p=document.createElement('p');p.textContent=t.d;
    pop.appendChild(b);pop.appendChild(p);
    if(t.u){var a=document.createElement('a');a.href=t.u;a.target='_blank';a.rel='noopener';a.textContent='Tài liệu Microsoft Learn ↗';pop.appendChild(a);pop.appendChild(document.createTextNode(' · '));}
    var g=document.createElement('a');g.href='#g-'+d.dataset.term;g.textContent='Bảng thuật ngữ';g.addEventListener('click',function(){pop.hidden=true});pop.appendChild(g);
    pop.hidden=false;
    var r=d.getBoundingClientRect();
    pop.style.top=(window.scrollY+r.bottom+6)+'px';
    pop.style.left=Math.max(8,Math.min(window.scrollX+r.left,document.documentElement.clientWidth-pop.offsetWidth-8))+'px';
  }

  /* ---- tìm kiếm (index dựng lúc chạy từ nội dung chương, không cần server) ---- */
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d')}
  var idx=[].map.call(document.querySelectorAll('section.ch'),function(s){
    var h=s.querySelector('h2.t');return{id:s.id,t:h?h.textContent:s.id,x:norm(s.textContent)};
  });
  var qi=document.getElementById('sq'), out=document.getElementById('sres');
  if(qi)qi.addEventListener('input',function(){
    var q=norm(qi.value.trim());out.textContent='';if(q.length<2)return;
    var n=0;
    idx.forEach(function(r){
      var p=r.x.indexOf(q);if(p<0||n>=8)return;n++;
      var a=document.createElement('a');a.href='#'+r.id;a.textContent=r.t;
      a.addEventListener('click',function(){out.textContent='';qi.value=''});
      out.appendChild(a);
    });
    if(!n){var e=document.createElement('span');e.className='sub';e.textContent='Không thấy kết quả';out.appendChild(e);}
  });
  var gq=document.getElementById('glq');
  if(gq)gq.addEventListener('input',function(){
    var q=norm(gq.value.trim());
    [].forEach.call(document.querySelectorAll('.gl'),function(g){g.hidden=q&&norm(g.textContent).indexOf(q)<0});
  });

  /* ---- sự kiện chung ---- */
  document.addEventListener('click',function(e){
    var d=e.target.closest('dfn[data-term]');
    if(d){openPop(d);return;}
    if(!e.target.closest('.pop'))pop.hidden=true;
    var b=e.target.closest('.lm-done');
    if(b){st.done[b.dataset.sec]=!st.done[b.dataset.sec];save();renderProgress();return;}
    var o=e.target.closest('.qz .opts button');
    if(o){var q=o.closest('.qz');if(q.dataset.locked)return;
      var lis=[].slice.call(q.querySelectorAll('.opts li'));mark(q,lis.indexOf(o.parentNode));return;}
    var rs=e.target.closest('.qreset');
    if(rs){var sc=rs.dataset.scope;Object.keys(st.quiz).forEach(function(k){if(k.indexOf(sc)===0&&/^p[0-9]/.test(k))delete st.quiz[k]});save();location.reload();return;}
    if(e.target.id==='pgreset'){if(confirm('Xóa toàn bộ tiến độ và kết quả tự kiểm tra trên trình duyệt này?')){st={done:{},quiz:{},mode:st.mode};save();location.reload();}return;}
    if(e.target.id==='mode'){st.mode=st.mode==='beginner'?'exam':'beginner';save();applyMode();return;}
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape')pop.hidden=true;
    if((e.key==='Enter'||e.key===' ')&&e.target.matches&&e.target.matches('dfn[data-term]')){e.preventDefault();openPop(e.target);}
    if(e.key==='/'&&qi&&!/^(INPUT|TEXTAREA)$/.test((document.activeElement||{}).tagName||'')){e.preventDefault();qi.focus();}
  });

  applyMode();
  renderProgress();
  score();
})();
