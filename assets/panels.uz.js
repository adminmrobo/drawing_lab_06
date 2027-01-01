/* 구조 먼저 그리기 연구실 06 · 표정 편 — 실험 패널 모음 (외부 라이브러리 없음) */
(function(){
'use strict';
var NS='http://www.w3.org/2000/svg';
var C={teal:'#0f8f84',orange:'#e8731a',navy:'#1e2f6e',blue:'#2458d6',green:'#13733a',red:'#c9302c',purple:'#6b4fb0',grid:'#e3e8ee',muted:'#5b6874',ink:'#16212b'};
var KFONT='"IBM Plex Sans KR","Malgun Gothic","Noto Sans KR",sans-serif';
var RM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var P={};

/* ---------- 공용 도구 ---------- */
function el(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a){if(a[k]!=null)e.setAttribute(k,a[k]);}if(parent)parent.appendChild(e);return e;}
function ktxt(p,x,y,s,a){a=a||{};var t=el('text',{x:x,y:y,'font-size':a.size||13,fill:a.fill||C.muted,'font-family':KFONT,'text-anchor':a.anchor||'start','font-weight':a.weight||'normal'},p);t.textContent=s;return t;}
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'Tajriba rasmi: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','Tajriba rasmi: '+noteOf(h));h.appendChild(c);return c;}
function out(h){return h.parentNode.querySelector('.readout');}
function ctl(h){return h.parentNode.querySelector('.ctrl');}
function f2(v,d){d=d==null?2:d;if(d===0)return String(Math.round(v));var m=Math.pow(10,d);var s=(Math.round(v*m)/m).toFixed(d);s=s.replace(/\.?0+$/,'');if(s==='-0')s='0';return s;}
function num(v,d){return v<0?'−'+f2(-v,d):f2(v,d);}
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){c=c.replace('#','');return[parseInt(c.substr(0,2),16),parseInt(c.substr(2,2),16),parseInt(c.substr(4,2),16)];}
function rgb(a){return 'rgb('+a.map(function(v){return Math.round(clamp(v,0,255));}).join(',')+')';}
function mix(c1,c2,t){var a=hex(c1),b=hex(c2);return rgb([lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]);}
function shade(c,k){var a=hex(c);return rgb([a[0]*k,a[1]*k,a[2]*k]);}
function rad(d){return d*Math.PI/180;}
function seg(h,sel,cb){var bs=ctl(h).querySelectorAll(sel);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b);});});}
function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function onIn(inp,f){inp.addEventListener('input',f);}
function svgPt(s,e){var m=s.getScreenCTM().inverse();var q=s.createSVGPoint();q.x=e.clientX;q.y=e.clientY;return q.matrixTransform(m);}

function board(el_,items){el_.innerHTML=items.map(function(it){return '<div class="'+(it[2]?'good':'bad')+'"><span>'+it[0]+'</span><b>'+it[1]+'</b></div>';}).join('');}
function say(el_,lines){el_.innerHTML=lines.map(function(l){return '<div class="line"><img src="../assets/chars/'+l[0]+'_'+l[1]+'.webp" alt="" width="48" height="48"><div class="bub"><b>'+l[2]+'</b>'+l[3]+'</div></div>';}).join('');}
function missions(el_,state,touched){el_.querySelectorAll('li').forEach(function(li,i){if(touched&&state[i])li.classList.add('done');});}
var DONE={};
var PC={ink:'#3a3f47',soft:'#9aa5b1',guide:'#e0337f',paper:'#ffffff',hot:'#e8731a',fill:'#dfe6ee'};
function pth(s,d,a){a=a||{};return el('path',{d:d,fill:a.fill||'none',stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-linejoin':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function ln(s,x1,y1,x2,y2,a){a=a||{};return el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function P2(x,y){return x.toFixed(1)+','+y.toFixed(1);}
function wrapT(t,n){var out=[],cur='';t.split(' ').forEach(function(w){if((cur+' '+w).trim().length>n&&cur){out.push(cur);cur=w;}else cur=(cur?cur+' ':'')+w;});if(cur)out.push(cur);var o2=[];out.forEach(function(l){while(l.length>n+2){o2.push(l.slice(0,n));l=l.slice(n);}o2.push(l);});return o2;}
function wtxt(s,x,y,t,n,lh,a){wrapT(t,n).forEach(function(l,i){ktxt(s,x,y+i*lh,l,a);});}
function pick(h,sel){return ctl(h).querySelector(sel);}
function rv(h,name){var e=pick(h,'[name='+name+']');return e?(e.type==='checkbox'?e.checked:(e.tagName==='SELECT'?e.value:+e.value)):null;}
function allIn(h,f){ctl(h).querySelectorAll('input,select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function bg(s,W,H){el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);}
function seg2(h,cb){var bs=ctl(h).querySelectorAll('button[data-v]');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b.dataset.v);});});}
function verdict(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+(ok?'✔ ':'⚠ ')+txt+'</span>';}
function frame(s,x,y,w,h,a){a=a||{};return el('rect',{x:x,y:y,width:w,height:h,fill:a.fill||PC.paper,stroke:a.stroke||PC.ink,'stroke-width':a.w||1.6,rx:a.rx||0},s);}
var CLIPN=0;
function clipTo(s,x,y,w,h){var id='cl'+(++CLIPN)+'_'+Math.floor(Math.random()*1e6);var d=el('defs',{},s);var c=el('clipPath',{id:id},d);el('rect',{x:x,y:y,width:w,height:h},c);return el('g',{'clip-path':'url(#'+id+')'},s);}
function arrow(s,x1,y1,x2,y2,a){a=a||{};var col=a.stroke||PC.ink,w=a.w||2.4,ang=Math.atan2(y2-y1,x2-x1),L=a.head||10;
  if(a.hollow){var nx=-Math.sin(ang)*w*1.6,ny=Math.cos(ang)*w*1.6;var bx=x2-Math.cos(ang)*L,by=y2-Math.sin(ang)*L;
    el('path',{d:'M'+P2(x1+nx,y1+ny)+' L'+P2(bx+nx,by+ny)+' L'+P2(bx+nx*2.6,by+ny*2.6)+' L'+P2(x2,y2)+' L'+P2(bx-nx*2.6,by-ny*2.6)+' L'+P2(bx-nx,by-ny)+' L'+P2(x1-nx,y1-ny)+'Z',fill:'#fff',stroke:col,'stroke-width':1.8,'stroke-linejoin':'round'},s);return;}
  ln(s,x1,y1,x2-Math.cos(ang)*L*0.6,y2-Math.sin(ang)*L*0.6,{stroke:col,w:w,dash:a.dash});
  el('path',{d:'M'+P2(x2,y2)+' L'+P2(x2-Math.cos(ang-0.45)*L,y2-Math.sin(ang-0.45)*L)+' L'+P2(x2-Math.cos(ang+0.45)*L,y2-Math.sin(ang+0.45)*L)+'Z',fill:col},s);}
/* ===================== 표정 엔진 (매개변수 얼굴, SVG) =====================
   한 얼굴을 눈썹·눈·입·기호 값으로 그린다. 모든 실험 패널이 이 엔진을 쓴다. */
var FC={ink:'#2a2f3a',hair:'#3d4250',skin:'#fff6ef',iris:'#2b3550',lip:'#8a3442',blush:'#f28c9b',sweat:'#7cc4ec',tear:'#5aa9e6',shadow:'#5b5f80'};
var NEUTRAL={bIn:0,bOut:0,bGap:0,bAsym:0,open:1,low:0,cc:1,pupil:1,hl:1,gx:0,gy:0,eyeAsym:0,mC:0,mO:0,mW:1,wave:0,teeth:0,pout:0,mAsym:0,blush:0,lines:0,sweat:0,sweatLen:0.5,tear:0,dark:0,tilt:0,pitch:0,furrow:0,noseWr:0,shake:0,steam:0,under:0,hand:'',puff:0,tongue:0};
function FP(o){var p={};for(var k in NEUTRAL)p[k]=NEUTRAL[k];if(o)for(var j in o)p[j]=o[j];return p;}
/* 기본 감정 여섯(+무표정)과 이 편에서 쓰는 복합 표정. 값은 설명용 예시값 */
var EMO6={
 neutral:['Befarq ifoda',{}],
 joy:['Quvonch',{bIn:0.2,bOut:0.1,open:0.75,low:0.7,mC:0.9,mO:0.35,blush:0.15}],
 anger:['G\'azab',{bIn:-0.9,bOut:0.45,bGap:0.9,open:1.05,low:0.2,mC:-0.5,mO:0.25,teeth:1,pupil:0.7}],
 sad:['Qayg\'u',{bIn:0.85,bOut:-0.5,open:0.7,mC:-0.75,mO:0.05,gy:0.5}],
 surprise:['Hayrat',{bIn:0.9,bOut:0.85,open:1.3,pupil:0.72,mO:0.7,mW:0.7}],
 fear:['Dahshat',{bIn:0.9,bOut:0.15,bGap:0.5,open:1.3,pupil:0.6,mO:0.45,mC:-0.4,mW:1.15,wave:0.3,sweat:1}],
 disgust:['Jirkanish',{bIn:-0.5,bOut:-0.2,bGap:0.6,open:0.6,low:0.6,mC:-0.6,mAsym:0.5,noseWr:0.6}]};
var EMOK=['joy','anger','sad','surprise','fear','disgust'];
var MIXK=['bIn','bOut','bGap','open','low','pupil','mC','mO','mW','wave','teeth','mAsym','blush','sweat','noseWr','gy'];
function mixFace(a,b,w){var A=FP(EMO6[a][1]),B=FP(EMO6[b][1]),p=FP();MIXK.forEach(function(k){p[k]=w*A[k]+(1-w)*B[k];});p.teeth=p.teeth>0.5?1:0;p.sweat=Math.round(p.sweat);return p;}
var NAMED={
 neutral:['Befarq ifoda',{}],joy:EMO6.joy,anger:EMO6.anger,sad:EMO6.sad,surprise:EMO6.surprise,fear:EMO6.fear,disgust:EMO6.disgust,
 trust:['Ishonch · qabul qilish',{bIn:0.15,bOut:0.05,open:0.85,low:0.4,mC:0.45}],
 doki:['Yurak urishi',{bIn:0.35,bOut:0,open:0.9,low:0.3,mC:0.3,blush:0.6,lines:3,gx:0.5}],
 dokit:['Yurak uvishi',{bIn:0.8,bOut:0.6,open:1.2,pupil:0.85,hl:2,mO:0.35,mW:0.7,blush:0.6,lines:4,sweat:1}],
 longing:['Mehr',{bIn:0.75,bOut:-0.35,open:0.8,mC:-0.15,mO:0.12,blush:0.5,lines:2,hl:2}],
 happytear:['Quvonchdan yig\'lash',{bIn:0.4,bOut:0.1,open:0.45,low:0.8,mC:0.8,mO:0.4,blush:0.5,lines:2,tear:1}],
 shy:['Uyalish',{bIn:0.45,bOut:-0.1,open:0.75,mC:0.15,blush:0.5,lines:2,gx:-0.7,wave:0.3,mW:0.7}],
 shame:['Uyat',{bIn:0.7,bOut:-0.2,open:0.8,low:0.3,mC:0.2,mO:0.15,blush:0.95,lines:6,gx:-0.6,wave:0.7,sweat:1}],
 pout:['Xafa bo\'lish',{bIn:-0.5,bOut:0.3,open:0.8,mC:-0.2,pout:1,puff:1,blush:0.4,lines:2,gx:-0.8}],
 eager:['Hayajon',{bIn:0.6,bOut:0.5,open:1.2,low:0.2,pupil:1.05,hl:3,mC:0.7,mO:0.5,blush:0.4,lines:2}],
 serious:['Jiddiylik',{bIn:-0.45,bOut:0.2,open:0.95,mC:-0.2}],
 confident:['Ishonch',{bIn:-0.35,bOut:0.3,open:0.95,low:0.15,mC:0.8,mO:0.35,teeth:1}],
 bluff:['Mahmadonalik',{bIn:-0.2,bOut:0.4,bGap:0.55,open:0.95,mC:0.6,mO:0.4,teeth:1,sweat:1,wave:0.25}],
 think:['Tashvish',{bIn:0.4,bOut:-0.2,bGap:0.45,open:0.85,gy:-0.8,gx:0.5,mC:-0.15,hand:'chin'}],
 panic:['Chalkashlik',{bIn:0.85,bOut:0.3,open:1.25,pupil:0.65,mO:0.5,mC:-0.3,wave:0.4,sweat:2}],
 dodge:['Chalkashtirish',{bIn:0.5,bOut:0.4,open:0.9,gy:-0.8,gx:0.8,mC:0.45,mO:0.3,wave:0.4,sweat:2}],
 doubt:['Shubha',{bIn:-0.4,bOut:0.15,bGap:0.5,open:0.55,eyeAsym:0.5,mC:-0.35}],
 scheme:['Yashirin niyat',{bIn:-0.25,bOut:0.35,bAsym:0.5,open:0.7,low:0.5,mC:0.4,mAsym:0.6,pitch:-0.3}],
 scorn:['Mensimaslik',{bIn:0.2,bOut:-0.1,bAsym:-0.4,open:0.65,low:0.4,gy:0.6,mC:0.6,mO:0.25,mAsym:0.4,teeth:1,pitch:0.7}],
 sleepy:['Uyqu',{bIn:0.1,bOut:-0.25,open:0.25,mO:0.12,tilt:8}],
 hot:['Issiqlik',{bIn:0.5,bOut:-0.3,open:0.6,mC:-0.3,mO:0.3,mW:1.1,sweat:3,sweatLen:1,blush:0.5,steam:1}],
 cold:['Sovuq',{bIn:0.3,bGap:0.7,open:0.55,mO:0.2,mW:0.6,teeth:1,wave:0.6,blush:0.4,shake:1}],
 sick:['Badan yomon',{bIn:0.65,bOut:-0.35,bGap:0.4,open:0.55,mO:0.15,mC:-0.2,dark:0.8,sweat:1,blush:0.45,lines:3}],
 endure:['Chidash',{bIn:-0.4,bGap:0.85,open:0.15,cc:0,mC:-0.3,mO:0.2,teeth:1,noseWr:0.8,sweat:1}],
 yummy:['Mazali',{bIn:0.45,bOut:0,open:0.05,cc:1,mC:0.6,puff:1,blush:0.5,lines:2}],
 yuck:['Mazasiz',{bIn:0.3,bOut:-0.3,bGap:0.6,open:0.35,low:0.5,mC:-0.6,mO:0.3,tongue:1,wave:0.4,sweat:1}],
 shout:['Baqirish',{bIn:-0.7,bOut:0.45,bGap:0.6,open:1.1,pupil:0.6,mO:1,mW:1.05,teeth:1,tongue:1}],
 faint:['Yiqilish',{bIn:0.6,bOut:-0.2,open:0.05,cc:0,mO:0.15,tilt:22,sweat:1}],
 asleep:['Uyqu',{bIn:0,bOut:-0.1,open:0.05,cc:-1,mO:0.08,tilt:10}]};
