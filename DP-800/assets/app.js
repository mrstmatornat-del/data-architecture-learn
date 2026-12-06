(function(){
  /* ---- trạng thái học (localStorage, có try/catch để file:// hoặc chế độ riêng tư không làm hỏng trang) ---- */
  var KEY='dp800.v1', warned=false, BASE='Ôn tập DP-800';
  function load(){try{var o=JSON.parse(localStorage.getItem(KEY));return o&&typeof o==='object'?o:{}}catch(e){return{}}}
  var st=load(); st.done=st.done||{}; st.quiz=st.quiz||{};
  if(st.mode!=='beginner'&&st.mode!=='exam')st.mode='beginner';
  function save(){
    try{localStorage.setItem(KEY,JSON.stringify(st))}
    catch(e){
      if(warned)return; warned=true;
      var t=document.getElementById('pgtxt');
      if(t)t.insertAdjacentHTML('afterend',' <span class="lm-skip" role="status">Trình duyệt không cho lưu tiến độ</span>');
    }
  }

  /* ---- điều hướng theo hash ---- */
  var views=[].slice.call(document.querySelectorAll('.view'));
  var links=[].slice.call(document.querySelectorAll('nav a'));
  var firstRoute=true;
  function route(){
    var id=decodeURIComponent((location.hash||'').slice(1));
    var el=id?document.getElementById(id):null;
    var view=el?(el.classList.contains('view')?el:el.closest('.view')):null;
    if(!view){view=views[0];el=null;}
    views.forEach(function(v){v.classList.toggle('on',v===view)});
    var cur=id||(views[0]&&views[0].querySelector('section.ch')?views[0].querySelector('section.ch').id:'');
    links.forEach(function(a){
      a.removeAttribute('aria-current');
      var h=a.getAttribute('href').slice(1);
      if(h===cur||h===view.id)a.setAttribute('aria-current',h===cur?'page':'true');
    });
    links.forEach(function(a){
      if(!a.classList.contains('sub2'))return;
      var t=document.getElementById(a.getAttribute('href').slice(1));
      var v=t?t.closest('.view'):null;
      a.hidden=!(v&&v===view);
    });
    closePop(false);
    requestAnimationFrame(function(){
      if(el&&!el.classList.contains('view')){el.scrollIntoView({block:'start',behavior:'instant'});}
      else{window.scrollTo({top:0,behavior:'instant'});}
      var sec=el&&el.closest?el.closest('section.ch'):null;
      var h=(el&&/^H[1-6]$/.test(el.tagName))?el:((sec&&sec.querySelector('h2.t'))||view.querySelector('h1,h2.t'));
      var th=(sec&&sec.querySelector('h2.t'))||h;
      if(h){
        document.title=th.textContent.trim()+' · '+BASE;
        if(!firstRoute){h.tabIndex=-1;h.focus({preventScroll:true});}
      }
      spy();
      var c=document.querySelector('nav a[aria-current]');
      if(c&&c.scrollIntoView&&window.matchMedia('(max-width:860px)').matches)c.scrollIntoView({inline:'center',block:'nearest'});
      firstRoute=false;
    });
  }
  window.addEventListener('hashchange',route);

  /* ---- thanh bên: hiện mục con (1.a, 1.b...) của chương đang đọc ---- */
  var chSecs=[].slice.call(document.querySelectorAll('section.ch')), subs=[].slice.call(document.querySelectorAll('nav a.sub3')), tick=false;
  function spy(){
    var y=170, act=null, cur=null;
    chSecs.forEach(function(s){if(!s.offsetParent)return;var r=s.getBoundingClientRect();if(r.top<=y&&r.bottom>y)act=s;});
    if(act)[].forEach.call(act.querySelectorAll('h3[id]'),function(h){if(h.getBoundingClientRect().top<=y)cur=h.id;});
    subs.forEach(function(a){
      var on=!!act&&a.dataset.ch===act.id;
      a.classList.toggle('show',on);
      var c=on&&a.getAttribute('href')==='#'+cur;
      a.classList.toggle('cur',c);
      if(c)a.setAttribute('aria-current','location');else if(a.getAttribute('aria-current')==='location')a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){tick=false;spy()})},{passive:true});

  /* ---- tiến độ ---- */
  var secs=[].slice.call(document.querySelectorAll('.lm-done'));
  var quizzes=[].slice.call(document.querySelectorAll('.lm-quiz .qz'));
  var allQuiz=[].slice.call(document.querySelectorAll('.qz'));
  function renderProgress(){
    var d=secs.filter(function(b){return st.done[b.dataset.sec]}).length;
    var q=quizzes.filter(function(z){return st.quiz[z.dataset.id]}).length;
    var total=secs.length+quizzes.length, pct=total?Math.round((d+q)/total*100):0;
    var t=document.getElementById('pgtxt'); if(t)t.textContent=pct+'%';
    var b=document.querySelector('.pgbar');
    if(b){b.setAttribute('aria-valuenow',pct);b.setAttribute('aria-valuetext',pct+'% hoàn thành');b.firstChild.style.width=pct+'%';}
    links.forEach(function(a){
      var h=a.getAttribute('href').slice(1), ok=!!st.done[h];
      a.classList.toggle('ok',ok);
      if(!a.dataset.label)a.dataset.label=a.textContent;
      if(ok)a.setAttribute('aria-label',a.dataset.label+' (đã học)');else a.removeAttribute('aria-label');
    });
    secs.forEach(function(btn){btn.setAttribute('aria-pressed',!!st.done[btn.dataset.sec])});
  }

  /* ---- chế độ người mới / ôn thi ---- */
  function applyMode(open){
    document.documentElement.dataset.mode=st.mode;
    if(open)[].forEach.call(document.querySelectorAll('details.deep'),function(d){d.open=(st.mode==='exam')});
    var b=document.getElementById('mode');
    if(b){
      b.setAttribute('role','switch');b.setAttribute('aria-label','Chế độ Người mới');
      b.setAttribute('aria-checked',st.mode==='beginner');
      b.textContent=st.mode==='beginner'?'Chế độ Người mới: bật':'Chế độ Người mới: tắt (Ôn thi)';
    }
  }

  /* ---- quiz ---- */
  var LET='ABCDEF';
  function clearQuiz(q){
    delete q.dataset.locked;
    [].forEach.call(q.querySelectorAll('.opts li'),function(li){li.classList.remove('right','wrong');li.querySelector('button').removeAttribute('aria-disabled')});
    var w=q.querySelector('.why');if(w)w.hidden=true;
    var r=q.querySelector('.qres');if(r)r.textContent='';
  }
  function mark(q,pick,silent){
    var opts=[].slice.call(q.querySelectorAll('.opts li')), ans=+q.dataset.answer;
    if(!(pick>=0&&pick<opts.length)||!(ans>=0&&ans<opts.length)){
      if(st.quiz[q.dataset.id]){delete st.quiz[q.dataset.id];save();}
      return;
    }
    var ok=pick===ans;
    opts.forEach(function(li){li.querySelector('button').setAttribute('aria-disabled','true')});
    opts[pick].classList.add(ok?'right':'wrong');
    if(!ok)opts[ans].classList.add('right');
    q.dataset.locked='1';
    var w=q.querySelector('.why');if(w)w.hidden=false;
    q.querySelector('.qres').textContent=ok?'Đúng.':'Chưa đúng. Đáp án đúng là '+LET[ans]+'.';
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
  allQuiz.forEach(function(q){
    try{var r=st.quiz[q.dataset.id];if(r&&typeof r.pick==='number')mark(q,r.pick,true)}catch(e){}
  });

  /* ---- thuật ngữ: popover (bàn phím, screen reader, chạm) ---- */
  var G={};try{G=JSON.parse(document.getElementById('gloss').textContent)}catch(e){}
  var pop=document.createElement('div');
  pop.className='pop';pop.setAttribute('role','dialog');pop.setAttribute('aria-labelledby','pop-title');pop.tabIndex=-1;pop.hidden=true;
  document.body.appendChild(pop);
  var lastDfn=null;
  [].forEach.call(document.querySelectorAll('dfn[data-term]'),function(d){
    d.tabIndex=0;d.setAttribute('role','button');d.setAttribute('aria-haspopup','dialog');d.setAttribute('aria-expanded','false');
  });
  function closePop(back){
    if(pop.hidden)return;
    pop.hidden=true;
    if(lastDfn){lastDfn.setAttribute('aria-expanded','false');if(back)lastDfn.focus();}
  }
  function openPop(d){
    var t=G[d.dataset.term];if(!t)return;
    if(lastDfn===d&&!pop.hidden){closePop(true);return;}
    closePop(false);
    lastDfn=d;d.setAttribute('aria-expanded','true');
    pop.textContent='';
    var b=document.createElement('b');b.id='pop-title';b.textContent=t.t;
    var p=document.createElement('p');p.textContent=t.d;
    pop.appendChild(b);pop.appendChild(p);
    if(t.u){var a=document.createElement('a');a.href=t.u;a.target='_blank';a.rel='noopener';a.textContent='Tài liệu Microsoft Learn ↗';pop.appendChild(a);pop.appendChild(document.createTextNode(' · '));}
    var g=document.createElement('a');g.href='#g-'+d.dataset.term;g.textContent='Bảng thuật ngữ';g.addEventListener('click',function(){closePop(false)});pop.appendChild(g);
    var x=document.createElement('button');x.type='button';x.className='lnk pop-x';x.textContent='Đóng';x.addEventListener('click',function(){closePop(true)});
    pop.appendChild(document.createTextNode(' · '));pop.appendChild(x);
    pop.style.left='0';pop.style.top='0';pop.hidden=false;
    if(!window.matchMedia('(max-width:600px)').matches){
      var r=d.getBoundingClientRect();
      pop.style.top=(window.scrollY+r.bottom+6)+'px';
      pop.style.left=Math.max(8,Math.min(window.scrollX+r.left,document.documentElement.clientWidth-pop.offsetWidth-8))+'px';
    }
    if(!window.matchMedia('(pointer:coarse)').matches)pop.focus();
  }
  pop.addEventListener('focusout',function(e){
    if(e.relatedTarget&&!pop.contains(e.relatedTarget)&&e.relatedTarget!==lastDfn)closePop(false);
  });

  /* ---- tìm kiếm (index dựng lúc chạy từ nội dung chương, không cần server) ---- */
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d')}
  var idx=[].map.call(document.querySelectorAll('section.ch'),function(s){
    var h=s.querySelector('h2.t');return{id:s.id,t:h?h.textContent:s.id,x:norm(s.textContent)};
  });
  var qi=document.getElementById('sq'), out=document.getElementById('sres');
  if(out){out.setAttribute('role','status');out.setAttribute('aria-live','polite');out.removeAttribute('aria-label');}
  if(qi){
    qi.addEventListener('input',function(){
      var q=norm(qi.value.trim());out.textContent='';if(q.length<2)return;
      var n=0;
      idx.forEach(function(r){
        var p=r.x.indexOf(q);if(p<0||n>=8)return;n++;
        var a=document.createElement('a');a.href='#'+r.id;a.textContent=r.t;
        a.addEventListener('click',function(){out.textContent='';qi.value=''});
        out.appendChild(a);
      });
      var e=document.createElement('span');e.className=n?'sr':'sub';e.textContent=n?(n+' kết quả'):'Không thấy kết quả';
      out.insertBefore(e,out.firstChild);
    });
    qi.addEventListener('keydown',function(e){if(e.key==='Escape'){qi.value='';out.textContent='';}});
  }
  var gq=document.getElementById('glq');
  if(gq)gq.addEventListener('input',function(){
    var q=norm(gq.value.trim());
    [].forEach.call(document.querySelectorAll('.gl'),function(g){g.hidden=q&&norm(g.textContent).indexOf(q)<0});
  });

  /* ---- sự kiện chung ---- */
  document.addEventListener('click',function(e){
    var d=e.target.closest('dfn[data-term]');
    if(d){openPop(d);return;}
    if(!e.target.closest('.pop'))closePop(false);
    var b=e.target.closest('.lm-done');
    if(b){st.done[b.dataset.sec]=!st.done[b.dataset.sec];save();renderProgress();return;}
    var o=e.target.closest('.qz .opts button');
    if(o){var q=o.closest('.qz');if(q.dataset.locked)return;
      var lis=[].slice.call(q.querySelectorAll('.opts li'));mark(q,lis.indexOf(o.parentNode));return;}
    var rs=e.target.closest('.qreset');
    if(rs){
      var sc=rs.dataset.scope;
      var group=[].slice.call(document.querySelectorAll('.qz[data-id^="'+sc+'"]'));
      group.forEach(function(q){delete st.quiz[q.dataset.id];clearQuiz(q)});
      save();renderProgress();score();
      var f=group[0]&&group[0].querySelector('.opts button');if(f)f.focus();
      return;
    }
    if(e.target.id==='pgreset'){if(confirm('Xóa toàn bộ tiến độ và kết quả tự kiểm tra trên trình duyệt này?')){st={done:{},quiz:{},mode:st.mode};save();allQuiz.forEach(clearQuiz);renderProgress();score();}return;}
    if(e.target.id==='mode'){st.mode=st.mode==='beginner'?'exam':'beginner';save();applyMode(true);return;}
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape')closePop(true);
    if((e.key==='Enter'||e.key===' ')&&e.target.matches&&e.target.matches('dfn[data-term]')){e.preventDefault();openPop(e.target);}
    var tag=(document.activeElement||{}).tagName||'';
    if(e.key==='/'&&qi&&!e.ctrlKey&&!e.altKey&&!e.metaKey&&!/^(INPUT|TEXTAREA|SELECT)$/.test(tag)&&!(document.activeElement&&document.activeElement.isContentEditable)){
      e.preventDefault();qi.focus();
    }
  });

  /* ---- in ấn: mở hết phần gập để không mất nội dung ---- */
  window.addEventListener('beforeprint',function(){[].forEach.call(document.querySelectorAll('details'),function(d){d.dataset.was=d.open?'1':'';d.open=true})});
  window.addEventListener('afterprint',function(){[].forEach.call(document.querySelectorAll('details'),function(d){d.open=!!d.dataset.was})});

  route();
  applyMode(true);
  renderProgress();
  score();
})();

/* nút Chép cho khối code (textContent bỏ thẻ tô màu nên chép ra T-SQL sạch; có phương án dự phòng cho file://) */
(function(){
  [].forEach.call(document.querySelectorAll('pre[data-lang]'),function(p){
    var b=document.createElement('button');b.type='button';b.className='cp';b.textContent='Chép';
    b.setAttribute('aria-label','Chép đoạn code '+p.getAttribute('data-lang'));
    b.onclick=function(){
      var t=p.querySelector('code').textContent;
      var say=function(m){b.textContent=m;st.textContent=m;setTimeout(function(){b.textContent='Chép';st.textContent=''},2000)};
      var fb=function(){var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}a.remove();say(ok?'Đã chép ✓':'Không chép được, hãy bôi đen rồi Ctrl+C')};
      if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(function(){say('Đã chép ✓')},fb)}else{fb()}
    };
    var st=document.createElement('span');st.className='sr-only';st.setAttribute('role','status');
    p.appendChild(b);p.appendChild(st);
  });
})();
