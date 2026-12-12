(function(){
  var PEAKS={hiphop:{"before":[94,54,40,32,35,36,32,34,36,21,57,82,69,20,74,39,41,53,43,34,21,36,59,83,26,42,24,46,82,71,38,30,40,72,86,47,41,30,45,79,76,28,41,17,22,23,44,39,61,38,54,55,45,63,44,43,95,81,27,79,37,35,63,42,36,17,39,49,60,40,68,33,44,74,49,40,77,43,72,87,54,60,49,45,60,50,38,42,22,29,93,65,22,40,39,40,32,49,51,26,44,88,75,25,74,34,36,60,42,35,21,48,51,82,40,35,23,41,78,76,26,37,39,59,86,55,36,21,41,72,83,27,33,17,61,59,47,22,66,37,43,60,44,54,54,40,89,89,32,82,27,43,70,45,41,24,35,12,1,0],"after":[79,66,53,31,49,50,45,47,49,15,59,86,83,21,82,50,52,50,62,49,22,52,69,88,23,52,20,57,88,77,48,32,53,74,87,63,51,25,55,87,87,24,52,17,18,16,64,51,64,52,64,56,61,70,43,55,100,91,26,88,51,47,65,62,51,20,54,73,79,46,78,33,54,74,63,34,79,53,79,88,66,67,52,55,71,66,31,52,21,26,84,72,21,40,52,53,31,65,54,25,54,88,88,27,82,42,47,68,62,51,23,58,64,80,53,50,23,55,86,83,26,52,53,66,87,71,50,20,53,81,92,28,49,20,74,74,69,22,75,50,55,59,63,63,52,52,93,97,27,88,23,53,76,63,52,23,52,13,2,0]}};
  function fmt(t){if(!isFinite(t))return '0:00';var m=Math.floor(t/60),s=Math.floor(t%60);return m+':'+(s<10?'0':'')+s;}
  function track(name,params){try{if(window.gtag)window.gtag('event',name,params||{});}catch(e){}}
  document.querySelectorAll('[data-ab]').forEach(function(box){
    var a={before:box.querySelector('audio[data-ab-src="before"]'),after:box.querySelector('audio[data-ab-src="after"]')};
    var btn=box.querySelector('[data-ab-play]'),bar=box.querySelector('[data-ab-bar]'),fill=box.querySelector('[data-ab-fill]'),
        cur=box.querySelector('[data-ab-cur]'),dur=box.querySelector('[data-ab-dur]'),tabs=box.querySelectorAll('[data-ab-tab]');
    var active='before',playing=false,started=false;
    function el(){return a[active];}
    function setUI(){
      box.classList.toggle('is-playing',playing);
      btn.setAttribute('aria-label',playing?btn.dataset.labelPause:btn.dataset.labelPlay);
      tabs.forEach(function(t){var on=t.dataset.abTab===active;t.classList.toggle('is-active',on);t.setAttribute('aria-pressed',String(on));});
      box.dataset.state=active;
    }
    var peaks=PEAKS[box.dataset.ab],cv=null,ctx=null,raf=0;
    if(peaks&&bar.getContext===undefined){cv=document.createElement('canvas');cv.className='ab-wave';cv.setAttribute('aria-hidden','true');bar.appendChild(cv);ctx=cv.getContext('2d');box.classList.add('has-wave');}
    function draw(){
      if(!ctx)return;var e=el(),w=bar.clientWidth,h=bar.clientHeight,d=window.devicePixelRatio||1;
      if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d);}
      ctx.setTransform(d,0,0,d,0,0);ctx.clearRect(0,0,w,h);
      var pk=peaks[active],n=pk.length,step=w/n,bw=Math.max(1.5,step*0.55),prog=e.duration?e.currentTime/e.duration:0;
      for(var i=0;i<n;i++){var v=Math.max(0.08,pk[i]/100),bh=v*h,x=i*step;ctx.fillStyle=(i+0.5)/n<=prog?'#ff8a3d':(active==='after'?'#5a5a5a':'#444');ctx.fillRect(x,(h-bh)/2,bw,bh);}
    }
    function loop(){draw();if(playing)raf=requestAnimationFrame(loop);}
    if(ctx){window.addEventListener('resize',draw);}
    function tick(){var e=el();if(e.duration){fill.style.width=(e.currentTime/e.duration*100)+'%';dur.textContent=fmt(e.duration);}cur.textContent=fmt(e.currentTime);if(ctx&&!playing)draw();}
    ['before','after'].forEach(function(k){
      a[k].addEventListener('timeupdate',function(){if(k===active)tick();});
      a[k].addEventListener('loadedmetadata',function(){if(k===active)tick();});
      a[k].addEventListener('ended',function(){if(k===active){playing=false;setUI();draw();}});
    });
    btn.addEventListener('click',function(){
      var e=el();
      if(!started){started=true;['before','after'].forEach(function(k){if(k!==active&&a[k].readyState<1){a[k].preload='auto';a[k].load();}});track('before_after_play',{track:box.dataset.ab});}
      if(playing){e.pause();playing=false;}else{var p=e.play();if(p&&p.catch)p.catch(function(){});playing=true;}
      setUI();if(ctx){cancelAnimationFrame(raf);loop();}
    });
    tabs.forEach(function(t){t.addEventListener('click',function(){
      var next=t.dataset.abTab;if(next===active)return;
      var from=el(),time=from.currentTime;from.pause();
      active=next;var to=el();
      var go=function(){try{to.currentTime=time;}catch(e){}if(playing&&active===next){var p=to.play();if(p&&p.catch)p.catch(function(){});}tick();};
      if(to.readyState>=1){go();}else{to.addEventListener('loadedmetadata',go,{once:true});to.preload='auto';to.load();}
      setUI();tick();draw&&ctx&&draw();track('before_after_switch',{track:box.dataset.ab,to:next});
    });});
    bar.addEventListener('click',function(ev){
      var r=bar.getBoundingClientRect(),e=el();if(!e.duration)return;
      var t=(ev.clientX-r.left)/r.width*e.duration;e.currentTime=t;tick();
    });
    setUI();draw();
  });
})();