function classify(p,keys){keys=keys||Object.keys(NAMED);var W={bIn:1.2,bOut:0.8,bGap:1,open:1.2,low:1,mC:1.4,mO:1,pupil:0.6,blush:0.8,lines:0.1,sweat:0.4,tear:0.8,wave:0.5,pout:0.8,gx:0.3,gy:0.3,mAsym:0.6,teeth:0.4,pitch:0.6,dark:0.6,cc:0.15};
  var best=null,bd=1e9;keys.forEach(function(k){var q=FP(NAMED[k][1]);var d=0;for(var j in W)d+=W[j]*Math.pow((p[j]||0)-(q[j]||0),2);if(d<bd){bd=d;best=k;}});return [best,NAMED[best][0],Math.sqrt(bd)];}
var FID=0;
function face(s,cx,cy,R,p,o){o=o||{};p=FP(p);var col=o.ink||FC.ink,hair=o.hair||FC.hair,skin=o.skin||FC.skin;var id='f'+(++FID);
  var g=el('g',{transform:'rotate('+f2(p.tilt||0,1)+' '+f2(cx,1)+' '+f2(cy+0.9*R,1)+')'},s);var dy=-(p.pitch||0)*0.12*R;
  // 목·어깨
  if(o.body!==false){pth(g,'M'+P2(cx-0.3*R,cy+0.8*R)+' L'+P2(cx-0.32*R,cy+1.35*R)+' Q'+P2(cx-0.8*R,cy+1.42*R)+' '+P2(cx-1.25*R,cy+1.7*R),{stroke:col,w:R*0.025});pth(g,'M'+P2(cx+0.3*R,cy+0.8*R)+' L'+P2(cx+0.32*R,cy+1.35*R)+' Q'+P2(cx+0.8*R,cy+1.42*R)+' '+P2(cx+1.25*R,cy+1.7*R),{stroke:col,w:R*0.025});
    if(o.collar)pth(g,'M'+P2(cx-0.32*R,cy+1.35*R)+' L'+P2(cx,cy+1.62*R)+' L'+P2(cx+0.32*R,cy+1.35*R),{stroke:col,w:R*0.02});}
  // 뒷머리
  el('path',{d:'M'+P2(cx-1.08*R,cy+0.95*R)+' C'+P2(cx-1.25*R,cy-0.9*R)+' '+P2(cx-0.6*R,cy-1.35*R)+' '+P2(cx,cy-1.32*R)+' C'+P2(cx+0.6*R,cy-1.35*R)+' '+P2(cx+1.25*R,cy-0.9*R)+' '+P2(cx+1.08*R,cy+0.95*R)+' Z',fill:hair,stroke:col,'stroke-width':R*0.02},g);
  // 귀·얼굴
  [-1,1].forEach(function(sd){el('ellipse',{cx:cx+sd*0.98*R,cy:cy+0.12*R+dy*0.5,rx:0.1*R,ry:0.17*R,fill:skin,stroke:col,'stroke-width':R*0.02},g);});
  var fpath='M'+P2(cx-R,cy-0.05*R)+' C'+P2(cx-R,cy-1.15*R)+' '+P2(cx+R,cy-1.15*R)+' '+P2(cx+R,cy-0.05*R)+' C'+P2(cx+R,cy+0.6*R)+' '+P2(cx+0.45*R,cy+1.02*R)+' '+P2(cx,cy+1.08*R)+' C'+P2(cx-0.45*R,cy+1.02*R)+' '+P2(cx-R,cy+0.6*R)+' '+P2(cx-R,cy-0.05*R)+' Z';
  el('path',{d:fpath,fill:skin,stroke:col,'stroke-width':R*0.025},g);
  var dfs=el('defs',{},g);var cpf=el('clipPath',{id:id+'c'},dfs);el('path',{d:fpath},cpf);var fg=el('g',{'clip-path':'url(#'+id+'c)'},g);
  // 볼 홍조
  if(p.blush>0.02)[-1,1].forEach(function(sd){el('ellipse',{cx:cx+sd*0.55*R,cy:cy+0.4*R+dy,rx:0.24*R*(0.7+0.5*p.blush),ry:0.12*R*(0.7+0.4*p.blush),fill:FC.blush,opacity:f2(0.15+0.45*p.blush,2)},fg);});
  for(var i=0;i<Math.round(p.lines);i++){var sd=i%2?1:-1,k=Math.floor(i/2);var bx=cx+sd*(0.42*R+k*0.075*R),by=cy+0.36*R+dy;ln(fg,bx-0.03*R,by+0.09*R,bx+0.05*R,by-0.06*R,{stroke:'#d9536a',w:R*0.018});}
  // 눈 밑 그늘
  if(p.dark>0.05)[-1,1].forEach(function(sd){var ex=cx+sd*0.4*R,ey=cy+0.08*R+dy;for(var j=0;j<2;j++)pth(fg,'M'+P2(ex-0.2*R,ey+0.17*R+j*0.05*R)+' Q'+P2(ex,ey+0.27*R+j*0.05*R)+' '+P2(ex+0.2*R,ey+0.17*R+j*0.05*R),{stroke:FC.shadow,w:R*0.015,op:f2(0.25+0.6*p.dark,2)});});
  // 아래에서 오는 빛(위쪽이 어두워진다)
  if(p.under>0.05){var lg=el('linearGradient',{id:id+'u',x1:0,y1:0,x2:0,y2:1},dfs);el('stop',{offset:'0','stop-color':'#1b2040','stop-opacity':f2(0.55*p.under,2)},lg);el('stop',{offset:'0.55','stop-color':'#1b2040','stop-opacity':'0'},lg);el('rect',{x:cx-R,y:cy-1.1*R,width:2*R,height:2.2*R,fill:'url(#'+id+'u)'},fg);}
  // 눈
  [-1,1].forEach(function(sd){var ex=cx+sd*0.4*R,ey=cy+0.06*R+dy,ew=0.25*R,eh=0.2*R;var op=p.open,lo=p.low;if(sd===1&&p.eyeAsym){op*=1-0.6*p.eyeAsym;lo=Math.min(1,lo+0.4*p.eyeAsym);}
    if(op<0.12){var cc=p.cc;var cy2=cc===1?ey-eh*1.1:cc===-1?ey+eh*0.9:ey+eh*0.1;pth(g,'M'+P2(ex-ew,ey)+' Q'+P2(ex,cy2)+' '+P2(ex+ew,ey),{stroke:col,w:R*0.045});if(cc===0)pth(g,'M'+P2(ex-ew*0.95,ey-eh*0.35)+' l'+P2(ew*0.35,eh*0.3),{stroke:col,w:R*0.02,op:.7});return;}
    var q=eh*op,lowY=ey+eh*0.55*(1-lo)*2-eh*0.5*lo;var up='M'+P2(ex-ew,ey+eh*0.1)+' Q'+P2(ex,ey-2*q)+' '+P2(ex+ew,ey+eh*0.1);var shape=up+' Q'+P2(ex,lowY)+' '+P2(ex-ew,ey+eh*0.1)+' Z';
    el('path',{d:shape,fill:'#fff'},g);var ci=el('clipPath',{id:id+'e'+sd},dfs);el('path',{d:shape},ci);var eg=el('g',{'clip-path':'url(#'+id+'e'+sd+')'},g);
    var ir=eh*0.95*p.pupil,ix=ex+p.gx*ew*0.5,iy=ey-q*0.3+eh*0.25+p.gy*eh*0.55;el('circle',{cx:ix,cy:iy,r:ir,fill:FC.iris},eg);el('circle',{cx:ix,cy:iy,r:ir*0.45,fill:'#111522'},eg);
    var HL=[[-0.35,-0.35,0.3],[0.3,0.3,0.15],[0.35,-0.45,0.12]];for(var hh=0;hh<Math.min(3,Math.round(p.hl));hh++)el('circle',{cx:ix+HL[hh][0]*ir,cy:iy+HL[hh][1]*ir,r:HL[hh][2]*ir,fill:'#fff'},eg);
    pth(g,up,{stroke:col,w:R*0.05});pth(g,'M'+P2(ex-ew*0.7,ey+eh*0.1+(lowY-ey-eh*0.1)*0.6)+' Q'+P2(ex,lowY)+' '+P2(ex+ew*0.7,ey+eh*0.1+(lowY-ey-eh*0.1)*0.6),{stroke:col,w:R*0.015,op:.6});});
  // 눈썹
  [-1,1].forEach(function(sd){var by=cy-0.3*R+dy,asy=-sd*p.bAsym*0.09*R;var ix=cx+sd*(0.22*R-0.1*R*p.bGap),ox=cx+sd*0.68*R;var iy=by-p.bIn*0.18*R+p.bGap*0.02*R+asy,oy=by-p.bOut*0.15*R+asy;
    pth(g,'M'+P2(ix,iy)+' Q'+P2((ix+ox)/2,Math.min(iy,oy)-0.05*R)+' '+P2(ox,oy),{stroke:hair,w:R*0.065});});
  if(p.bGap>0.45||p.furrow>0.3){var fy=cy-0.28*R+dy;[-1,1].forEach(function(sd){pth(g,'M'+P2(cx+sd*0.05*R,fy-0.07*R)+' q'+P2(sd*0.02*R,0.06*R)+' 0,'+f2(0.12*R,1),{stroke:col,w:R*0.016,op:.75});});}
  // 코
  if(!o.nonose)pth(g,'M'+P2(cx+0.03*R,cy+0.3*R+dy)+' l'+P2(-0.05*R,0.07*R)+' l'+P2(0.05*R,0.01*R),{stroke:col,w:R*0.02});
  if(p.noseWr>0.2)for(var nw=0;nw<2;nw++)ln(g,cx-0.06*R,cy+0.08*R+dy+nw*0.05*R,cx+0.06*R,cy+0.08*R+dy+nw*0.05*R,{stroke:col,w:R*0.014,op:.7});
  // 입
  var mx=cx,my=cy+0.64*R+dy*0.8,mw=0.25*R*p.mW*(p.pout?0.55:1);var lyL=my-p.mC*0.09*R-p.mAsym*0.07*R,lyR=my-p.mC*0.09*R+p.mAsym*0.02*R;
  function wavy(x1,y1,x2,y2,amp){var n=6,d='M'+P2(x1,y1);for(var k=1;k<=n;k++){var t=k/n,x=lerp(x1,x2,t),y=lerp(y1,y2,t)+Math.sin(t*Math.PI)*(-p.mC*0.04*R)+(k%2?amp:-amp);d+=' L'+P2(x,y);}return d;}
  if(p.mO<0.06){if(p.wave>0.15)pth(g,wavy(mx-mw,lyL,mx+mw,lyR,p.wave*0.025*R),{stroke:col,w:R*0.03});else pth(g,'M'+P2(mx-mw,lyL)+' Q'+P2(mx,my+p.mC*0.1*R)+' '+P2(mx+mw,lyR),{stroke:col,w:R*0.03});
    if(p.pout)pth(g,'M'+P2(mx-mw*0.6,my+0.04*R)+' q'+P2(mw*0.6,0.03*R)+' '+P2(mw*1.2,0),{stroke:col,w:R*0.015,op:.7});}
  else{var upY=my-p.mO*0.1*R+p.mC*0.05*R,dn=my+p.mO*0.6*R+(p.mC<0?-p.mC*0.04*R:0);var up2='M'+P2(mx-mw,lyL)+' Q'+P2(mx,upY-(p.mC>0?0.05*R:0))+' '+P2(mx+mw,lyR);if(p.wave>0.15)up2=wavy(mx-mw,lyL,mx+mw,lyR,p.wave*0.02*R);
    var shp=up2+' Q'+P2(mx,dn)+' '+P2(mx-mw,lyL)+' Z';el('path',{d:shp,fill:FC.lip,stroke:col,'stroke-width':R*0.028,'stroke-linejoin':'round'},g);
    var cm=el('clipPath',{id:id+'m'},dfs);el('path',{d:shp},cm);var mg=el('g',{'clip-path':'url(#'+id+'m)'},g);
    var tt=Math.min(lyL,lyR,upY)-0.05*R;if(p.teeth)el('rect',{x:mx-mw,y:tt,width:2*mw,height:(dn-tt)*0.3,fill:'#fff'},mg);
    if(p.mO>0.35||p.tongue)el('ellipse',{cx:mx,cy:(my+dn)/2+(dn-my)*0.3,rx:mw*0.55,ry:0.05*R+p.mO*0.07*R,fill:'#e98a95'},mg);}
  if(p.puff){var sd2=-1;pth(g,'M'+P2(cx+sd2*0.75*R,cy+0.28*R)+' Q'+P2(cx+sd2*1.12*R,cy+0.55*R)+' '+P2(cx+sd2*0.62*R,cy+0.86*R),{stroke:col,w:R*0.025});}
  // 땀·눈물·떨림·김
  for(var sw=0;sw<Math.round(p.sweat);sw++){var sx=cx+(sw===1?-0.85:0.82)*R,sy=cy-0.35*R+sw*0.28*R+dy,L=0.1*R+p.sweatLen*0.22*R;el('path',{d:'M'+P2(sx,sy)+' Q'+P2(sx+0.06*R,sy+L*0.7)+' '+P2(sx,sy+L)+' Q'+P2(sx-0.06*R,sy+L*0.7)+' '+P2(sx,sy)+'Z',fill:FC.sweat,stroke:'#3d86b8','stroke-width':R*0.012},g);}
  if(p.tear>=1)[-1,1].forEach(function(sd){var tx=cx+sd*0.62*R,ty=cy+0.14*R+dy;if(p.tear>=2){pth(g,'M'+P2(tx,ty)+' Q'+P2(tx+sd*0.04*R,ty+0.3*R)+' '+P2(tx-sd*0.02*R,ty+0.6*R),{stroke:FC.tear,w:R*0.05,op:.8});}else el('path',{d:'M'+P2(tx,ty)+' q'+P2(0.05*R,0.1*R)+' 0,'+f2(0.14*R,1)+' q'+P2(-0.05*R,-0.04*R)+' 0,'+f2(-0.14*R,1)+'Z',fill:FC.tear,stroke:'#3d86b8','stroke-width':R*0.012},g);});
  if(p.shake)[-1,1].forEach(function(sd){for(var k=0;k<2;k++)ln(g,cx+sd*(1.15+k*0.1)*R,cy-0.1*R,cx+sd*(1.15+k*0.1)*R,cy+0.25*R,{stroke:col,w:R*0.015,op:.6});});
  if(p.steam)for(var st=0;st<3;st++)pth(g,'M'+P2(cx-0.5*R+st*0.5*R,cy-1.35*R)+' q'+P2(0.08*R,-0.12*R)+' 0,'+f2(-0.24*R,1)+' q'+P2(-0.08*R,-0.12*R)+' 0,'+f2(-0.24*R,1),{stroke:'#9aa5b1',w:R*0.02});
  // 앞머리
  el('path',{d:'M'+P2(cx-1.04*R,cy-0.05*R)+' C'+P2(cx-1.08*R,cy-1.2*R)+' '+P2(cx+1.08*R,cy-1.2*R)+' '+P2(cx+1.04*R,cy-0.05*R)+' L'+P2(cx+0.9*R,cy-0.5*R)+' L'+P2(cx+0.62*R,cy-0.55*R)+' L'+P2(cx+0.5*R,cy-0.75*R)+' L'+P2(cx+0.25*R,cy-0.58*R)+' L'+P2(cx,cy-0.72*R)+' L'+P2(cx-0.22*R,cy-0.57*R)+' L'+P2(cx-0.48*R,cy-0.74*R)+' L'+P2(cx-0.62*R,cy-0.55*R)+' L'+P2(cx-0.9*R,cy-0.5*R)+' Z',fill:hair,stroke:col,'stroke-width':R*0.02},g);
  if(o.mark==='haru'){el('rect',{x:cx-0.05*R,y:cy-1.1*R,width:0.1*R,height:0.42*R,fill:'#1e2f6e'},g);[-1,1].forEach(function(sd){el('circle',{cx:cx+sd*0.42*R,cy:cy-1.22*R,r:0.2*R,fill:hair,stroke:col,'stroke-width':R*0.02},g);});}
  if(o.mark==='moa'){pth(g,'M'+P2(cx-0.95*R,cy-0.55*R)+' Q'+P2(cx,cy-1.32*R)+' '+P2(cx+0.95*R,cy-0.55*R),{stroke:'#fff',w:R*0.1});el('circle',{cx:cx+1.0*R,cy:cy-0.45*R,r:0.13*R,fill:'#fff',stroke:col,'stroke-width':R*0.015},g);}
  if(o.mark==='doctor'){[-1,1].forEach(function(sd){el('rect',{x:cx+sd*0.4*R-0.3*R,y:cy-0.12*R+dy,width:0.6*R,height:0.38*R,rx:0.06*R,fill:'none',stroke:'#0f8f84','stroke-width':R*0.04},g);});ln(g,cx-0.1*R,cy+0.0*R+dy,cx+0.1*R,cy+0.0*R+dy,{stroke:'#0f8f84',w:R*0.035});}
  // 손
  if(p.hand==='chin'||p.hand==='cheek'||p.hand==='mouth'){var hx=p.hand==='cheek'?cx-0.7*R:cx+0.1*R,hy=p.hand==='chin'?cy+1.05*R:p.hand==='mouth'?cy+0.7*R:cy+0.55*R;el('path',{d:'M'+P2(hx-0.22*R,hy+0.35*R)+' Q'+P2(hx-0.25*R,hy-0.05*R)+' '+P2(hx,hy-0.12*R)+' Q'+P2(hx+0.25*R,hy-0.05*R)+' '+P2(hx+0.22*R,hy+0.35*R)+'Z',fill:skin,stroke:col,'stroke-width':R*0.022},g);for(var fi=0;fi<3;fi++)ln(g,hx-0.1*R+fi*0.1*R,hy-0.08*R,hx-0.1*R+fi*0.1*R,hy+0.05*R,{stroke:col,w:R*0.012,op:.6});}
  return g;}
