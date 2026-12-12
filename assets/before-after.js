(function(){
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
    function tick(){var e=el();if(e.duration){fill.style.width=(e.currentTime/e.duration*100)+'%';dur.textContent=fmt(e.duration);}cur.textContent=fmt(e.currentTime);}
    ['before','after'].forEach(function(k){
      a[k].addEventListener('timeupdate',function(){if(k===active)tick();});
      a[k].addEventListener('loadedmetadata',function(){if(k===active)tick();});
      a[k].addEventListener('ended',function(){if(k===active){playing=false;setUI();}});
    });
    btn.addEventListener('click',function(){
      var e=el();
      if(!started){started=true;['before','after'].forEach(function(k){if(k!==active&&a[k].readyState<1){a[k].preload='auto';a[k].load();}});track('before_after_play',{track:box.dataset.ab});}
      if(playing){e.pause();playing=false;}else{var p=e.play();if(p&&p.catch)p.catch(function(){});playing=true;}
      setUI();
    });
    tabs.forEach(function(t){t.addEventListener('click',function(){
      var next=t.dataset.abTab;if(next===active)return;
      var from=el(),time=from.currentTime;from.pause();
      active=next;var to=el();
      var go=function(){try{to.currentTime=time;}catch(e){}if(playing&&active===next){var p=to.play();if(p&&p.catch)p.catch(function(){});}tick();};
      if(to.readyState>=1){go();}else{to.addEventListener('loadedmetadata',go,{once:true});to.preload='auto';to.load();}
      setUI();tick();track('before_after_switch',{track:box.dataset.ab,to:next});
    });});
    bar.addEventListener('click',function(ev){
      var r=bar.getBoundingClientRect(),e=el();if(!e.duration)return;
      var t=(ev.clientX-r.left)/r.width*e.duration;e.currentTime=t;tick();
    });
    setUI();
  });
})();
