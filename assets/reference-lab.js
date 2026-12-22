(function(){
var D={"a": [-35.3, -31.7, -24.3, -20.5, -17.9, -17.0, -17.6, -18.1, -20.6, -19.6, -19.8, -22.6, -21.3, -22.9, -22.1, -22.9, -25.7, -25.2, -24.2, -25.6, -27.2, -26.8, -25.5, -24.6, -27.2, -28.4, -28.5, -30.2, -32.1, -32.1, -31.4, -29.9, -31.6, -32.6, -32.1, -32.2, -32.1, -31.0, -31.5, -32.0, -32.5, -32.8, -34.0, -33.7, -33.5, -34.5, -37.4, -41.6], "b": [-40.2, -36.2, -24.7, -19.9, -16.4, -15.4, -15.5, -16.4, -20.0, -17.4, -18.6, -22.2, -27.1, -27.9, -27.0, -26.9, -28.5, -27.2, -28.4, -28.7, -27.7, -27.9, -26.4, -27.2, -28.8, -29.1, -29.5, -28.4, -27.8, -30.3, -32.5, -33.6, -34.1, -34.5, -35.1, -34.6, -34.1, -34.9, -35.5, -37.0, -34.5, -33.1, -32.7, -33.0, -35.0, -37.0, -39.1, -42.7], "sa": [0, 16, 22, 26, 13], "sb": [0, 3, 33, 40, 28], "la": -14.3, "lb": -9.6};
var T=JSON.parse(document.getElementById('rl-text').textContent);
var $=function(i){return document.getElementById(i)},A='#ff8a3d';
// curves
var sv=$('rl-curve');
function curve(){
  var w=sv.clientWidth||600,h=Math.round(Math.max(210,Math.min(320,w*.46))),n=D.a.length,lo=Math.log(25),hi=Math.log(16000);
  var X=function(f){return (Math.log(f)-lo)/(hi-lo)*w},Y=function(v){return 14+(-13-v)/31*(h-44)};
  var P=function(c){return c.map(function(v,i){return (i?'L':'M')+(i/(n-1)*w).toFixed(1)+' '+Y(v).toFixed(1)}).join('')};
  var back=D.b.map(function(v,i){return 'L'+(i/(n-1)*w).toFixed(1)+' '+Y(v).toFixed(1)}).reverse().join('');
  var g=[50,150,500,1000,4000,10000].map(function(f){var k=f===150||f===4000;return '<line x1="'+X(f)+'" x2="'+X(f)+'" y1="0" y2="'+(h-24)+'" stroke="'+(k?'#666':'#1f1f1f')+'"'+(k?' stroke-dasharray="4 5"':'')+'/><text x="'+X(f)+'" y="'+(h-6)+'" fill="#a9a9a9" text-anchor="middle">'+(f<1000?f:f/1000+T.k)+'</text>'}).join('');
  sv.setAttribute('viewBox','0 0 '+w+' '+h);
  sv.innerHTML=g+'<path d="'+P(D.a)+back+'Z" fill="'+A+'" opacity=".22"/><path d="'+P(D.b)+'" fill="none" stroke="'+A+'" stroke-width="3.5" stroke-linejoin="round"/><path d="'+P(D.a)+'" fill="none" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>';
}
curve();addEventListener('resize',curve);
// width bars
var N=['Sub','Bass','Low Mid','Mid','High'].map(function(n,i){return [n,T.w[i]]});
$('rl-w').innerHTML=N.map(function(b,i){var r=function(v){return '<u><i style="width:'+v*1.9+'%"></i>'+v+'%</u>'};return '<span>'+b[0]+'<small>'+b[1]+'</small></span><div>'+r(D.sa[i])+r(D.sb[i])+'</div>'}).join('');
// lab
var B={all:[T.all,T.allr,10,22000,T.tips[0]],sub:['Sub','20–60',20,60,T.tips[1]],bass:['Bass','60–200',60,200,T.tips[2]],lm:['Low Mid','200–500',200,500,T.tips[3]],mid:['Mid','500–4'+T.k,500,4000,T.tips[4]],high:['High','4'+T.k+'+',4000,20000,T.tips[5]]};
var S={ab:'a',band:'all',ms:'st',lv:'on'},ctx,G={},on=false,loading=false;
var lab=$('rl-lab'),bt=$('rl-play');
lab.querySelector('[data-g=band]').innerHTML=Object.keys(B).map(function(k){return '<button class="rl-b" type="button" data-v="'+k+'" aria-pressed="'+(k==='all')+'">'+B[k][0]+'<small>'+B[k][1]+'</small></button>'}).join('');
function tip(){$('rl-tip').textContent=S.ms==='side'?T.tside:S.ms==='mono'?T.tmono:B[S.band][4]}
function db(v){return Math.pow(10,v/20)}
function apply(){tip();if(!ctx)return;var t=ctx.currentTime,s=function(p,v){p.setTargetAtTime(v,t,.012)};
  var m=S.lv==='on'?{a:db(-16-D.la),b:db(-16-D.lb)}:{a:.8,b:.8};
  s(G.a.gain,S.ab==='a'?m.a:0);s(G.b.gain,S.ab==='b'?m.b:0);
  var x={st:[1,0,0,1],mono:[.5,.5,.5,.5],side:[.5,-.5,.5,-.5]}[S.ms];G.x.forEach(function(g,i){s(g.gain,x[i])});
  var b=B[S.band];G.hp.forEach(function(f){s(f.frequency,b[2])});G.lp.forEach(function(f){s(f.frequency,Math.min(b[3],ctx.sampleRate/2-100))});}
function build(bu){
  var g=function(){return ctx.createGain()};G.a=g();G.b=g();G.a.gain.value=G.b.gain.value=0;
  var sp=ctx.createChannelSplitter(2),mg=ctx.createChannelMerger(2),sum=g();sum.channelCount=2;sum.channelCountMode='explicit';G.a.connect(sum);G.b.connect(sum);sum.connect(sp);
  G.x=[[0,0],[1,0],[0,1],[1,1]].map(function(r){var q=g();sp.connect(q,r[0]);q.connect(mg,0,r[1]);return q});
  var last=mg,f=function(t,q){var z=ctx.createBiquadFilter();z.type=t;z.Q.value=q;last.connect(z);last=z;return z};
  G.hp=[f('highpass',-5.3),f('highpass',2.3)];G.lp=[f('lowpass',-5.3),f('lowpass',2.3)];
  G.hp.forEach(function(z){z.frequency.value=10});G.lp.forEach(function(z){z.frequency.value=20000});
  G.an=ctx.createAnalyser();G.an.fftSize=4096;G.an.smoothingTimeConstant=.82;last.connect(G.an);G.an.connect(ctx.destination);
  var t=ctx.currentTime+.05;['a','b'].forEach(function(k,i){var s=ctx.createBufferSource();s.buffer=bu[i];s.loop=true;s.connect(G[k]);s.start(t)});apply();}
var cv=$('rl-cv'),c2=cv.getContext('2d');
function draw(){
  var d=window.devicePixelRatio||1,w=cv.clientWidth,h=cv.clientHeight;if(cv.width!==Math.round(w*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}
  c2.setTransform(d,0,0,d,0,0);c2.clearRect(0,0,w,h);var n=Math.floor(w/8),u=G.an?new Uint8Array(G.an.frequencyBinCount):null;if(u)G.an.getByteFrequencyData(u);
  for(var i=0;i<n;i++){var f=25*Math.pow(640,i/n),f2=25*Math.pow(640,(i+1)/n),v=0,b=B[S.band],inb=f>=b[2]*.9&&f<=b[3];
    if(u){var q=ctx.sampleRate/2/u.length;for(var k=Math.floor(f/q);k<=Math.max(Math.floor(f/q),Math.floor(f2/q));k++)v=Math.max(v,u[k]||0);v/=255}
    var idle=(D[S.ab][Math.min(47,Math.round(i/n*47))]+48)/42;if(!on)v=idle;
    c2.fillStyle=inb?(S.ab==='b'?A:'#fff'):'#2a2a2a';var y=Math.max(2,v*(h-10));c2.fillRect(i*8,h-y,5,y)}
  if(on)requestAnimationFrame(draw)}
draw();addEventListener('resize',function(){if(!on)draw()});tip();
bt.addEventListener('click',function(){
  if(loading)return;
  if(on){on=false;ctx.suspend();bt.textContent=T.play;return}
  if(ctx){ctx.resume();on=true;bt.textContent=T.pause;draw();return}
  loading=true;bt.textContent=T.load;ctx=new (window.AudioContext||window.webkitAudioContext)();ctx.resume();
  Promise.all(['before','after'].map(function(k){return fetch('/assets/audio/ab-reference-'+k+'.mp3').then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){return new Promise(function(y,n){ctx.decodeAudioData(b,y,n)})})})).then(function(bu){build(bu);on=true;loading=false;bt.textContent=T.pause;draw();if(window.RMRConsent&&window.RMRConsent.getChoice()===true&&typeof window.gtag==='function')window.gtag('event','reference_lab_play',{page_path:location.pathname})}).catch(function(){loading=false;ctx=null;bt.textContent=T.err});
});
lab.addEventListener('click',function(e){var b=e.target.closest('.rl-b');if(!b)return;var g=b.parentNode;S[g.dataset.g]=b.dataset.v;g.querySelectorAll('.rl-b').forEach(function(q){q.setAttribute('aria-pressed',String(q===b))});apply();if(!on)draw()});
})();