/* 패널 도구: 바탕 + 얼굴 + 오른쪽 계기판 */
function gauge(s,x,y,w,label,val,min,max,col,fmt){ktxt(s,x,y,label,{size:13.5,fill:C.ink});el('rect',{x:x,y:y+6,width:w,height:9,rx:4,fill:'#e9edf2'},s);var t=clamp((val-min)/(max-min),0,1);el('rect',{x:x,y:y+6,width:Math.max(2,w*t),height:9,rx:4,fill:col||C.teal},s);ktxt(s,x+w,y,fmt!=null?fmt:f2(val,2),{size:14,anchor:'end',fill:C.navy,weight:'bold'});}
function vals(h){var v={};ctl(h).querySelectorAll('input,select').forEach(function(i){v[i.name]=i.type==='checkbox'?i.checked:(i.tagName==='SELECT'?i.value:+i.value);});return v;}
/* 표준 표정 패널: map(v)→표정 값, info(p,v,s)→읽음 문장, extra(s,p,v)→덧그림. o.faces: 여러 얼굴 */
function FPANEL(h,o){var W=o.W||560,H=o.H||330;function draw(){var v=vals(h);var s=svgOf(h,W,H);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);
  var list=o.faces?o.faces(v):[[o.cx||170,o.cy||150,o.R||88,o.map(v),typeof o.opt==='function'?o.opt(v):(o.opt||{})]];list.forEach(function(f){face(s,f[0],f[1],f[2],f[3],f[4]);if(f[5])ktxt(s,f[0],H-10,f[5],{size:12.5,anchor:'middle',fill:C.ink,weight:'bold'});});
  if(o.extra)o.extra(s,list,v);out(h).innerHTML=o.info(list.map(function(f){return FP(f[3]);}),v);}
  allIn(h,draw);if(o.seg)seg2(h,function(x){o.segv=x;draw();});draw();return draw;}
function nm(k){return NAMED[k][0];}
function guess(p,keys){var c=classify(p,keys);return '<b>Baholovchilar o\'qigan ifoda</b>: '+c[1];}
/* ===================== 실험 패널 (1~8부, 목차) ===================== */
function lerpFace(a,b,t){var A=FP(NAMED[a][1]),B=FP(NAMED[b][1]),p=FP();for(var k in NEUTRAL){if(typeof NEUTRAL[k]==='number')p[k]=lerp(A[k],B[k],t);}p.hand=t<0.5?A.hand:B.hand;p.cc=t<0.5?A.cc:B.cc;return p;}
function ext(p,o){var q=FP(p);for(var k in o)q[k]=o[k];return q;}
function tag(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+txt+'</span>';}
function lab(s,x,y,t,o){o=o||{};ktxt(s,x,y,t,{size:o.size||13,anchor:o.anchor||'middle',fill:o.fill||C.ink,weight:o.weight||'bold'});}
/* ---------- 목차: 표정 지도 ---------- */
var WH6=['joy','surprise','fear','sad','disgust','anger'];
var WHC=[['dokit','Hayrat+quvonch'],['panic','Hayrat+dahshat'],['think','Dahshat+qayg\'u tomoni'],['yuck','Qayg\'u+jirkanish'],['scorn','Jirkanish+g\'azab'],['pout','G\'azab+quvonch·ishonch']];
P.p0_wheel=function(h){var nar=(h.clientWidth||800)<600,W=nar?440:760,H=nar?760:430,cur='dokit';var c=ctl(h);var keys=Object.keys(NAMED);c.innerHTML=keys.map(function(k){return '<button type="button" data-k="'+k+'">'+NAMED[k][0]+'</button>';}).join('');
  c.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){cur=b.dataset.k;draw();});});
  function draw(){var s=svgOf(h,W,H,'Ifodalar xaritasi — oltita asosiy his-tuyg\'u va murakkab ifodalar');el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);var cx=nar?220:215,cy=215,r=175;
    el('circle',{cx:cx,cy:cy,r:r,fill:'#fff',stroke:'#d5dbe2'},s);el('circle',{cx:cx,cy:cy,r:r*0.55,fill:'none',stroke:'#e3e8ee','stroke-dasharray':'4 4'},s);
    var COLS=['#e8a317','#2fa4a0','#2458d6','#6b4fb0','#6a8f2b','#c9302c'];
    function hit(t,x,y,k,col,big){var g=el('g',{style:'cursor:pointer'},s);var w=big?84:96;el('rect',{x:x-w/2,y:y-15,width:w,height:24,rx:12,fill:k===cur?col:'#fff',stroke:col,'stroke-width':1.6},g);ktxt(g,x,y+2,t,{size:big?13:12,anchor:'middle',fill:k===cur?'#fff':col,weight:'bold'});g.addEventListener('click',function(){cur=k;draw();});}
    WH6.forEach(function(k,i){var a=rad(-90+i*60);hit(NAMED[k][0],cx+Math.cos(a)*r*0.86,cy+Math.sin(a)*r*0.86+4,k,COLS[i],true);});
    WHC.forEach(function(w,i){var a=rad(-60+i*60);hit(NAMED[w[0]][0],cx+Math.cos(a)*r*0.5,cy+Math.sin(a)*r*0.5+4,w[0],'#5b6874',false);});
    hit('Befarq ifoda',cx,cy+4,'neutral','#16212b',true);
    var fx=nar?220:575,fy=nar?520:165;face(s,fx,fy,78,NAMED[cur][1],{mark:'moa'});lab(s,fx,fy+165,NAMED[cur][0],{size:16});
    var rec=WHC.filter(function(w){return w[0]===cur;})[0];ktxt(s,fx,fy+187,rec?'Aralashtirish: '+rec[1]:(WH6.indexOf(cur)>=0?'Asosiy his':'Bu bo\'limning ifodasi'),{size:12.5,anchor:'middle',fill:C.muted});
    out(h).innerHTML='<b>'+NAMED[cur][0]+'</b> — Xarita ustidagi nomlar yoki quyidagi tugmalarni bosib ifodani o\'zgartiring. Markazga yaqin bo\'lsa kuchsiz, chetga qarab kuchli his bo\'ladi.';}
  draw();};
/* ---------- 1부 ---------- */
var BROW={up:{bIn:0.5,bOut:0.5},flat:{},down:{bIn:-0.5,bOut:0.3}},EYE={wide:{open:1.25,pupil:0.8},normal:{},smile:{open:0.75,low:0.7}},MOUTH={smile:{mC:0.7},flat:{},frown:{mC:-0.6}};
P.p1_parts=function(h){FPANEL(h,{map:function(v){var p={};[BROW[v.brow],EYE[v.eye],MOUTH[v.mouth]].forEach(function(o){for(var k in o)p[k]=o[k];});if(v.mark){p.blush=0.5;p.lines=3;}return p;},opt:{mark:'moa'},
  extra:function(s,l,v){var x=330;[['Qosh',{up:'Ko\'tarish',flat:'Oddiy',down:'Pasaytirish'}[v.brow]],['Ko\'z',{wide:'Keng ochish',normal:'Oddiy',smile:'Kulib turgan ko\'z'}[v.eye]],['Og\'iz',{smile:'Kulgu',flat:'Yumish',frown:'Tushish'}[v.mouth]],['Belgilar',v.mark?'Qizarish':'Yo\'q']].forEach(function(r,i){el('rect',{x:x,y:40+i*52,width:200,height:40,rx:8,fill:'#f2f6fa',stroke:'#d5dbe2'},s);ktxt(s,x+14,66+i*52,r[0],{size:13,fill:C.muted});ktxt(s,x+186,66+i*52,r[1],{size:14,anchor:'end',fill:C.navy,weight:'bold'});});},
  info:function(ps,v){var n=['up','flat','down'].indexOf(v.brow)*18+['wide','normal','smile'].indexOf(v.eye)*6+['smile','flat','frown'].indexOf(v.mouth)*2+(v.mark?2:1);
    return 'Birikma '+n+'marta / 54 xil variant (qosh 3 × ko\'z 3 × lab 3 × belgi 2) · '+guess(ps[0],['neutral','joy','sad','surprise','anger','trust','confident','serious','doki','shy','sleepy','longing','doubt','eager']);}});};
P.p1_mix=function(h){FPANEL(h,{faces:function(v){var m=mixFace(v.a,v.b,v.w);return [[90,120,46,EMO6[v.a][1],{mark:'moa'},'A '+EMO6[v.a][0]],[280,140,80,m,{mark:'moa'},'Aralashtirilgan yuz'],[470,120,46,EMO6[v.b][1],{mark:'moa'},'B '+EMO6[v.b][0]]];},
  info:function(ps,v){var A=FP(EMO6[v.a][1]),B=FP(EMO6[v.b][1]),m=ps[1];return 'Qoshning ichki qismi = '+f2(v.w,2)+' × '+num(A.bIn)+' + '+f2(1-v.w,2)+' × '+num(B.bIn)+' = <b>'+num(m.bIn)+'</b> · Lab burchagi = <b>'+num(m.mC)+'</b> · '+guess(m);}});};
P.p1_brow=function(h){FPANEL(h,{map:function(v){return {bIn:v.bIn,bOut:v.bOut,bGap:v.gap?0.75:0};},opt:{mark:'moa'},
  extra:function(s,l,v){var x0=320,x1=530,y0=150,k=60;ln(s,x0,y0,x1,y0,{stroke:'#d5dbe2',w:1,dash:'4 4'});ktxt(s,x0,y0+80,'Ichkari (burun tomoni)',{size:12});ktxt(s,x1,y0+80,'Tashqi tomon (quloq tomoni)',{size:12,anchor:'end'});
    var yi=y0-v.bIn*k,yo=y0-v.bOut*k;pth(s,'M'+P2(x0,yi)+' Q'+P2((x0+x1)/2,Math.min(yi,yo)-14)+' '+P2(x1,yo),{stroke:FC.hair,w:12});el('circle',{cx:x0,cy:yi,r:6,fill:C.orange},s);el('circle',{cx:x1,cy:yo,r:6,fill:C.teal},s);
    var sl=v.bIn-v.bOut;lab(s,(x0+x1)/2,40,'Qiyalik = '+num(v.bIn)+' − ('+num(v.bOut)+') = '+num(sl),{size:14});},
  info:function(ps,v){var sl=v.bIn-v.bOut,t;if(v.bIn>0.5&&v.bOut>0.5&&Math.abs(sl)<0.4)t='Ikki uchini birga ko\'tarish — hayratga yaqin';else if(sl>=0.6)t='八 shaklidagi qoshlar — tashvish, qayg\'u, iltijo';else if(sl<=-0.6)t=v.gap?'Ko\'tarilgan qoshlar + peshona ajinlari — g\'azab':'Ko\'tarilgan qoshlar — jiddiylik · qat\'iyat';else t='Deyarli tekis — xotirjam';return 'Qosh qiyaligi <b>'+num(sl)+'</b> → '+t;}});};
