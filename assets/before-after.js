(function(){
  var PEAKS={suno:{"before":[16,11,13,12,11,15,12,9,12,13,38,20,33,31,23,37,27,27,27,29,36,29,22,41,20,36,28,22,35,33,38,40,39,44,41,44,18,13,15,14,16,42,30,39,32,14,48,51,45,46,40,43,42,45,42,44,45,38,43,49,45,49,37,43,46,25,31,32,15,44,13,33,40,17,43,21,16,46,41,50,39,46,46,40,46,36,49,35,13,11,13,15,42,33,38,47,23,43,47,49,54,57,39,37,45,48,47,50,40,47,53,40,56,43,44,47,39,12,57,40,48,51,41,48,33,38,23,10,5,44,42,48,48,49,51,41,51,61,52,64,54,57,59,47,9,61,51,60,41,5,46,37,41,34,47,43,17,38,22,11],"after":[13,19,20,19,18,17,24,21,21,21,78,87,84,88,89,70,70,65,65,65,67,90,86,86,86,78,66,65,65,66,58,90,84,81,90,85,19,20,22,24,22,86,88,82,81,12,54,71,63,66,55,78,98,100,72,92,90,77,79,70,78,83,97,94,86,64,44,53,57,58,57,58,64,63,68,51,41,67,80,75,52,66,90,95,96,94,97,47,19,21,22,21,75,91,94,86,59,48,72,79,70,76,60,95,95,87,95,94,63,82,68,76,73,72,78,90,79,6,85,85,80,91,87,65,71,63,67,20,13,61,94,98,88,93,89,74,78,69,85,77,68,83,88,80,8,63,70,69,62,13,83,87,83,88,90,53,21,21,19,4]},hiphop:{"before":[94,54,40,32,35,36,32,34,36,21,57,82,69,20,74,39,41,53,43,34,21,36,59,83,26,42,24,46,82,71,38,30,40,72,86,47,41,30,45,79,76,28,41,17,22,23,44,39,61,38,54,55,45,63,44,43,95,81,27,79,37,35,63,42,36,17,39,49,60,40,68,33,44,74,49,40,77,43,72,87,54,60,49,45,60,50,38,42,22,29,93,65,22,40,39,40,32,49,51,26,44,88,75,25,74,34,36,60,42,35,21,48,51,82,40,35,23,41,78,76,26,37,39,59,86,55,36,21,41,72,83,27,33,17,61,59,47,22,66,37,43,60,44,54,54,40,89,89,32,82,27,43,70,45,41,24,35,12,1,0],"after":[79,66,53,31,49,50,45,47,49,15,59,86,83,21,82,50,52,50,62,49,22,52,69,88,23,52,20,57,88,77,48,32,53,74,87,63,51,25,55,87,87,24,52,17,18,16,64,51,64,52,64,56,61,70,43,55,100,91,26,88,51,47,65,62,51,20,54,73,79,46,78,33,54,74,63,34,79,53,79,88,66,67,52,55,71,66,31,52,21,26,84,72,21,40,52,53,31,65,54,25,54,88,88,27,82,42,47,68,62,51,23,58,64,80,53,50,23,55,86,83,26,52,53,66,87,71,50,20,53,81,92,28,49,20,74,74,69,22,75,50,55,59,63,63,52,52,93,97,27,88,23,53,76,63,52,23,52,13,2,0]},acoustic:{"before":[44,62,60,56,66,40,36,19,36,51,40,37,86,34,35,24,83,100,44,61,67,55,59,55,75,49,58,74,70,57,50,29,48,41,51,62,66,37,31,36,42,48,55,53,45,42,52,53,44,52,63,44,90,46,43,44,48,49,45,24,40,52,38,26,48,69,38,26,36,35,46,58,44,30,51,38,37,48,42,43,60,57,53,29,59,71,89,52,46,57,54,63,64,72,54,42,72,60,78,30,64,98,46,36,36,92,67,40,51,63,44,37,39,68,42,40,33,42,55,49,76,64,51,40,44,46,58,56,40,33,64,38,33,6,25,37,89,40,52,39,58,51,53,47,52,36,45,33,11,3,55,57,59,59,71,28,13,43,10,0],"after":[29,40,38,36,44,27,21,14,26,38,35,42,52,45,44,42,53,50,33,46,54,51,40,44,57,47,47,57,52,44,34,41,44,31,46,53,47,43,37,42,41,36,45,45,41,44,42,47,50,51,49,38,52,54,48,40,37,44,37,42,45,51,44,28,44,48,44,44,44,44,34,37,32,22,32,24,21,36,29,35,48,44,44,43,53,55,53,37,43,52,53,49,48,57,50,41,58,50,46,36,49,57,38,39,41,50,53,45,40,50,38,39,48,50,45,41,31,48,50,46,52,43,46,46,45,46,53,40,47,41,49,52,36,9,28,42,56,49,46,46,50,49,47,42,43,30,25,21,11,8,40,38,36,37,47,26,15,36,16,3]}};
  function fmt(t){if(!isFinite(t))return '0:00';var m=Math.floor(t/60),s=Math.floor(t%60);return m+':'+(s<10?'0':'')+s;}
  function track(name,params){try{if(window.gtag)window.gtag('event',name,params||{});}catch(e){}}
  var players=[];
  document.querySelectorAll('[data-ab]').forEach(function(box){
    var a={before:box.querySelector('audio[data-ab-src="before"]'),after:box.querySelector('audio[data-ab-src="after"]')};
    var btn=box.querySelector('[data-ab-play]'),bar=box.querySelector('[data-ab-bar]'),fill=box.querySelector('[data-ab-fill]'),
        cur=box.querySelector('[data-ab-cur]'),dur=box.querySelector('[data-ab-dur]'),tabs=box.querySelectorAll('[data-ab-tab]'),
        trackBtns=box.querySelectorAll('[data-ab-track]'),genre=box.querySelector('.ab-genre'),work=box.querySelector('.ab-work');
    var active='before',playing=false,started=false,key=box.dataset.ab;
    var cv=document.createElement('canvas');cv.className='ab-wave';cv.setAttribute('aria-hidden','true');bar.appendChild(cv);
    var ctx=cv.getContext&&cv.getContext('2d');if(ctx)box.classList.add('has-wave');var raf=0;
    function el(){return a[active];}
    function draw(){
      var peaks=PEAKS[key];if(!ctx||!peaks)return;var e=el(),w=bar.clientWidth,h=bar.clientHeight,d=window.devicePixelRatio||1;
      if(!w||!h)return;
      if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d);}
      ctx.setTransform(d,0,0,d,0,0);ctx.clearRect(0,0,w,h);
      var pk=peaks[active],n=pk.length,step=w/n,bw=Math.max(1.5,step*0.55),prog=e.duration?e.currentTime/e.duration:0;
      for(var i=0;i<n;i++){var v=Math.max(0.08,pk[i]/100),bh=v*h;ctx.fillStyle=(i+0.5)/n<=prog?'#ff8a3d':(active==='after'?'#5a5a5a':'#444');ctx.fillRect(i*step,(h-bh)/2,bw,bh);}
    }
    function loop(){draw();if(playing)raf=requestAnimationFrame(loop);}
    window.addEventListener('resize',draw);
    function setUI(){
      box.classList.toggle('is-playing',playing);
      btn.setAttribute('aria-label',playing?btn.dataset.labelPause:btn.dataset.labelPlay);
      tabs.forEach(function(t){var on=t.dataset.abTab===active;t.classList.toggle('is-active',on);t.setAttribute('aria-pressed',String(on));});
      trackBtns.forEach(function(t){var on=t.dataset.abTrack===key;t.classList.toggle('is-active',on);t.setAttribute('aria-pressed',String(on));});
      box.dataset.state=active;
    }
    function tick(){var e=el();if(e.duration){fill.style.width=(e.currentTime/e.duration*100)+'%';dur.textContent=fmt(e.duration);}cur.textContent=fmt(e.currentTime);if(e.duration){bar.setAttribute('aria-valuemin','0');bar.setAttribute('aria-valuemax',String(Math.round(e.duration)));bar.setAttribute('aria-valuenow',String(Math.round(e.currentTime)));bar.setAttribute('aria-valuetext',fmt(e.currentTime));}if(!playing)draw();}
    ['before','after'].forEach(function(k){
      a[k].addEventListener('timeupdate',function(){if(k===active)tick();});
      a[k].addEventListener('loadedmetadata',function(){if(k===active)tick();});
      a[k].addEventListener('ended',function(){if(k===active){playing=false;setUI();draw();}});
    });
    players.push({box:box,stop:function(){if(playing){el().pause();playing=false;setUI();draw();}}});
    function play(){players.forEach(function(o){if(o.box!==box)o.stop();});var p=el().play();if(p&&p.catch)p.catch(function(){});playing=true;cancelAnimationFrame(raf);loop();}
    btn.addEventListener('click',function(){
      if(!started){started=true;['before','after'].forEach(function(k){if(k!==active&&a[k].readyState<1){a[k].preload='auto';a[k].load();}});track('before_after_play',{track:key});}
      if(playing){el().pause();playing=false;}else{play();}
      setUI();
    });
    tabs.forEach(function(t){t.addEventListener('click',function(){
      var next=t.dataset.abTab;if(next===active)return;
      var from=el(),time=from.currentTime;from.pause();
      active=next;var to=el();
      var go=function(){try{to.currentTime=time;}catch(e){}if(playing&&active===next){var p=to.play();if(p&&p.catch)p.catch(function(){});}tick();};
      if(to.readyState>=1){go();}else{to.addEventListener('loadedmetadata',go,{once:true});to.preload='auto';to.load();}
      setUI();tick();draw();track('before_after_switch',{track:key,to:next});
    });});
    trackBtns.forEach(function(t){t.addEventListener('click',function(){
      var next=t.dataset.abTrack;if(next===key)return;
      a.before.pause();a.after.pause();playing=false;key=next;box.dataset.ab=next;
      a.before.src=t.dataset.before;a.after.src=t.dataset.after;a.before.preload='metadata';a.after.preload=started?'auto':'none';
      a.before.load();if(started)a.after.load();
      if(genre)genre.textContent=t.dataset.genre;if(work)work.textContent=t.dataset.work;
      dur.textContent=t.dataset.dur||'0:00';cur.textContent='0:00';fill.style.width='0';
      setUI();draw();track('before_after_track',{track:next});
    });});
    // Seek: tap, click or drag with finger/mouse anywhere on the waveform.
    bar.setAttribute('role','slider');bar.setAttribute('tabindex','0');bar.setAttribute('aria-label','Seek');
    var drag=false;
    function frac(ev){var r=bar.getBoundingClientRect();return Math.min(1,Math.max(0,(ev.clientX-r.left)/r.width));}
    function seekTo(f){
      var e=el();
      var apply=function(){try{e.currentTime=f*e.duration;}catch(x){}tick();draw();};
      if(e.duration){apply();}else{e.addEventListener('loadedmetadata',apply,{once:true});e.preload='auto';e.load();}
    }
    bar.addEventListener('pointerdown',function(ev){
      if(ev.button&&ev.button!==0)return;drag=true;
      try{bar.setPointerCapture(ev.pointerId);}catch(x){}
      seekTo(frac(ev));ev.preventDefault();
    });
    bar.addEventListener('pointermove',function(ev){if(drag)seekTo(frac(ev));});
    function end(ev){if(!drag)return;drag=false;try{bar.releasePointerCapture(ev.pointerId);}catch(x){}track('before_after_seek',{track:key});}
    bar.addEventListener('pointerup',end);bar.addEventListener('pointercancel',end);
    bar.addEventListener('keydown',function(ev){
      var e=el();if(!e.duration)return;var d=0;
      if(ev.key==='ArrowRight')d=5;else if(ev.key==='ArrowLeft')d=-5;else return;
      ev.preventDefault();e.currentTime=Math.min(e.duration,Math.max(0,e.currentTime+d));tick();draw();
    });
    setUI();draw();
  });
})();