P.p1_marks=function(h){FPANEL(h,{map:function(v){return ext(NAMED[v.base][1],{lines:v.lines,sweat:v.sweat,sweatLen:v.slen,tear:v.tear,steam:v.steam?1:0,blush:v.lines?Math.min(1,0.2+v.lines*0.1):(v.base==='shy'?0.3:0)});},opt:{mark:'moa'},
  extra:function(s,l,v){gauge(s,330,60,200,'Qizarish chiziqlari',v.lines,0,8,'#d9536a',v.lines+'Chiziq');gauge(s,330,110,200,'Ter tomchisi',v.sweat,0,3,FC.sweat,v.sweat+' ta');gauge(s,330,160,200,'Ter uzunligi',v.slen,0,1,FC.sweat);gauge(s,330,210,200,'Ko\'z yosh',v.tear,0,2,FC.tear,['Yo\'q','Bir tomchi','Poya'][v.tear]);},
  info:function(ps,v){var t;if(v.slen>=0.7&&v.sweat>=2)t='Uzun oqayotgan ter — issiqdan dalolat berishi mumkin';else if(v.lines>=4)t='Chiziqlar ko\'p — uyat';else if(v.lines>=1)t='Ozgina chiziqlar — uyalish';else if(v.sweat>=1)t='Qisqa ter — taranglik · noqulaylik';else t='Belgilar yo\'q — asosiy yuz o\'zgarishsiz';if(v.lines>=7&&v.sweat>=2)t+=' (belgilar ko\'pligi sababli shovqinli)';return t+' · '+guess(ps[0],['shy','shame','neutral','panic','hot','longing','sad','doki','fear']);}});};
/* ---------- 2부 ---------- */
P.p2_doki=function(h){FPANEL(h,{map:function(v){var p=lerpFace('doki','dokit',v.s);p.lines=v.lines;p.blush=v.lines?0.5:0;p.gx=v.gaze==='away'?-0.7:0;return p;},opt:{mark:'haru'},
  extra:function(s,l,v){gauge(s,330,70,200,'Quvonch·ishonch',1-v.s,0,1,C.orange);gauge(s,330,120,200,'Hayratning ulushi',v.s,0,1,C.teal);gauge(s,330,170,200,'Qizarish chiziqlari',v.lines,0,6,'#d9536a',v.lines+'Chiziq');},
  info:function(ps,v){var t=v.s>=0.6?'Yurak uvishi':v.s<=0.35?'Yurak urishi':'Yurak urishi va cho\'chish orasida';if(!v.lines)t+=' — Lekin qizarish yo\'q '+(v.s>=0.6?'Oddiy hayrat':'Oddiy tabassum')+'ga yaqin';return 'Hayratning ulushi '+f2(v.s,2)+' → <b>'+t+'</b>'+(v.gaze==='away'?' · Nigohni chetga burish orqali uyatchanlik qo\'shiladi':'');}});};
P.p2_tears=function(h){FPANEL(h,{map:function(v){return {bIn:v.brow*0.85,bOut:-v.brow*0.45,low:v.eye,open:1-0.5*v.eye,mC:v.mc,mO:v.mc<-0.5?0.15:(v.mc>0.5?0.3:0.06),tear:v.tear?1:0,hl:2,blush:0.35,lines:1};},opt:{mark:'haru'},
  extra:function(s,l,v){gauge(s,330,80,200,'Qoshlar 八 shaklida',v.brow,0,1,C.purple);gauge(s,330,130,200,'Lab burchagi',v.mc,-1,1,C.orange,num(v.mc));gauge(s,330,180,200,'Kulib turgan ko\'z',v.eye,0,1,C.teal);},
  info:function(ps,v){var t;if(v.mc<=-0.5)t='Qayg\'u (yig\'lash)';else if(v.mc>=0.4&&v.eye>=0.4)t='Quvonchdan yig\'lash';else if(v.brow>=0.4&&v.mc>-0.5)t='Mehr';else t=v.mc>0.3?'Tabassum':'Befarqqa yaqin';return (v.tear?'Ko\'z yoshi bor · ':'Ko\'z yoshsiz · ')+'Lab burchagi '+num(v.mc)+' → <b>'+t+'</b>';}});};
P.p2_shy=function(h){FPANEL(h,{map:function(v){var k=v.k;return {bIn:0.07*k,bOut:-0.02*k,open:0.95-0.02*k,lines:Math.round(0.6*k),blush:k?0.2+0.05*k:0,gx:-0.08*k,wave:0.08*k,mC:0.15,mO:k>=7?0.12:0,sweat:k>=8?1:0};},opt:{mark:'haru'},
  extra:function(s,l,v){var k=v.k;gauge(s,330,50,200,'Chiziqlar = kuch × 0.6',Math.round(0.6*k),0,6,'#d9536a',f2(0.6*k,1)+' → '+Math.round(0.6*k)+'Chiziq');gauge(s,330,100,200,'Qizarish kengligi = 0.2 + 0.05 × kuch',k?0.2+0.05*k:0,0,0.7,FC.blush,f2(k?0.2+0.05*k:0,2));gauge(s,330,150,200,'Nigohni chetga olish = 0.08 × kuch',0.08*k,0,0.8,C.teal,f2(0.08*k,2));gauge(s,330,200,200,'Og\'iz to\'lqini',0.08*k,0,0.8,C.orange,f2(0.08*k,2));},
  info:function(ps,v){var t=v.k===0?'Befarq ifoda':v.k<=3?'Uyalish (kuchsiz)':v.k<=6?'Uyalish va xijolat orasida':'Uyat (kuchli)';return 'Kuch '+v.k+' → <b>'+t+'</b> · Beshta qism birgalikda o\'zgaradi';}});};
P.p2_pout=function(h){FPANEL(h,{map:function(v){return {bIn:-0.5,bOut:0.3,bGap:v.gap?0.9:0,open:0.85,gx:v.gaze==='away'?-0.8:0,puff:v.puff?1:0,pout:v.puff?1:0,teeth:v.teeth?1:0,mO:v.teeth?0.25:0,mC:v.teeth?-0.5:-0.2,lines:v.lines,blush:v.lines?0.4:0};},opt:{mark:'haru'},
  info:function(ps,v){var soft=(v.gaze==='away'?1:0)+(v.puff?1:0)+(v.lines?1:0),hard=(v.gaze==='front'?1:0)+(v.teeth?1:0)+(v.gap?1:0);var t=soft>=2&&hard<=1?'Xafa bo\'lish':hard>=2?'G\'azab':'Xafa bo\'lish va g\'azab orasida';return 'Yumshatish '+soft+' · Kattalashtirish '+hard+' → <b>'+t+'</b>'+(t==='Xafa bo\'lish'&&!v.lines?' (qizarish qo\'shilsa, yoqimli taassurot qoladi)':'');}});};
/* ---------- 3부 ---------- */
P.p3_smile=function(h){FPANEL(h,{map:function(v){return {mC:v.mc,low:v.low,open:1-0.3*v.low,bIn:v.bin,bOut:v.bin*0.3,mO:v.mc>=0.8?0.3:0};},opt:{},
  info:function(ps,v){var t;if(v.mc>=0.8)t='Quvonch';else if(v.low>=0.25&&v.mc>=0.2)t=v.bin>0.35?'Ishonch tabassumi — qoshlar ko\'p ko\'tarilgan, tashvish aralashgan':'Ishonch tabassumi';else if(v.mc>=0.15)t='Faqat og\'iz kulyapti — befarq yoki majburiy kulgiga yaqin';else t='Befarq ifoda';return 'Lab burchagi '+f2(v.mc,2)+' · Pastki qovoq '+f2(v.low,2)+' → <b>'+t+'</b>';}});};
P.p3_sparkle=function(h){FPANEL(h,{map:function(v){return {open:v.open,pupil:v.pupil,hl:v.hl,mC:v.mc,mO:v.mc>0.5?0.25:0.1,bIn:0.5,bOut:0.4,blush:0.2};},opt:{},
  extra:function(s,l,v){var eh=10*v.open,ir=7*v.pupil,ex=415,ey=140,sc=9;el('ellipse',{cx:ex,cy:ey,rx:85,ry:eh*sc/2,fill:'#fff',stroke:FC.ink,'stroke-width':4},s);var cp=el('clipPath',{id:'sp'+(++FID)},el('defs',{},s));el('ellipse',{cx:ex,cy:ey,rx:85,ry:eh*sc/2},cp);var g=el('g',{'clip-path':'url(#'+cp.id+')'},s);el('circle',{cx:ex,cy:ey,r:ir*sc/2,fill:FC.iris},g);el('circle',{cx:ex,cy:ey,r:ir*sc/4.5,fill:'#111522'},g);for(var i=0;i<v.hl;i++)el('circle',{cx:ex-ir*sc*0.18+i*ir*sc*0.2,cy:ey-ir*sc*0.18+i*ir*sc*0.12,r:ir*sc*(0.12-i*0.03),fill:'#fff'},g);
    ln(s,ex+95,ey-eh*sc/2,ex+95,ey+eh*sc/2,{stroke:C.orange,w:2});ktxt(s,ex+100,ey+4,'Ko\'z '+f2(eh,1),{size:12,fill:C.orange});ln(s,ex-ir*sc/2,ey+eh*sc/2+16,ex+ir*sc/2,ey+eh*sc/2+16,{stroke:C.teal,w:2});ktxt(s,ex,ey+eh*sc/2+32,'Qorachiq '+f2(ir,1),{size:12,anchor:'middle',fill:C.teal});},
  info:function(ps,v){var eh=10*v.open,ir=7*v.pupil,r=clamp((eh-ir)/eh,0,1);var t;if(v.hl===0)t='Yorug\'lik aksi yo\'qligi sababli xira yoki sovuq ko\'rinadi';else if(r<=0.36&&v.mc>0.3)t='Porlayotgan ko\'zlar — hayajon · orzu';else if(r>=0.45)t='Oq qism ko\'p — chalkashlik · qo\'rquv tomonida';else t='Oddiy katta ochiq ko\'zlar';return 'Oq qism nisbati = ('+f2(eh,1)+' − '+f2(ir,1)+') ÷ '+f2(eh,1)+' = <b>'+f2(r,2)+'</b> → '+t;}});};
P.p3_serious=function(h){FPANEL(h,{map:function(v){return {bIn:v.bin,bOut:0.2,bGap:v.gap,mC:v.mc,teeth:v.teeth?1:0,mO:v.teeth?0.2:0,open:0.95};},opt:{},
  extra:function(s,l,v){gauge(s,330,90,200,'Qoshlarni yig\'ish (0.45 dan ajinlar)',v.gap,0,1,v.gap>0.45?C.red:C.teal);gauge(s,330,150,200,'Qoshning ichki balandligi',v.bin,-1,0.2,C.navy,num(v.bin));},
  info:function(ps,v){var t;if(v.gap>0.45||v.teeth)t='G\'azab — '+(v.gap>0.45?'Qoshlar orasida ajin paydo bo\'ldi':'tishlarni ko\'rsatdi');else if(v.bin<=-0.2)t='Jiddiylik';else t='Befarq ifoda';return '<b>'+t+'</b>';}});};
P.p3_confident=function(h){FPANEL(h,{map:function(v){return {mC:0.8,mO:0.35,teeth:1,low:v.low,open:1-0.3*v.low,bIn:v.bin,bOut:0.3,bGap:v.gap?0.6:0,sweat:v.sweat,wave:v.gap?0.2:0};},opt:{},
  info:function(ps,v){var t;if(v.low>=0.5)t='Quvonch — ko\'zlar ham keng kulib turadi';else if((v.gap||v.sweat>0)&&v.bin<0.1)t='Mahmadonalik — peshona'+(v.sweat?'·ter':'')+'da bezovtalik sezilib turibdi';else if(v.bin<=-0.2)t='Ishonch';else t='Kulgu (quvonchga yaqin)';return 'Og\'iz bir xil kulgu · ko\'z atrofida kulgu '+f2(v.low,2)+' → <b>'+t+'</b>';}});};
/* ---------- 4부 ---------- */
P.p4_think=function(h){FPANEL(h,{map:function(v){var G={front:[0,0],up:[0.5,-0.8],down:[0.2,0.8],side:[0.9,0]}[v.gaze];return {gx:G[0],gy:G[1],hand:v.hand,bGap:v.gap,bIn:0.2+v.gap*0.3,bOut:-0.1,mC:-0.1,open:0.9};},opt:{mark:'doctor'},
  info:function(ps,v){var t;if((v.gaze==='up'||v.gaze==='down')&&v.hand)t='Tashvish'+(v.gap>0.3?'(chuqurlik)':'');else if(v.gaze==='up'||v.gaze==='down')t='Yengil tashvish';else if(v.gaze==='side')t='Chalg\'ish';else t=v.hand?'Tinglayapti':'Befarq ifoda';if(v.gap>0.6)t+=' — Qoshlar juda yaqinlashib, g\'azablangandek ko\'rinmoqda';return '<b>'+t+'</b>';}});};
P.p4_panic=function(h){FPANEL(h,{map:function(v){return {bIn:0.9*v.raise,bOut:0.8*v.raise,open:1+0.25*v.raise,pupil:v.pupil,mO:v.mo,mC:-0.35*v.mo,wave:0.3*v.mo,sweat:v.sweat};},opt:{mark:'doctor'},
  extra:function(s,l,v){var d=1+0.6*v.raise;gauge(s,330,80,200,'Qosh-ko\'z masofasi (odatda 1.0)',d,1,1.6,C.teal,f2(d,2));gauge(s,330,140,200,'Ochilish nisbati',(d-1),0,0.6,C.orange,f2((d-1)*100,0)+'%');gauge(s,330,200,200,'Qorachiq o\'lchami',v.pupil,0.5,1,C.navy);},
  info:function(ps,v){var d=1+0.6*v.raise,r=d-1,t;if(r>=0.4&&v.pupil<=0.75)t=v.mo>=0.4?'Katta chalkashlik':'Chalkashlik';else if(r>=0.3)t=v.pupil>0.75?'Hayrat':'Hayrat va chalkashlik orasida';else t='Biroz hayratlanish';if(v.sweat>0)t+=' + ter — noqulaylik qo\'shiladi';return 'Ochilish nisbati = ('+f2(d,2)+' − 1) ÷ 1 = <b>'+f2(r*100,0)+'%</b> → '+t;}});};
P.p4_dodge=function(h){FPANEL(h,{faces:function(v){var dr={gx:v.gz==='away'?0.8:-0.4,gy:v.gz==='away'?-0.8:0,mC:0.45,mO:0.3,wave:0.4,sweat:v.sweat,bIn:0.4,bOut:0.3};var hr={open:1-v.half,eyeAsym:v.asym,bIn:(v.asym>0||v.half>0)?-0.4:0,bAsym:v.asym*0.5,mC:-0.3,gx:-0.3};return [[150,140,72,dr,{mark:'doctor'},'Doktor'],[410,140,72,hr,{mark:'haru'},'Haru']];},
  info:function(ps,v){var d=v.gz==='away'?(v.sweat?'Chalkashtirish':'Ayyorona chalg\'ituvchi javob (ter yo\'q)'):'Xotirjam tabassum';var hh=v.asym>=0.3&&v.half>=0.15?'Shubha':v.half>=0.3&&v.asym<0.2?'Uyqusirayotgan ko\'zdek':v.asym>=0.3?'Shubhaga yaqin (ko\'zni biroz ko\'proq yuming)':'Oddiy';return 'Doktor: <b>'+d+'</b> · Haru: <b>'+hh+'</b>';}});};
P.p4_tilt=function(h){FPANEL(h,{map:function(v){return {pitch:v.pitch,mC:0.45,mAsym:v.asym,bAsym:v.asym*0.8,low:v.low,open:0.85,gy:v.pitch>0.2?0.6:(v.pitch<-0.2?-0.6:0),tilt:0};},opt:{mark:'doctor'},
  extra:function(s,l,v){var cx=440,cy=150,a=-v.pitch*30;var g=el('g',{transform:'rotate('+f2(a,1)+' '+cx+' '+(cy+40)+')'},s);el('ellipse',{cx:cx,cy:cy,rx:50,ry:60,fill:FC.skin,stroke:C.ink,'stroke-width':2},g);el('circle',{cx:cx+30,cy:cy-6,r:5,fill:C.ink},g);pth(g,'M'+P2(cx+48,cy+6)+' l10,10 l-10,4',{stroke:C.ink,w:2});pth(g,'M'+P2(cx+20,cy+32)+' q14,6 24,-4',{stroke:C.ink,w:2});
    var gy=v.pitch>0.2?1:(v.pitch<-0.2?-1:0);arrow(s,cx+40,cy-6,cx+120,cy-6+gy*(v.pitch>0.2?40:-40)*(gy?1:0),{stroke:C.orange,w:2,head:9});ktxt(s,cx,cy+120,v.pitch>0.2?'Iyakni ko\'tarib, pastga qarash':v.pitch<-0.2?'Iyakni tortib, yuqoriga qarash':'Bosh tekis',{size:13,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){var t;if(v.pitch>=0.45)t='Mensimaslik';else if(v.pitch<=-0.3&&v.asym>=0.3)t='Yashirin niyat';else if(v.pitch<=-0.3)t='Atrofga qarab turish (yuqoriga qarash)';else t=v.asym>=0.3?'Masxaralovchi tabassum':'Ishonch tabassumiga yaqin';return 'Bosh '+num(v.pitch)+' · Bir lab burchagi '+f2(v.asym,2)+' → <b>'+t+'</b>';}});};
/* ---------- 5부 ---------- */
P.p5_sleepy=function(h){FPANEL(h,{map:function(v){if(v.yawn)return {open:0.05,cc:0,mO:1,mW:1.1,tear:1,bIn:0.2,bOut:-0.3,tilt:8,teeth:0};var k=v.k;return {open:Math.max(0.12,1-k),bIn:0.1*k,bOut:-0.35*k,mO:0.14*k,tilt:14*k,gy:0};},opt:{mark:'haru'},
  extra:function(s,l,v){var vis=v.yawn?0:Math.max(0.12,1-v.k);var ex=440,ey=150,R=60;el('circle',{cx:ex,cy:ey,r:R,fill:FC.iris},s);el('rect',{x:ex-R-4,y:ey-R-4,width:2*R+8,height:(1-vis)*2*R+4,fill:FC.skin,stroke:C.ink,'stroke-width':3},s);ln(s,ex-R-10,ey-R+(1-vis)*2*R,ex+R+10,ey-R+(1-vis)*2*R,{stroke:C.ink,w:4});ktxt(s,ex,ey+R+26,'Ko\'rinadigan qorachiq '+f2(vis,2),{size:13,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){if(v.yawn)return '<b>Esnash</b> — ko\'zlar yumilgan, og\'iz katta ochilgan, ko\'z kakilarida yosh';var vis=Math.max(0.12,1-v.k);var t=vis>=0.75?'Oddiy':vis>=0.45?'Holsizlik':vis>=0.2?'Uyquchanlik':'Tez orada uxlab qoladi';return 'Ko\'rinadigan qorachiq = (10 − '+f2(10*(1-vis),1)+') ÷ 10 = <b>'+f2(vis,2)+'</b> → '+t+' · Pastki qovoq o\'zgarishsiz';}});};
P.p5_temp=function(h){FPANEL(h,{map:function(v){var t=v.t;if(t>=30){var k=clamp((t-25)/15,0,1);return {bIn:0.5*k,bOut:-0.3*k,open:1-0.4*k,mC:-0.3*k,mO:0.3*k,mW:1.1,sweat:Math.round(3*k),sweatLen:1,blush:0.5*k,steam:k>0.6?1:0};}if(t<=5){var c=clamp((10-t)/20,0,1);return {bIn:0.3*c,bGap:0.7*c,open:1-0.45*c,mO:0.2*c,mW:1-0.4*c,teeth:c>0.5?1:0,wave:0.6*c,blush:0.45*c,shake:c>0.4?1:0};}return {};},opt:{mark:'moa'},
  extra:function(s,l,v){var x=310,y0=40,H=220;el('rect',{x:x,y:y0,width:24,height:H,rx:12,fill:'#eef2f6',stroke:'#c3cbd5'},s);var t=clamp((v.t+10)/50,0,1);el('rect',{x:x+5,y:y0+H*(1-t),width:14,height:H*t,rx:7,fill:v.t>=30?C.red:v.t<=5?C.blue:C.green},s);ktxt(s,x+40,y0+H*(1-t)+5,v.t+'℃',{size:15,fill:C.ink,weight:'bold'});    ktxt(s,x+70,80,'30℃↑ mushaklar bo\'shashadi',{size:12.5,fill:C.red});ktxt(s,x+70,104,'Og\'iz ochiq · ko\'z burchagi tushgan · uzun ter · bug\'',{size:11.5});ktxt(s,x+70,210,'5℃↓ mushaklar qisqaradi',{size:12.5,fill:C.blue});ktxt(s,x+70,234,'Qoshlar orasi · lab uchi yig\'ilgan · titroq · qizil yonoqlar',{size:11.5});},
  info:function(ps,v){return v.t>=30?'<b>Issiqlik</b> — mushaklar bo\'shashadigan yo\'nalish':v.t<=5?'<b>Sovuq</b> — mushaklar qisqaradigan yo\'nalish':'<b>Oddiy</b> — harorat yuzni sezilarli o\'zgartirmaydi';}});};
P.p5_pain=function(h){FPANEL(h,{map:function(v){var b=v.mode==='endure'?NAMED.endure[1]:NAMED.sick[1];return ext(b,{dark:v.dark,bGap:v.gap,noseWr:v.nose?0.8:0});},opt:{mark:'doctor'},
  info:function(ps,v){var t;if(v.nose&&v.gap>0.4)t='Chidash — kuch yuz markaziga to\'planadi';else if(v.dark>=0.4)t='Badan yomon (isitma) — ko\'z ostida soya';else if(v.gap>0.6)t='Qovoq solish — g\'azabga o\'xshab ko\'rinishi mumkin';else t='Biroz charchagan yuz';return '<b>'+t+'</b>';}});};
var FOOD={bite:['Tishlash',{mO:0.8,mC:0.5,teeth:1,open:0.9,low:0.3,blush:0.3},'Keng ochilgan og\'iz + ko\'tarilgan lab burchagi + tishlar'],yummy:['Mazali',NAMED.yummy[1],'Yumuq ko\'zlar (yuqoriga egilgan chiziq) + to\'lgan yonoqlar + qizarish'],yuck:['Mazasiz',NAMED.yuck[1],'Pastki lab ko\'tarilgan jirkanish og\'zi + qisilgan ko\'zlar + ter'],
  spicy:['Achchiq-chuchuk ta\'m',{bIn:-0.2,bGap:0.9,open:0.08,cc:0,pout:1,noseWr:0.8,sweat:2,blush:0.5,lines:2},'Ko\'z, lab va qoshlar o\'rtaga qarab qisiladi'],eager:['Shoshib-pishib',{bIn:-0.3,bOut:0.3,open:1.1,gy:0.8,mO:0.3,puff:1,sweat:1},'Nigoh ovqatga (pastga) qadalgan + shishgan yanoqlar + ko\'tarilgan qoshlar'],
  drink:['Bir piyola ichgan yuz',{bIn:0.4,bOut:-0.25,open:0.08,cc:1,mC:0.8,mO:0.7,blush:0.9,lines:4,tilt:6},'Mushaklar bo\'shashadi va ifoda kattalashadi + qizil yonoqlar (kattalarning yengil uchrashuvi)']};
P.p5_food=function(h){FPANEL(h,{map:function(v){return FOOD[v.r][1];},opt:{mark:'moa'},
  extra:function(s,l,v){el('ellipse',{cx:440,cy:250,rx:90,ry:24,fill:'#fff',stroke:'#c3cbd5','stroke-width':2},s);el('ellipse',{cx:440,cy:244,rx:60,ry:12,fill:v.r==='drink'?'#e7eef7':'#f6e3c8'},s);ktxt(s,440,120,FOOD[v.r][0],{size:18,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){return '<b>'+FOOD[v.r][0]+'</b> — '+FOOD[v.r][2];}});};
/* ---------- 6부 ---------- */
P.p6_shout=function(h){FPANEL(h,{map:function(v){var mc=-(-0.1*v.mo+v.pos*0.7*v.mo)/0.09;return {mO:v.mo,mC:clamp(mc,-6,1),teeth:1,tongue:1,pupil:v.pupil,bIn:-0.7,bOut:0.45,bGap:0.55,open:1.05};},opt:{mark:'haru'},
  extra:function(s,l,v){var x=440,top=90,Hm=150*v.mo,w=110,cy=top+Hm*v.pos;el('path',{d:'M'+P2(x-w,cy)+' Q'+P2(x,top-20)+' '+P2(x+w,cy)+' Q'+P2(x,top+Hm*1.3)+' '+P2(x-w,cy)+'Z',fill:FC.lip,stroke:C.ink,'stroke-width':3},s);
    ln(s,x-w-20,top+Hm*0.5,x+w+20,top+Hm*0.5,{stroke:PC.guide,w:1.5,dash:'6 4'});el('circle',{cx:x-w,cy:cy,r:6,fill:C.orange},s);el('circle',{cx:x+w,cy:cy,r:6,fill:C.orange},s);ktxt(s,x,top+Hm+60,'Og\'iz balandligi '+f2(40*v.mo,0)+'px → lab burchagi '+f2(40*v.mo*v.pos,0)+'px pastda',{size:12.5,anchor:'middle',fill:C.ink});},
  info:function(ps,v){var t=v.pos>=0.35&&v.pos<=0.65?'Baqiriq':v.pos<0.25?'Esnash yoki hayratdagidek faqat pastga ochilgan og\'iz':'Lab burchagi juda pastda — yig\'lash yoki qovoq solish tomonida';return 'Lab burchagi o\'rni '+f2(v.pos,2)+'(o\'rtasi 0.5) → <b>'+t+'</b>'+(v.pupil<=0.7&&t==='Baqiriq'?' · Kichik qora qorachiq bilan hujumkor baqiriq':'');}});};
P.p6_spell=function(h){FPANEL(h,{map:function(v){var p=lerpFace('neutral','shout',v.focus);if(v.focus<0.5){p.open=lerp(0.45,1,v.focus*2);p.mO=Math.max(p.mO,0.12);}p.under=v.under;return p;},opt:{mark:'haru'},
  extra:function(s,l,v){var x=440,y=250;el('line',{x1:x-60,y1:y+30,x2:x+20,y2:y-60,stroke:'#8a6d3b','stroke-width':6,'stroke-linecap':'round'},s);el('circle',{cx:x+24,cy:y-66,r:10+v.under*16,fill:'#ffe680',opacity:f2(0.4+0.6*v.under,2)},s);for(var i=0;i<6;i++){var a=rad(-90+i*60);ln(s,x+24+Math.cos(a)*16,y-66+Math.sin(a)*16,x+24+Math.cos(a)*(22+v.under*20),y-66+Math.sin(a)*(22+v.under*20),{stroke:'#e8a317',w:2,op:v.under});}ktxt(s,x,60,v.under>=0.5?'Yorug\'lik pastdan keladi':'Yorug\'lik yuqoridan keladi',{size:13,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){return (v.focus<0.4?'Xotirjam iboralar':v.focus>0.6?'Baqiriq bilan aytiladigan iboralar':'Iboralar — xotirjamlik va baqiriq orasida')+' · '+(v.under>=0.5?'<b>Pastdan yorug\'lik</b>: ko\'z ustlari va peshona soyada qolib, sirli ko\'rinadi':'<b>Oddiy yorug\'lik</b>: sehrli sahna oddiy ko\'rinadi');}});};
P.p6_impact=function(h){FPANEL(h,{map:function(v){return {eyeAsym:v.asym,bIn:-0.4,bOut:0.3,bGap:0.5,bAsym:v.asym*0.4,open:1,teeth:v.teeth?1:0,mO:v.teeth?0.22:0.1,mC:-0.3,tilt:v.tilt,sweat:1};},opt:{mark:'haru'},
  extra:function(s,l,v){var r=1-0.6*v.asym;gauge(s,330,90,200,'Kattaroq ko\'z balandligi',10,0,10,C.navy,'10');gauge(s,330,140,200,'Kichikroq ko\'z balandligi',10*r,0,10,C.orange,f2(10*r,1));gauge(s,330,190,200,'Assimetrik nisbat',r,0,1,r<=0.6?C.red:C.teal,f2(r,2));},
  info:function(ps,v){var r=1-0.6*v.asym,t=r<=0.6?'Zarba lahzasi':r<0.85?'Qovoq solishda biroz zarba':'Ikki tomoni bir xil — qovoq solish · g\'azab';return 'Assimetrik nisbat = '+f2(10*r,1)+' ÷ 10 = <b>'+f2(r,2)+'</b> → '+t;}});};
P.p6_faint=function(h){FPANEL(h,{map:function(v){return {bIn:0.7*v.brow,bOut:-0.3*v.brow,open:0.05,cc:+v.cc,mO:0.12,tilt:v.tilt,sweat:v.sweat};},opt:{mark:'haru'},
  info:function(ps,v){var t;if(v.brow>=0.4&&+v.cc===0)t='Yiqilish';else if(v.brow<0.25&&+v.cc===-1)t='Uyqu';else t='Noaniq — qosh va yumuq ko\'zni bir tomonga moslang';if(t==='Yiqilish'&&v.tilt>=18)t+='(bosh kuchli egilgan, kuch yo\'qolgan)';return '<b>'+t+'</b>';}});};
/* ---------- 7부 ---------- */
var XF={emo:{shy:'shy',serious:'serious',dokit:'startled affection (heart-fluttering)',confident:'confident'},
  brow:{worried:'inner ends of the eyebrows raised (worried slant)',low:'inner eyebrows slightly lowered, NO furrow between the brows',up:'eyebrows raised high',furrow:'brows pulled together with a deep furrow'},
  eye:{away:'eyes glancing away to the side',front:'steady gaze straight ahead',wide:'eyes wide with large irises and two highlights',half:'eyes smiling only slightly'},
  mouth:{wave:'slightly wavy small mouth',down:'lips closed with corners slightly down',small:'small round open mouth with corners slightly lifted',grin:'grin showing teeth'},
  mark:{b2:'2–3 short diagonal blush hatch lines on each cheek',b4:'4 blush hatch lines on each cheek',none:'no symbols',sweat:'one small sweat drop on the temple'},
  k:{slight:'slight',clear:'clear',intense:'intense'},
  who:{moa:"Moa (adult in her twenties) with EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear, long ash-beige wavy hair, amber eyes — attach refs/moa_sheet.png",name:'Moa'},
  frame:{bust:'bust portrait, plain white background',none:''}};
var XK=['emo','brow','eye','mouth','mark','k','who','frame'],XN={emo:'His nomi',brow:'Qosh',eye:'Ko\'z',mouth:'Og\'iz',mark:'Belgilar',k:'Kuch',who:'Shaxs · doimiy qiymatlar',frame:'Kompozitsiya va fon'};
function exprPrompt(o){var score=0,miss=[],warn=[];XK.forEach(function(k){if(o[k]&&o[k]!=='none'||(k==='mark'&&o[k]==='none')||(k==='frame'&&o[k]==='bust'))score++;else miss.push(XN[k]);});
  if(o.emo==='shy'&&o.eye==='front')warn.push('Uyalish, lekin to\'g\'ri qarash — nigohni chetga olish kerak.');if(o.emo==='serious'&&o.brow==='furrow')warn.push('Jiddiylikda peshona ajinlari — g\'azablangan yuz bo\'ladi.');if(o.emo==='serious'&&o.mouth==='grin')warn.push('Jiddiylikka tishlar ko\'rinadigan kulgu to\'g\'ri kelmaydi.');
  if(o.emo==='dokit'&&o.mark==='none')warn.push('Yurak uvishida belgi bo\'lmasa, bu oddiy hayratlanish bo\'ladi.');if(o.emo==='confident'&&o.eye==='away')warn.push('Ishonch nigohni chetga olmaydi.');if(o.who==='name')warn.push('Faqat nom bilan yuz o\'zgaradi — doimiy qiymatlar va asosiy varaqni ishlating.');if(o.frame==='none')warn.push('Kompozitsiyani yozmasangiz, ifodalarni solishtirish qiyin bo\'ladi.');
  var t=[];if(o.who)t.push(XF.who[o.who]+'.');if(o.emo)t.push('Expression: '+(o.k?XF.k[o.k]+' ':'')+XF.emo[o.emo]+'.');['brow','eye','mouth','mark'].forEach(function(k){if(o[k])t.push(XN[k]==='Qosh'?'Brows — '+XF.brow[o.brow]+'.':k==='eye'?'Eyes — '+XF.eye[o.eye]+'.':k==='mouth'?'Mouth — '+XF.mouth[o.mouth]+'.':'Marks — '+XF.mark[o.mark]+'.');});if(o.frame==='bust')t.push(XF.frame.bust+'.');t.push('No text, no letters, adult proportions.');
  return {text:t.join('\n'),score:score,miss:miss,warn:warn};}
function exprFace(o){var p={};if(o.emo)p=FP(NAMED[o.emo][1]);var B={worried:{bIn:0.6,bOut:-0.2,bGap:0},low:{bIn:-0.45,bOut:0.2,bGap:0},up:{bIn:0.8,bOut:0.7,bGap:0},furrow:{bIn:-0.8,bOut:0.4,bGap:0.9}},Y={away:{gx:-0.8,open:0.85},front:{gx:0,gy:0},wide:{open:1.2,hl:2,pupil:1},half:{low:0.15}},M={wave:{wave:0.5,mO:0,mC:0.1},down:{mC:-0.2,mO:0,teeth:0},small:{mO:0.35,mC:0.2,mW:0.7,teeth:0},grin:{mC:0.8,mO:0.35,teeth:1}},K={b2:{lines:3,blush:0.4},b4:{lines:4,blush:0.6},none:{lines:0,blush:0,sweat:0},sweat:{sweat:1}};
  [B[o.brow],Y[o.eye],M[o.mouth],K[o.mark]].forEach(function(x){if(x)for(var k in x)p[k]=x[k];});var m={slight:0.6,clear:1,intense:1.3}[o.k]||1;['bIn','bOut','mC','mO'].forEach(function(k){if(p[k]!=null)p[k]*=m;});if(p.lines)p.lines=Math.round(p.lines*m);return FP(p);}
function exprForm(box,on){var c=box;var F={};return {get:function(){var o={};XK.forEach(function(k){var e=c.querySelector('[name='+k+']');o[k]=e?e.value:'';});return o;}};}
P.p7_prompt=function(h){var W=560,H=300;var pb=document.createElement('div');pb.className='promptbox';pb.innerHTML='<b>Yig\'ilgan ifoda matni</b><pre aria-live="polite"></pre><button type="button" class="btn copy">Nusxalash</button>';h.parentNode.appendChild(pb);
  var F=exprForm(ctl(h));function draw(){var o=F.get(),r=exprPrompt(o);var s=svgOf(h,W,H,'Yig\'ilgan jumlaga muvofiq chizilgan namuna yuz');el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);face(s,420,140,78,exprFace(o),{mark:o.who==='moa'?'moa':''});
    XK.forEach(function(k,i){var ok=!!o[k];el('rect',{x:120,y:16+i*33,width:ok?150:30,height:22,rx:5,fill:ok?C.teal:'#e3e8ee'},s);ktxt(s,112,32+i*33,XN[k],{size:12.5,anchor:'end',fill:C.ink});});
    pb.querySelector('pre').textContent=r.text;out(h).innerHTML='Tekshiruv ro\'yxati <b>'+r.score+' / 8</b>'+(r.miss.length?' · Yetishmayotgan: '+r.miss.join(', '):'')+(r.warn.length?'<br>'+tag(false,'⚠ '+r.warn.join(' ')):'<br>'+tag(true,'Ziddiyat yo\'q'));}
  allIn(h,draw);draw();};
P.p7_anchor=function(h){var W=560,H=300,seed=7;seg2(h,function(){seed++;draw();});allIn(h,draw);
  function draw(){var v=vals(h),p=v.p,n=v.n,all=Math.pow(p,n);var s=svgOf(h,W,H);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);var r=rng(seed*97+n);var bad=0;
    for(var i=0;i<n;i++){var x=40+(i%8)*68,y=50+Math.floor(i/8)*84;var ok=r()<p;if(!ok)bad++;face(s,x,y,22,{mC:0.4,low:0.3},{mark:ok?'moa':'',hair:ok?FC.hair:'#8a5a3c',body:false});if(!ok)el('circle',{cx:x+18,cy:y-24,r:8,fill:C.red},s);}
    lab(s,W/2,H-12,'(bitta kartaning to\'g\'ri chiqish ehtimoli)^karta soni = '+f2(p,2)+'^'+n+' = '+f2(all,3),{size:14});
    out(h).innerHTML='Hammasi bir xil Moa bo\'lish ehtimoli <b>'+f2(all,2)+'</b> · Ushbu tanlovda boshqa odam aralashgan karta <b>'+bad+'</b>karta (qizil nuqta) — ehtimol past bo\'lsa, bir-ikki karta xato bo\'lishi tez-tez uchraydi.';}
  draw();};
P.p7_style=function(h){FPANEL(h,{map:function(v){var k=v.k,st=v.st;if(st==='anime')return {bIn:0.07*k,gx:-0.06*k,wave:0.07*k,lines:Math.round(0.6*k),blush:0.2+0.05*k,sweat:k>=7?1:0,mC:0.15};if(st==='semi')return {bIn:0.06*k,gx:-0.06*k,wave:0.03*k,lines:0,blush:0.08*k,hl:2,mC:0.15};return {bIn:0.05*k,gx:-0.05*k,lines:0,blush:0.06*k,hl:1,mC:0.12,dark:0.03*k,furrow:k>=6?0.4:0};},
  opt:{},extra:function(s,l,v){var T={anime:['Belgilar soni va kattaligi','Chiziqli qizarish','Ter tomchisi','Ko\'z va lab mubolag\'asi'],semi:['Belgilarni kamaytiring','Och qizarish','Nam ko\'z (yorug\'lik akslari)','Mushaklar biroz'],real:['Belgilarsiz','Terining qizilligi','Ko\'z atrofidagi kichik ajinlar','Nam ko\'z']}[v.st];ktxt(s,330,70,{anime:'Anime uslubi',semi:'Yarim realistik',real:'Realistik uslub'}[v.st]+'ning kuch vositasi',{size:15,fill:C.ink,weight:'bold'});T.forEach(function(t,i){el('rect',{x:330,y:90+i*42,width:200,height:32,rx:8,fill:'#f2f6fa',stroke:'#d5dbe2'},s);ktxt(s,344,111+i*42,t,{size:13,fill:C.navy});});},
  info:function(ps,v){return 'Kuch '+v.k+' · '+{anime:'Anime uslubi — belgi bilan ko\'tariladi',semi:'Yarim realistik — belgilarni kamaytirib, teri va ko\'z orqali',real:'Realistik uslub — belgisiz, teri rangi, ajinlar va nam ko\'z bilan (xayoliy voyaga yetgan model)'}[v.st];}});};
var SHEET12=['neutral','trust','joy','shy','surprise','dokit','serious','anger','sad','longing','panic','sleepy'];
P.p7_sheet=function(h){var W=560,H=340,mode='one';seg2(h,function(x){mode=x;draw();});allIn(h,draw);
  function draw(){var v=vals(h),p=v.p;var s=svgOf(h,W,H);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);var r=rng(11+Math.round(p*100));
    SHEET12.forEach(function(k,i){var x=70+(i%4)*140,y=56+Math.floor(i/4)*98;var ok=mode==='one'?true:r()<p;el('rect',{x:x-62,y:y-48,width:124,height:92,rx:6,fill:'#fff',stroke:ok?'#d5dbe2':C.red,'stroke-width':ok?1:2.4},s);face(s,x,y,26,NAMED[k][1],{mark:ok?'moa':'',hair:ok?FC.hair:'#8a5a3c',body:false});ktxt(s,x,y+40,NAMED[k][0],{size:10.5,anchor:'middle',fill:C.muted});});
    var all=Math.pow(p,12);out(h).innerHTML=mode==='one'?'Bittadan: bir varaqqa o\'rtacha 1 ÷ '+f2(p,2)+' = '+f2(1/p,2)+'marta → 12 karta bo\'lsa <b>'+f2(12/p,1)+'</b> marta (ko\'rib chiqiladigan rasm '+f2(12/p,1)+'ta). Faqat xato varaqlarni qayta bajaring.':'12 varaqni birdaniga: hammasi to\'g\'ri bo\'lish ehtimoli '+f2(p,2)+'^12 = '+f2(all,3)+' → O\'rtacha <b>'+f2(1/all,1)+'</b> marta tanlash, ko\'rib chiqiladigan rasmlar taxminan <b>'+f2(12/all,0)+'ta</b>. Qizil chegara — bu tanlovda boshqa odam aralashgan varaq.';}
  draw();};
/* ---------- 8부 ---------- */
var CHECK8=['① His — maqsadli his va nisbat mosmi','② Qismlar — qoshlar, ko\'zlar, lab, nigoh, bosh mosmi','③ Kuchi — juda kuchsiz yoki kuchli emasmi','④ Belgilar — qizarish, ter, ko\'z yoshi mosmi','⑤ Doimiy qiymatlar — bir xil odam va yoshmi'];
var FAIL8=[1,1,1,2,3,3,4,3];
var FAILWHY8=['His nomi bor edi, lekin qoshlar, ko\'zlar va lab bo\'yicha ko\'rsatma yo\'q edi, shuning uchun to\'rt karta bir xil tabassumga aylandi.','Ishonch, lekin ko\'zlari ham keng kulgan.','Qoshlar orasidagi bitta ajin jiddiylikni g\'azabga aylantirdi.','His yo\'nalishi to\'g\'ri, lekin kuchi juda katta bo\'lib, ho\'ngrab yig\'lashga aylandi.','Uyalishning qizarish belgisi tushib qolgan.','Yashirin his-tuyg\'uning belgisi (tebranuvchi nigoh · ter) tushib qolgan.','Ifoda to\'g\'ri, lekin lenta o\'rni va bosh bandi almashgan.','Qisqa ter tomchisi bo\'lgani uchun, u asabiylik sifatida o\'qildi.'];
P.p8_check=function(h){var c=ctl(h),sel=c.querySelector('select');h.innerHTML='';var list=document.createElement('div');list.style.cssText='display:flex;flex-direction:column;gap:6px';h.appendChild(list);var done=0;
  function build(){list.innerHTML='';done=0;CHECK8.forEach(function(t,i){var b=document.createElement('button');b.type='button';b.className='btn';b.style.textAlign='left';b.textContent=t;b.addEventListener('click',function(){press(i,b);});list.appendChild(b);});out(h).innerHTML='Tekshiruv ro\'yxatini <b>yuqoridan</b> bosib ko\'ring.';}
  function press(i,b){var f=+sel.value,at=FAIL8[f];if(done>=99)return;if(i!==done){out(h).innerHTML='Tartib bo\'yicha! Avval <b>'+CHECK8[done].split(' — ')[0]+'</b>ga qarang. His\'dan doimiy qiymatgacha bo\'lgan tartib.';return;}
    if(i<at){b.style.borderColor=C.green;b.style.background='#ecf7ef';b.textContent=CHECK8[i]+' — O\'tdi';done++;out(h).innerHTML=CHECK8[i].split(' — ')[0]+' O\'tdi. Keyingi bandga o\'ting.';}
    else{b.style.borderColor=C.red;b.style.background='#fdeceb';b.textContent=CHECK8[i]+' — Shu yerda to\'xtadi';done=99;out(h).innerHTML='<b>'+CHECK8[i].split(' — ')[0]+'</b>da birinchi marta to\'xtadi: '+FAILWHY8[f]+' Quyidagi muvaffaqiyatsiz karta f'+(f+1)+'da tuzatiladigan qismga qarang.';}}
  sel.addEventListener('change',build);build();};
P.p8_drift=function(h){FPANEL(h,{map:function(v){return {pupil:v.big?1.15:0.95,open:v.big?1.15:1,hl:v.big?2:1,mW:v.small?0.5:1,pout:v.small?1:0,blush:v.blush?0.9:0,lines:v.blush?2:0,puff:v.puff?1:0,mC:0.2};},opt:function(v){return {nonose:v.short};},extra:function(s,l,v){var n=['big','small','blush','puff','short'].filter(function(k){return v[k];}).length;gauge(s,330,100,200,'Yoshroq ko\'rinish belgisi',n,0,5,n>=4?C.red:n>=2?C.orange:C.teal,n+' / 5');ktxt(s,330,170,n<=1?'Kattaga o\'xshaydi':n<=3?'Yoshroq ko\'rina boshlaydi':'Bolaga o\'xshab ko\'rinadi — voyaga yetgan yosh va nisbatlarni yozing',{size:13,fill:n>=4?C.red:C.ink,weight:'bold'});},
  info:function(ps,v){var n=['big','small','blush','puff','short'].filter(function(k){return v[k];}).length;return 'Belgi '+n+' ta — '+(n<=1?'Yaxshi':n<=3?'Diqqat: jumlada adult in her twenties ni':'Xavf: ifoda kuchini belgiga o\'tkazing va yuz nisbatlarini saqlang');}});
};
/* ===================== 실전 연습장 ===================== */
function practice(){tpl();var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'assemble');
  assemble();mixer();workshop();desk();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
/* 표정 조립대: 목표마다 판정 규칙 */
var ASM={serious:['Jiddiylik',function(v){return [['Qoshning ichki qismi pasaygan (−0.25 dan past)',v.bIn<=-0.25],['Qoshlar orasida ajin yo\'q (0.45 dan past)',v.bGap<0.45],['Lab burchagini biroz tushirish (−0.5~0)',v.mC<=0&&v.mC>=-0.5&&v.mO<0.15],['Belgilar yo\'q',v.lines===0&&v.sweat===0]];}],
 dokit:['Yurak uvishi',function(v){return [['Qoshlar ko\'tarilgan (0.5 dan yuqori)',v.bIn>=0.5],['Katta ochilgan ko\'z (1.1 dan yuqori)',v.open>=1.1],['Og\'iz ochiq · lab burchagi 0 dan yuqori',v.mO>=0.2&&v.mC>=0],['Qizarish chiziqlari 3 tadan ko\'p',v.lines>=3]];}],
 dodge:['Chalkashtirish',function(v){return [['Nigoh yuqoriga qochadi (−0.5 dan past)',v.gy<=-0.5],['Lab burchagini ko\'tarish (0.2 dan yuqori)',v.mC>=0.2],['Og\'iz ochiq (0.1 dan yuqori)',v.mO>=0.1],['1 tadan ortiq ter',v.sweat>=1]];}],
 sleepy:['Uyqu',function(v){return [['Yuqori qovoqni tushirish (0.45 dan past)',v.open<=0.45],['Qoshlar tushgan (tashqi qism 0 dan past)',v.bOut<=0],['Og\'iz kulmaydi (−0.3~0.2)',v.mC<=0.2&&v.mC>=-0.3],['Qizarish · ter yo\'q',v.lines===0&&v.sweat===0]];}]};
function assemble(){var S=document.getElementById('assemble');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value;var v={};['bIn','bOut','bGap','open','gy','mC','mO','lines','sweat'].forEach(function(n){v[n]=+q(n).value;});var it=ASM[tk][1](v);var all=it.every(function(x){return x[1];});if(all&&touched)hit[tk]=1;
    board(S.querySelector('.board'),it.map(function(x){return [x[0],x[1]?'To\'g\'ri':'Hali',x[1]];}));
    var s=sv(S,'.g1',430,320,'Mening yuzim');face(s,215,140,86,{bIn:v.bIn,bOut:v.bOut,bGap:v.bGap,open:v.open,gy:v.gy,mC:v.mC,mO:v.mO,lines:v.lines,blush:v.lines?0.2+0.08*v.lines:0,sweat:v.sweat},{mark:'moa'});lab(s,215,312,'Mening yuzim');
    var s2=sv(S,'.g2',360,320,'Maqsad namunasi');face(s2,180,140,80,NAMED[tk][1],{mark:'moa'});lab(s2,180,312,'Maqsad: '+ASM[tk][0]+(hit[tk]?' ✓':''));
    var M=[!!hit.serious,!!hit.dokit,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','Doktor','Maqsad: '+ASM[tk][0]+'. To\'g\'ri bandlar '+it.filter(function(x){return x[1];}).length+' / 4.'],['moa','e10','Moa',all?'Baholovchilar '+ASM[tk][0]+' sifatida o\'qildi!':'Hali mos kelmagan qismlar bor. Yuqoridagi taxtadagi qizil chiziqlarga qarang.'],['fruitfly','e09','Meva pashshasi',tk==='serious'?'Jiddiylikda kalit — peshonani bo\'sh qoldirish.':tk==='dokit'?'Yurak uvishi — hayratlanishga qizarish qo\'shiladi.':tk==='dodge'?'Chalkashtirish — nigoh qochadi va ter chiqadi.':'Uyquda faqat yuqori qovoq tushadi.']]);}
  wire(S,upd);upd();}
/* 감정 믹서 */
var MIX={dokit:['Yurak uvishi','surprise','joy',0.5],longing:['Mehr','sad','joy',0.6],panic:['Chalkashlik','surprise','fear',0.5],scorn:['Mensimaslik','disgust','anger',0.5]};
function mixer(){var S=document.getElementById('mixer');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value,T=MIX[tk],a=q('a').value,b=q('b').value,w=+q('w').value;var wa=a===T[1]?w:(b===T[1]?1-w:null);var pair=(a===T[1]&&b===T[2])||(a===T[2]&&b===T[1]);var okW=pair&&wa!=null&&Math.abs(wa-T[3])<=0.15+1e-9;if(pair&&okW&&touched)hit[tk]=1;
    board(S.querySelector('.board'),[['Ikki his',EMO6[a][0]+' + '+EMO6[b][0],pair],['Nisbat',EMO6[a][0]+' '+f2(w,2)+' : '+EMO6[b][0]+' '+f2(1-w,2),okW],['Yasalgan ifoda',ASM[tk]?ASM[tk][0]:T[0],pair&&okW],['Topilgan ifoda',Object.keys(hit).length+' / 4',Object.keys(hit).length===4]]);
    var m=mixFace(a,b,w);var s=sv(S,'.g1',430,320,'Aralashtirilgan yuz');face(s,70,110,40,EMO6[a][1],{mark:'haru',body:false});lab(s,70,190,'A '+EMO6[a][0],{size:12});face(s,360,110,40,EMO6[b][1],{mark:'haru',body:false});lab(s,360,190,'B '+EMO6[b][0],{size:12});face(s,215,140,80,m,{mark:'haru'});lab(s,215,312,'Aralashtirilgan yuz');
    var s2=sv(S,'.g2',360,320,'Maqsad namunasi');face(s2,180,140,80,NAMED[tk][1],{mark:'haru'});lab(s2,180,312,'Maqsad: '+T[0]+(hit[tk]?' ✓':''));
    var M=[!!hit.dokit,!!hit.panic,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','Doktor','Aralashtirilgan qiymat = nisbat × A + (1 − nisbat) × B. Qoshning ichki qismi '+num(m.bIn)+', ʻogʻzining burchagi '+num(m.mC)+'.'],['haru','e10','Haru',pair?(okW?'Ikkala his ham, nisbat ham to\'g\'ri chiqdi!':'His to\'g\'ri, lekin nisbatni biroz o\'zgartirib ko\'ring.'):'Bu ifodaga kiradigan ikki his-tuyg\'uni qayta tanlang.'],['fruitfly','e09','Meva pashshasi','Maslahat: '+T[0]+'— qo\'shni ikki his-tuyg\'uning birikmasi (mundarija ifodalar xaritasi).']]);}
  wire(S,upd);upd();}
/* 표정 문장 공방 */
function workshop(){var S=document.getElementById('workshop');if(!S)return;var touched=false;var box=S.querySelector('.ow');
  var SEL={emo:[['','(tanlash)'],['shy','Uyalish'],['serious','Jiddiylik'],['dokit','Yurak uvishi'],['confident','Ishonch']],brow:[['','(tanlash)'],['worried','八 shakli (ichki uchlari ko\'tarilgan)'],['low','Ichkariga tushirish, peshona ajinsiz'],['up','Hammasini ko\'tarish'],['furrow','Qoshlar orasidagi ajin']],eye:[['','(tanlash)'],['away','Nigohni chetga olish'],['front','To\'g\'ri qarash'],['wide','Keng ochish · 2 ta yorug\'lik aksi'],['half','Kamroq kulayotgan ko\'zlar']],mouth:[['','(tanlash)'],['wave','To\'lqinsimon lab'],['down','Yumib, biroz pasaytirilgan'],['small','Kichik ochish'],['grin','Tishlar ko\'rinadigan kulgu']],mark:[['','(tanlash)'],['b2','Qizarish chiziqlari 2~3 ta'],['b4','Qizarish chiziqlari 4 ta'],['none','Belgilar yo\'q'],['sweat','Bir tomchi ter']],k:[['','(tanlash)'],['slight','Kuchsiz'],['clear','Aniq'],['intense','Kuchli']],who:[['','(tanlash)'],['moa','Moa (doimiy qiymatlar + mezon jadvali)'],['name','Faqat nomi']],frame:[['','(tanlash)'],['bust','Ko\'krak yuqorisi, oq fon'],['none','(yozilmagan)']]};
  box.innerHTML=XK.map(function(k){return '<label>'+XN[k]+' <select name="'+k+'">'+SEL[k].map(function(o){return '<option value="'+o[0]+'">'+o[1]+'</option>';}).join('')+'</select></label>';}).join('');
  var job=S.querySelector('[name=job]');var hitS=false,hitY=false;
  function get(){var o={};XK.forEach(function(k){o[k]=S.querySelector('[name='+k+']').value;});return o;}
  function upd(e){if(e)touched=true;var o=get(),r=exprPrompt(o);var add=job.value==='edit'?'\nInpaint ONLY the brows, eyes, mouth and cheeks; keep the hair, headband, ribbon, clothes and framing unchanged.':job.value==='sheet'?'\nMatch the intensity and framing of the other portraits in the expression sheet.':'';S.querySelector('.g1 pre').textContent=r.text+add;
    var need={key:o.who==='moa'&&o.frame==='bust',edit:o.who==='moa'&&!!o.emo,sheet:o.who==='moa'&&!!o.k&&o.frame==='bust'}[job.value];
    if(touched&&o.emo==='serious'&&o.brow==='low'&&o.eye==='front'&&o.mouth==='down')hitS=true;
    if(touched&&o.emo==='shy'&&o.brow==='worried'&&o.eye==='away'&&o.mark==='b2'&&o.mouth==='wave')hitY=true;
    board(S.querySelector('.board'),[['Tekshiruv ro\'yxati',r.score+' / 8',r.score===8],['So\'rov vaziyatiga moslash',need?'To\'g\'ri':'Yetarli emas',need],['Ziddiyat ogohlantirishi',r.warn.length+' ta',r.warn.length===0],['Jiddiylik · uyalish',(hitS?'Jiddiylik ✓ ':'Jiddiylik · ')+(hitY?'Uyalish ✓':'Uyalish'),hitS&&hitY]]);
    var s=sv(S,'.g2',360,300,'Jumlaga muvofiq chizilgan namuna');face(s,180,130,74,exprFace(o),{mark:o.who==='moa'?'moa':''});
    var M=[r.score===8&&r.warn.length===0,hitS,hitY];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','Doktor','So\'rov vaziyati: '+job.options[job.selectedIndex].text+'. '+(need?'Kerakli qismlar mavjud.':'Bu vaziyat uchun zarur qism tushib qolgan (shaxs · doimiy qiymatlar va kompozitsiyadan boshlang).')],['moa','e10','Moa','Tekshiruv ro\'yxati '+r.score+' / 8'+(r.miss.length?', Yetishmayotgan: '+r.miss.join(', '):'!')],['fruitfly','e09','Meva pashshasi',r.warn.length?r.warn[0]:'Ziddiyat yo\'q. Qismlar bir-biriga mos keladi.']]);}
  wire(S,upd);var cp=S.querySelector('.copy');if(cp)cp.addEventListener('click',function(){var t=S.querySelector('.g1 pre').textContent;if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){cp.textContent='Nusxalandi';},function(){cp.textContent='O\'zingiz tanlab nusxalang';});});upd();}
/* 진단 데스크 */
var DESK_CA=['Faqat his nomi (qismlarsiz)','Ko\'zlar ham kulib turadi','Qoshlar orasidagi ajin','Kuch juda kuchli','Qizarish belgisi yo\'q','Nigoh · ter yo\'q','Doimiy qiymat o\'zgardi','Qisqa ter tomchisi'];
var DESK_SYM=['Quvonch, qayg\'u, hayrat va g\'azab — to\'rt kartaning hammasi bir-biriga o\'xshash yumshoq tabassum','Ishonch so\'ralgan edi, lekin ko\'zlari ham keng kulgan beg\'ubor yuz','Jiddiy tinglayotgan yuz savol bergan odamga g\'azablangandek ko\'rinadi','Mehrli kuzatish sahnasi, lekin og\'zini keng ochib hu-hu yig\'laydi','Maqtov eshitgan uyalgan yuz, lekin boshqa narsa o\'ylayotgandek ko\'rinadi','Chalkashtirayotgan doktor to\'g\'ri qarab, xotirjam kulib turibdi','Uch kartadan birida lenta teskari tomonda, bittasida bosh bandi yo\'q','Issiqdan charchagan yuz, lekin nimadandir hayratlanib, asabiylashgandek ko\'rinadi'];
function desk(){var S=document.getElementById('desk');if(!S)return;var CA=DESK_CA,SYM=DESK_SYM;
  var cur=0,streak=0,seen={},wrong=0,right=0,touched=false;var r=rng(Date.now()%9999+1);
  function next(){cur=Math.floor(r()*8);S.querySelector('.sym').textContent='Alomat: '+SYM[cur];var o=S.querySelector('.deskopts');o.innerHTML='';
    var opts=[cur];while(opts.length<4){var k=Math.floor(r()*8);if(opts.indexOf(k)<0)opts.push(k);}opts.sort(function(){return r()-.5;});
    opts.forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=CA[k];b.addEventListener('click',function(){touched=true;if(k===cur){streak++;right++;seen[cur]=1;b.classList.add('ok');setTimeout(next,500);}else{streak=0;wrong++;b.classList.add('no');}upd();});o.appendChild(b);});}
  function upd(){var n=Object.keys(seen).length;board(S.querySelector('.board'),[['Ketma-ket to\'g\'ri javoblar',streak,streak>=3],['Topilgan turlar',n+' / 8',n===8],['To\'g\'ri topildi',right,right>0],['Xato',wrong,wrong===0]]);
    var M=[streak>=3,n===8,right>=5&&wrong===0];if(touched)missions(S.querySelector('.missions'),M,true);
    var s=sv(S,'.g2',360,200,'Topilgan xato turi');CA.forEach(function(t,i){el('rect',{x:16+(i%4)*86,y:20+Math.floor(i/4)*90,width:78,height:70,rx:8,fill:seen[i]?'#e8f6ec':'#f2f4f7',stroke:seen[i]?C.green:'#d5dbe2'},s);ktxt(s,55+(i%4)*86,60+Math.floor(i/4)*90,'f'+(i+1)+(seen[i]?' ✓':''),{size:14,anchor:'middle',fill:C.ink});});
    var s1=sv(S,'.g1',430,240,'Alomat yuzi');var FK=['neutral','joy','anger','sad','shy','trust','neutral','hot'];face(s1,215,110,72,ext(NAMED[FK[cur]][1],cur===4?{lines:0,blush:0}:cur===7?{sweat:1,sweatLen:0,open:1.2,steam:0}:{}),{mark:cur===5?'doctor':'moa',body:false});
    say(S.querySelector('.talk'),[['doctor','e10','Doktor','Tartib: his → qismlar → kuch → belgilar → doimiy qiymatlar.'],['sia','e10','Sia','Ketma-ket '+streak+' ta, to\'g\'ri topilgan turlar '+n+' / 8 ta.'],['x2','e09','Baholovchilar X2',wrong?'Xatolarni 8-bo\'limdagi muvaffaqiyatsiz kartalarda qayta ko\'ring.':'Hali xato yo\'q!']]);}
  next();upd();}
/* 빈 표정 시트 (practice/sheet.html) */
var SHEET_TXT={neutral:['Tekis','Oddiy, to\'g\'ri qarash','Yumish','Yo\'q'],trust:['Biroz dumaloq','Pastki qovoqni biroz ko\'tarish','Lab burchagi biroz','Yo\'q'],joy:['Biroz ko\'tarish','Kulib turgan ko\'z','Ochish va lab burchagini ko\'tarish','Och qizarish'],shy:['八 shakl','Nigohni chetga olish','To\'lqin','2 ta chiziq'],surprise:['Balandroq ko\'tarish','Keng ochish','Dumaloq ochish','Yo\'q'],dokit:['Ko\'tarish','Keng, 2 ta yorug\'lik aksi','Kichik ochish · lab burchagini ko\'tarish','4 ta chiziq · ter'],
  serious:['Ichkariga tushirish, peshona bo\'sh','To\'g\'ri qarash','Yumib, biroz pasaytirilgan','Yo\'q'],anger:['Ichkariga tushirish + peshona ajinlari','Qarab turish','tishlarni ko\'rsatish','Yo\'q'],sad:['八 shakl','Yarmi, pastga','Lab burchagini tushirish','(ko\'z yoshi)'],longing:['八 shakl','Nam ko\'z','Deyarli yumuq','2 ta chiziq'],panic:['Keng ko\'tarish','Kichik qora qorachiq','Ochish, to\'lqin','Ter 2'],sleepy:['Tushish','Yuqori qovoqni tushirish','Yarmi ochiq','Yo\'q']};
function tpl(){var T=document.getElementById('tpl');if(!T)return;var sheet=T.querySelector('.tsheet');var mode='blank';
  function render(){sheet.innerHTML='';SHEET12.forEach(function(k,i){var d=document.createElement('div');d.className='tcut';
      var svg=el('svg',{viewBox:'0 0 240 200',role:'img','aria-label':'Ifoda '+(i+1)+' Rasm o\'rni'});el('rect',{x:0,y:0,width:240,height:200,fill:'#fff'},svg);
      if(mode==='sample')face(svg,120,95,52,NAMED[k][1],{mark:'moa',body:false});else{el('rect',{x:1,y:1,width:238,height:198,fill:'#fff',stroke:'#3a3f47','stroke-width':2},svg);el('ellipse',{cx:120,cy:100,rx:52,ry:62,fill:'none',stroke:'#d5dbe2','stroke-dasharray':'5 5','stroke-width':1.5},svg);ln(svg,68,104,172,104,{stroke:'#e3e8ee',w:1});ln(svg,120,38,120,162,{stroke:'#e3e8ee',w:1});ktxt(svg,8,18,'NO. '+(i+1),{size:12,fill:'#9aa5b1'});}
      d.appendChild(svg);var labs=['Ifoda','Qosh','Ko\'z','Og\'iz','Belgilar'];var vals=mode==='sample'?[NAMED[k][0]].concat(SHEET_TXT[k]):['','','','',''];
      d.insertAdjacentHTML('beforeend',labs.map(function(l,j){return '<div class="trow'+(j?' small':'')+'"><b>'+l+'</b><span>'+vals[j]+'</span></div>';}).join(''));sheet.appendChild(d);});}
  T.querySelectorAll('[data-mode]').forEach(function(b){b.addEventListener('click',function(){mode=b.dataset.mode;T.querySelectorAll('[data-mode]').forEach(function(x){x.classList.toggle('on',x===b);});
    var f=T.querySelector('.thead');f.querySelectorAll('[data-sample]').forEach(function(x){x.textContent=mode==='sample'?x.dataset.sample:'';});render();});});
  var pr=T.querySelector('[data-print]');if(pr)pr.addEventListener('click',function(){window.print();});render();}
/* 프롬프트 복사 버튼 */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.promptbox .copy');if(!b||b.closest('#workshop'))return;var pre=b.parentNode.querySelector('pre');if(!pre)return;var t=pre.textContent;
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){b.textContent='Nusxalandi';},function(){b.textContent='O\'zingiz tanlab nusxalang';});else b.textContent='O\'zingiz tanlab nusxalang';});
/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);var LG=(document.documentElement.lang||'ko').slice(0,2);function tx(o){o=o||{};return o[LG]||o.en||o.ko||'';}
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='Tushunchani toping (masalan: qoshlar, qizarish, aralashtirish)';inp.setAttribute('aria-label','Bilim indeksi bo\'yicha qidirish');
  var TY={Concept:'Tushuncha',Method:'Usul',Analogy:'Metafora',Application:'Foydalanish',OpenQuestion:'Ochiq savol'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+tx(n.label)+' '+tx(n.definition)).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?tx(m.label):'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+tx(n.label)+'</b><span class="muted">'+(tx(n.label)===n.label.en?'':n.label.en)+'</span><div>'+tx(n.definition)+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">Qo\'shni: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">Tushuntirishni ko\'rish →</a></div>';}).join('');}
  inp.addEventListener('input',render);render();var ex=document.getElementById('export-mount');if(!ex)return;
  ex.innerHTML='<div class="exp-btns"><button class="btn" data-x="json">kg.json</button><button class="btn" data-x="ld">JSON-LD</button><button class="btn" data-x="ttl">Turtle (Protégé)</button><button class="btn" data-x="csv">CSV (Neo4j·Gephi)</button><button class="btn" data-x="bib">BibTeX</button><button class="btn" data-x="ris">RIS</button></div>';
  function dl(name,text,type){var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);}
  var base=K.page;var refs=JSON.parse((document.getElementById('refs-csl')||{textContent:'[]'}).textContent);
  ex.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var x=b.getAttribute('data-x');
    if(x==='json')dl(base+'.kg.json',JSON.stringify(K,null,2),'application/json');
    if(x==='ld')dl(base+'.jsonld',document.getElementById('kg-ld').textContent,'application/ld+json');
    if(x==='ttl'){var t='@prefix lab: <urn:lab:> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n';K.nodes.forEach(function(n){t+='<urn:'+n.id+'> a lab:'+n.type+' ;\n  skos:prefLabel "'+n.label.ko+'"@ko , "'+n.label.en+'"@en ;\n  rdfs:comment "'+n.definition.ko.replace(/"/g,'\\"')+'"@ko .\n\n';});K.edges.forEach(function(e){t+='<urn:'+e.s+'> lab:'+e.p+' <urn:'+e.o+'> .\n';});dl(base+'.ttl',t,'text/turtle');}
    if(x==='csv'){var c='id,type,label_ko,label_en,anchor\n'+K.nodes.map(function(n){return [n.id,n.type,n.label.ko,n.label.en,n.page+n.anchor].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"';}).join(',');}).join('\n');c+='\n\nsource,relation,target\n'+K.edges.map(function(e){return [e.s,e.p,e.o].join(',');}).join('\n');dl(base+'.csv',c,'text/csv');}
    if(x==='bib')dl(base+'.bib',refs.map(function(r){return '@misc{'+r.id+',\n  title = {'+r.title+'},\n  author = {'+r.author+'},\n  note = {'+(r.note||'')+'},\n  year = {'+r.year+'}\n}';}).join('\n\n'));
    if(x==='ris')dl(base+'.ris',refs.map(function(r){return 'TY  - GEN\nTI  - '+r.title+'\nAU  - '+r.author+'\nPY  - '+r.year+'\nN1  - '+(r.note||'')+'\nER  - ';}).join('\n'));});});}

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='Tajribani yuklab bo\'lmadi.';if(window.console)console.warn(k,e);}}});
  document.querySelectorAll('.quiz').forEach(quiz);kg();practice();
  var pr=document.getElementById('prog');if(pr)window.addEventListener('scroll',function(){var d=document.documentElement;pr.style.width=(100*d.scrollTop/Math.max(1,d.scrollHeight-d.clientHeight))+'%';},{passive:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();

/* ---------- 외국어판: 그림 안 글자가 상자·옆 글자·그림 밖으로 넘치면 글자 크기만 줄인다 ---------- */
(function(){
  var T=0;
  function bb(e){try{return e.getBBox();}catch(x){return null;}}
  function shrink(t,k){var b=+t.dataset.fs0||parseFloat(getComputedStyle(t).fontSize)||12;t.dataset.fs0=b;var c=parseFloat(t.style.fontSize)||b;t.style.fontSize=Math.max(b*0.55,c*k).toFixed(2)+'px';}
  function one(svg){
    var vb=svg.viewBox&&svg.viewBox.baseVal;if(!vb||!vb.width||!svg.getClientRects().length)return;
    var ts=[].slice.call(svg.querySelectorAll('text')).filter(function(t){return !t.closest('[transform],defs')&&t.textContent.trim().length>1;});if(!ts.length)return;
    var rs=[].slice.call(svg.querySelectorAll('rect')).filter(function(r){return !r.closest('[transform],defs');}).map(bb).filter(function(r){return r&&r.width>24&&r.height>12&&r.height<90&&r.width<vb.width*0.8;});
    ts.forEach(function(t){t.style.fontSize='';
      var b=bb(t);if(!b||!b.width)return;
      var L=vb.x+2,R=vb.x+vb.width-2,an=getComputedStyle(t).textAnchor,x=an==='middle'?b.x+b.width/2:an==='end'?b.x+b.width:b.x;
      var room=an==='middle'?2*Math.min(x-L,R-x):an==='end'?x-L:R-x;if(room>20&&b.width>room)shrink(t,room/b.width);
      b=bb(t);var cy=b.y+b.height/2;
      rs.forEach(function(r){if(cy<r.y||cy>r.y+r.height||x<r.x-1||x>r.x+r.width+1)return;if(an!=='middle'&&b.width>r.width*2.2)return;
        var w=an==='middle'?2*Math.min(x-r.x,r.x+r.width-x)-4:an==='end'?x-r.x-3:r.x+r.width-x-3;
        if(w>r.width*0.5&&b.width>w){shrink(t,w/b.width);b=bb(t);}});
    });
    for(var n=0;n<3;n++){var B=ts.map(bb),hit=false;
      for(var i=0;i<ts.length;i++)for(var j=i+1;j<ts.length;j++){var p=B[i],q=B[j];if(!p||!q)continue;
        var oy=Math.min(p.y+p.height,q.y+q.height)-Math.max(p.y,q.y),ox=Math.min(p.x+p.width,q.x+q.width)-Math.max(p.x,q.x);
        if(oy>Math.min(p.height,q.height)*0.5&&ox>-4&&ox<Math.min(p.width,q.width)*0.9){var k=Math.max(0.7,1-(ox+6)/(p.width+q.width));shrink(ts[i],k);shrink(ts[j],k);B[i]=bb(ts[i]);B[j]=bb(ts[j]);hit=true;}}
      if(!hit)break;}
  }
  function run(){T=0;document.querySelectorAll('svg[viewBox]').forEach(function(s){if(s.querySelector('text'))one(s);});}
  function ask(){if(!T)T=requestAnimationFrame(run);}
  ['input','change','click'].forEach(function(e){document.addEventListener(e,ask);});
  window.addEventListener('load',function(){ask();setTimeout(ask,400);});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(ask);
  if('IntersectionObserver' in window)document.addEventListener('DOMContentLoaded',function(){var o=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting;}))ask();});document.querySelectorAll('.panel,.scene').forEach(function(p){o.observe(p);});});
})();
