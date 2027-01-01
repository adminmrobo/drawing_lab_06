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
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'Рисунок эксперимента: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','Рисунок эксперимента: '+noteOf(h));h.appendChild(c);return c;}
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
 neutral:['Беспристрастное',{}],
 joy:['Радость',{bIn:0.2,bOut:0.1,open:0.75,low:0.7,mC:0.9,mO:0.35,blush:0.15}],
 anger:['Гнев',{bIn:-0.9,bOut:0.45,bGap:0.9,open:1.05,low:0.2,mC:-0.5,mO:0.25,teeth:1,pupil:0.7}],
 sad:['Грусть',{bIn:0.85,bOut:-0.5,open:0.7,mC:-0.75,mO:0.05,gy:0.5}],
 surprise:['Удивление',{bIn:0.9,bOut:0.85,open:1.3,pupil:0.72,mO:0.7,mW:0.7}],
 fear:['Страх',{bIn:0.9,bOut:0.15,bGap:0.5,open:1.3,pupil:0.6,mO:0.45,mC:-0.4,mW:1.15,wave:0.3,sweat:1}],
 disgust:['Отвращение',{bIn:-0.5,bOut:-0.2,bGap:0.6,open:0.6,low:0.6,mC:-0.6,mAsym:0.5,noseWr:0.6}]};
var EMOK=['joy','anger','sad','surprise','fear','disgust'];
var MIXK=['bIn','bOut','bGap','open','low','pupil','mC','mO','mW','wave','teeth','mAsym','blush','sweat','noseWr','gy'];
function mixFace(a,b,w){var A=FP(EMO6[a][1]),B=FP(EMO6[b][1]),p=FP();MIXK.forEach(function(k){p[k]=w*A[k]+(1-w)*B[k];});p.teeth=p.teeth>0.5?1:0;p.sweat=Math.round(p.sweat);return p;}
var NAMED={
 neutral:['Беспристрастное',{}],joy:EMO6.joy,anger:EMO6.anger,sad:EMO6.sad,surprise:EMO6.surprise,fear:EMO6.fear,disgust:EMO6.disgust,
 trust:['Доверие·принятие',{bIn:0.15,bOut:0.05,open:0.85,low:0.4,mC:0.45}],
 doki:['Трепет',{bIn:0.35,bOut:0,open:0.9,low:0.3,mC:0.3,blush:0.6,lines:3,gx:0.5}],
 dokit:['Внезапная тревога',{bIn:0.8,bOut:0.6,open:1.2,pupil:0.85,hl:2,mO:0.35,mW:0.7,blush:0.6,lines:4,sweat:1}],
 longing:['Трогательность',{bIn:0.75,bOut:-0.35,open:0.8,mC:-0.15,mO:0.12,blush:0.5,lines:2,hl:2}],
 happytear:['Плач от радости',{bIn:0.4,bOut:0.1,open:0.45,low:0.8,mC:0.8,mO:0.4,blush:0.5,lines:2,tear:1}],
 shy:['Смущение',{bIn:0.45,bOut:-0.1,open:0.75,mC:0.15,blush:0.5,lines:2,gx:-0.7,wave:0.3,mW:0.7}],
 shame:['Смущение',{bIn:0.7,bOut:-0.2,open:0.8,low:0.3,mC:0.2,mO:0.15,blush:0.95,lines:6,gx:-0.6,wave:0.7,sweat:1}],
 pout:['Обиженность',{bIn:-0.5,bOut:0.3,open:0.8,mC:-0.2,pout:1,puff:1,blush:0.4,lines:2,gx:-0.8}],
 eager:['Трепет',{bIn:0.6,bOut:0.5,open:1.2,low:0.2,pupil:1.05,hl:3,mC:0.7,mO:0.5,blush:0.4,lines:2}],
 serious:['Серьёзность',{bIn:-0.45,bOut:0.2,open:0.95,mC:-0.2}],
 confident:['Уверенность',{bIn:-0.35,bOut:0.3,open:0.95,low:0.15,mC:0.8,mO:0.35,teeth:1}],
 bluff:['Позёрство',{bIn:-0.2,bOut:0.4,bGap:0.55,open:0.95,mC:0.6,mO:0.4,teeth:1,sweat:1,wave:0.25}],
 think:['Беспокойство',{bIn:0.4,bOut:-0.2,bGap:0.45,open:0.85,gy:-0.8,gx:0.5,mC:-0.15,hand:'chin'}],
 panic:['Растерянность',{bIn:0.85,bOut:0.3,open:1.25,pupil:0.65,mO:0.5,mC:-0.3,wave:0.4,sweat:2}],
 dodge:['Уклончивость',{bIn:0.5,bOut:0.4,open:0.9,gy:-0.8,gx:0.8,mC:0.45,mO:0.3,wave:0.4,sweat:2}],
 doubt:['Подозрение',{bIn:-0.4,bOut:0.15,bGap:0.5,open:0.55,eyeAsym:0.5,mC:-0.35}],
 scheme:['Задние мысли',{bIn:-0.25,bOut:0.35,bAsym:0.5,open:0.7,low:0.5,mC:0.4,mAsym:0.6,pitch:-0.3}],
 scorn:['Презрение',{bIn:0.2,bOut:-0.1,bAsym:-0.4,open:0.65,low:0.4,gy:0.6,mC:0.6,mO:0.25,mAsym:0.4,teeth:1,pitch:0.7}],
 sleepy:['Сонливость',{bIn:0.1,bOut:-0.25,open:0.25,mO:0.12,tilt:8}],
 hot:['Жара',{bIn:0.5,bOut:-0.3,open:0.6,mC:-0.3,mO:0.3,mW:1.1,sweat:3,sweatLen:1,blush:0.5,steam:1}],
 cold:['Холод',{bIn:0.3,bGap:0.7,open:0.55,mO:0.2,mW:0.6,teeth:1,wave:0.6,blush:0.4,shake:1}],
 sick:['Плохое самочувствие',{bIn:0.65,bOut:-0.35,bGap:0.4,open:0.55,mO:0.15,mC:-0.2,dark:0.8,sweat:1,blush:0.45,lines:3}],
 endure:['Сдерживание',{bIn:-0.4,bGap:0.85,open:0.15,cc:0,mC:-0.3,mO:0.2,teeth:1,noseWr:0.8,sweat:1}],
 yummy:['Вкусно',{bIn:0.45,bOut:0,open:0.05,cc:1,mC:0.6,puff:1,blush:0.5,lines:2}],
 yuck:['Невкусно',{bIn:0.3,bOut:-0.3,bGap:0.6,open:0.35,low:0.5,mC:-0.6,mO:0.3,tongue:1,wave:0.4,sweat:1}],
 shout:['Выкрикивание',{bIn:-0.7,bOut:0.45,bGap:0.6,open:1.1,pupil:0.6,mO:1,mW:1.05,teeth:1,tongue:1}],
 faint:['Обморок',{bIn:0.6,bOut:-0.2,open:0.05,cc:0,mO:0.15,tilt:22,sweat:1}],
 asleep:['сон',{bIn:0,bOut:-0.1,open:0.05,cc:-1,mO:0.08,tilt:10}]};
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
function guess(p,keys){var c=classify(p,keys);return '<b>Выражение, как его прочитала комиссия</b>: '+c[1];}
/* ===================== 실험 패널 (1~8부, 목차) ===================== */
function lerpFace(a,b,t){var A=FP(NAMED[a][1]),B=FP(NAMED[b][1]),p=FP();for(var k in NEUTRAL){if(typeof NEUTRAL[k]==='number')p[k]=lerp(A[k],B[k],t);}p.hand=t<0.5?A.hand:B.hand;p.cc=t<0.5?A.cc:B.cc;return p;}
function ext(p,o){var q=FP(p);for(var k in o)q[k]=o[k];return q;}
function tag(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+txt+'</span>';}
function lab(s,x,y,t,o){o=o||{};ktxt(s,x,y,t,{size:o.size||13,anchor:o.anchor||'middle',fill:o.fill||C.ink,weight:o.weight||'bold'});}
/* ---------- 목차: 표정 지도 ---------- */
var WH6=['joy','surprise','fear','sad','disgust','anger'];
var WHC=[['dokit','Удивление+радость'],['panic','Удивление+страх'],['think','Ближе к страху + грусти'],['yuck','Грусть+отвращение'],['scorn','Отвращение+гнев'],['pout','Гнев+радость·доверие']];
P.p0_wheel=function(h){var nar=(h.clientWidth||800)<600,W=nar?440:760,H=nar?760:430,cur='dokit';var c=ctl(h);var keys=Object.keys(NAMED);c.innerHTML=keys.map(function(k){return '<button type="button" data-k="'+k+'">'+NAMED[k][0]+'</button>';}).join('');
  c.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){cur=b.dataset.k;draw();});});
  function draw(){var s=svgOf(h,W,H,'Карта выражений — шесть базовых эмоций и смешанные выражения');el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);var cx=nar?220:215,cy=215,r=175;
    el('circle',{cx:cx,cy:cy,r:r,fill:'#fff',stroke:'#d5dbe2'},s);el('circle',{cx:cx,cy:cy,r:r*0.55,fill:'none',stroke:'#e3e8ee','stroke-dasharray':'4 4'},s);
    var COLS=['#e8a317','#2fa4a0','#2458d6','#6b4fb0','#6a8f2b','#c9302c'];
    function hit(t,x,y,k,col,big){var g=el('g',{style:'cursor:pointer'},s);var w=big?84:96;el('rect',{x:x-w/2,y:y-15,width:w,height:24,rx:12,fill:k===cur?col:'#fff',stroke:col,'stroke-width':1.6},g);ktxt(g,x,y+2,t,{size:big?13:12,anchor:'middle',fill:k===cur?'#fff':col,weight:'bold'});g.addEventListener('click',function(){cur=k;draw();});}
    WH6.forEach(function(k,i){var a=rad(-90+i*60);hit(NAMED[k][0],cx+Math.cos(a)*r*0.86,cy+Math.sin(a)*r*0.86+4,k,COLS[i],true);});
    WHC.forEach(function(w,i){var a=rad(-60+i*60);hit(NAMED[w[0]][0],cx+Math.cos(a)*r*0.5,cy+Math.sin(a)*r*0.5+4,w[0],'#5b6874',false);});
    hit('Беспристрастное',cx,cy+4,'neutral','#16212b',true);
    var fx=nar?220:575,fy=nar?520:165;face(s,fx,fy,78,NAMED[cur][1],{mark:'moa'});lab(s,fx,fy+165,NAMED[cur][0],{size:16});
    var rec=WHC.filter(function(w){return w[0]===cur;})[0];ktxt(s,fx,fy+187,rec?'Смешивание: '+rec[1]:(WH6.indexOf(cur)>=0?'Базовая эмоция':'выражение этого персонажа'),{size:12.5,anchor:'middle',fill:C.muted});
    out(h).innerHTML='<b>'+NAMED[cur][0]+'</b> — нажмите на название на карте или на кнопки ниже, чтобы поменять выражение. Чем ближе к центру, тем слабее эмоция, чем дальше наружу — тем сильнее.';}
  draw();};
/* ---------- 1부 ---------- */
var BROW={up:{bIn:0.5,bOut:0.5},flat:{},down:{bIn:-0.5,bOut:0.3}},EYE={wide:{open:1.25,pupil:0.8},normal:{},smile:{open:0.75,low:0.7}},MOUTH={smile:{mC:0.7},flat:{},frown:{mC:-0.6}};
P.p1_parts=function(h){FPANEL(h,{map:function(v){var p={};[BROW[v.brow],EYE[v.eye],MOUTH[v.mouth]].forEach(function(o){for(var k in o)p[k]=o[k];});if(v.mark){p.blush=0.5;p.lines=3;}return p;},opt:{mark:'moa'},
  extra:function(s,l,v){var x=330;[['Брови',{up:'Поднято',flat:'Обычно',down:'Опущено'}[v.brow]],['Глаза',{wide:'Широко открыты',normal:'Обычно',smile:'Улыбающиеся глаза'}[v.eye]],['Рот',{smile:'Улыбка',flat:'Закрыты',frown:'Обвисание'}[v.mouth]],['Знаки',v.mark?'Румянец':'Нет']].forEach(function(r,i){el('rect',{x:x,y:40+i*52,width:200,height:40,rx:8,fill:'#f2f6fa',stroke:'#d5dbe2'},s);ktxt(s,x+14,66+i*52,r[0],{size:13,fill:C.muted});ktxt(s,x+186,66+i*52,r[1],{size:14,anchor:'end',fill:C.navy,weight:'bold'});});},
  info:function(ps,v){var n=['up','flat','down'].indexOf(v.brow)*18+['wide','normal','smile'].indexOf(v.eye)*6+['smile','flat','frown'].indexOf(v.mouth)*2+(v.mark?2:1);
    return 'Сочетание '+n+'раз / 54 вариантов (брови 3 × глаза 3 × рот 3 × знаки 2) · '+guess(ps[0],['neutral','joy','sad','surprise','anger','trust','confident','serious','doki','shy','sleepy','longing','doubt','eager']);}});};
P.p1_mix=function(h){FPANEL(h,{faces:function(v){var m=mixFace(v.a,v.b,v.w);return [[90,120,46,EMO6[v.a][1],{mark:'moa'},'A '+EMO6[v.a][0]],[280,140,80,m,{mark:'moa'},'Смешанное лицо'],[470,120,46,EMO6[v.b][1],{mark:'moa'},'B '+EMO6[v.b][0]]];},
  info:function(ps,v){var A=FP(EMO6[v.a][1]),B=FP(EMO6[v.b][1]),m=ps[1];return 'Внутренние концы бровей = '+f2(v.w,2)+' × '+num(A.bIn)+' + '+f2(1-v.w,2)+' × '+num(B.bIn)+' = <b>'+num(m.bIn)+'</b> · уголки рта = <b>'+num(m.mC)+'</b> · '+guess(m);}});};
P.p1_brow=function(h){FPANEL(h,{map:function(v){return {bIn:v.bIn,bOut:v.bOut,bGap:v.gap?0.75:0};},opt:{mark:'moa'},
  extra:function(s,l,v){var x0=320,x1=530,y0=150,k=60;ln(s,x0,y0,x1,y0,{stroke:'#d5dbe2',w:1,dash:'4 4'});ktxt(s,x0,y0+80,'Внутренняя часть (у переносицы)',{size:12});ktxt(s,x1,y0+80,'Наружу (к ушам)',{size:12,anchor:'end'});
    var yi=y0-v.bIn*k,yo=y0-v.bOut*k;pth(s,'M'+P2(x0,yi)+' Q'+P2((x0+x1)/2,Math.min(yi,yo)-14)+' '+P2(x1,yo),{stroke:FC.hair,w:12});el('circle',{cx:x0,cy:yi,r:6,fill:C.orange},s);el('circle',{cx:x1,cy:yo,r:6,fill:C.teal},s);
    var sl=v.bIn-v.bOut;lab(s,(x0+x1)/2,40,'Наклон = '+num(v.bIn)+' − ('+num(v.bOut)+') = '+num(sl),{size:14});},
  info:function(ps,v){var sl=v.bIn-v.bOut,t;if(v.bIn>0.5&&v.bOut>0.5&&Math.abs(sl)<0.4)t='Оба конца подняты вместе — ближе к удивлению';else if(sl>=0.6)t='Брови в форме八 — тревога, грусть, мольба';else if(sl<=-0.6)t=v.gap?'Приподнятые брови + морщина между бровями — гнев':'Приподнятые брови — серьёзность · решимость';else t='Почти горизонтально — спокойствие';return 'Наклон бровей <b>'+num(sl)+'</b> → '+t;}});};
P.p1_marks=function(h){FPANEL(h,{map:function(v){return ext(NAMED[v.base][1],{lines:v.lines,sweat:v.sweat,sweatLen:v.slen,tear:v.tear,steam:v.steam?1:0,blush:v.lines?Math.min(1,0.2+v.lines*0.1):(v.base==='shy'?0.3:0)});},opt:{mark:'moa'},
  extra:function(s,l,v){gauge(s,330,60,200,'Штриховка румянца',v.lines,0,8,'#d9536a',v.lines+'линия');gauge(s,330,110,200,'Капли пота',v.sweat,0,3,FC.sweat,v.sweat+'шт.');gauge(s,330,160,200,'Длина пота',v.slen,0,1,FC.sweat);gauge(s,330,210,200,'Слёзы',v.tear,0,2,FC.tear,['Нет','Одна капля','Стебель'][v.tear]);},
  info:function(ps,v){var t;if(v.slen>=0.7&&v.sweat>=2)t='Длинная струйка пота — легко принять за жару';else if(v.lines>=4)t='Много штрихов — смущение';else if(v.lines>=1)t='Немного штрихов — смущение';else if(v.sweat>=1)t='Короткий пот — напряжение · затруднение';else t='Без знаков — базовое лицо без изменений';if(v.lines>=7&&v.sweat>=2)t+=' (много знаков, шумно)';return t+' · '+guess(ps[0],['shy','shame','neutral','panic','hot','longing','sad','doki','fear']);}});};
/* ---------- 2부 ---------- */
P.p2_doki=function(h){FPANEL(h,{map:function(v){var p=lerpFace('doki','dokit',v.s);p.lines=v.lines;p.blush=v.lines?0.5:0;p.gx=v.gaze==='away'?-0.7:0;return p;},opt:{mark:'haru'},
  extra:function(s,l,v){gauge(s,330,70,200,'Радость·доверие',1-v.s,0,1,C.orange);gauge(s,330,120,200,'Доля удивления',v.s,0,1,C.teal);gauge(s,330,170,200,'Штриховка румянца',v.lines,0,6,'#d9536a',v.lines+'линия');},
  info:function(ps,v){var t=v.s>=0.6?'Внезапная тревога':v.s<=0.35?'Трепет':'Между трепетом и замиранием сердца';if(!v.lines)t+=' — но румянца нет '+(v.s>=0.6?'Просто удивление':'Просто улыбка')+'Ближе к';return 'Доля удивления '+f2(v.s,2)+' → <b>'+t+'</b>'+(v.gaze==='away'?' · Отведённый взгляд добавляет застенчивости':'');}});};
P.p2_tears=function(h){FPANEL(h,{map:function(v){return {bIn:v.brow*0.85,bOut:-v.brow*0.45,low:v.eye,open:1-0.5*v.eye,mC:v.mc,mO:v.mc<-0.5?0.15:(v.mc>0.5?0.3:0.06),tear:v.tear?1:0,hl:2,blush:0.35,lines:1};},opt:{mark:'haru'},
  extra:function(s,l,v){gauge(s,330,80,200,'Брови八',v.brow,0,1,C.purple);gauge(s,330,130,200,'Уголки рта',v.mc,-1,1,C.orange,num(v.mc));gauge(s,330,180,200,'Улыбающиеся глаза',v.eye,0,1,C.teal);},
  info:function(ps,v){var t;if(v.mc<=-0.5)t='Грусть (плач)';else if(v.mc>=0.4&&v.eye>=0.4)t='Плач от радости';else if(v.brow>=0.4&&v.mc>-0.5)t='Трогательность';else t=v.mc>0.3?'Улыбка':'Почти беспристрастное';return (v.tear?'Со слезами · ':'Без слёз · ')+'Уголки рта '+num(v.mc)+' → <b>'+t+'</b>';}});};
P.p2_shy=function(h){FPANEL(h,{map:function(v){var k=v.k;return {bIn:0.07*k,bOut:-0.02*k,open:0.95-0.02*k,lines:Math.round(0.6*k),blush:k?0.2+0.05*k:0,gx:-0.08*k,wave:0.08*k,mC:0.15,mO:k>=7?0.12:0,sweat:k>=8?1:0};},opt:{mark:'haru'},
  extra:function(s,l,v){var k=v.k;gauge(s,330,50,200,'Штрихи = сила × 0.6',Math.round(0.6*k),0,6,'#d9536a',f2(0.6*k,1)+' → '+Math.round(0.6*k)+'линия');gauge(s,330,100,200,'Площадь румянца = 0.2 + 0.05 × интенсивность',k?0.2+0.05*k:0,0,0.7,FC.blush,f2(k?0.2+0.05*k:0,2));gauge(s,330,150,200,'Избегание взгляда = 0.08 × интенсивность',0.08*k,0,0.8,C.teal,f2(0.08*k,2));gauge(s,330,200,200,'Волнистый рот',0.08*k,0,0.8,C.orange,f2(0.08*k,2));},
  info:function(ps,v){var t=v.k===0?'Беспристрастное':v.k<=3?'Смущение (слабое)':v.k<=6?'Между смущением и стыдом':'Смущение (сильное)';return 'Сила '+v.k+' → <b>'+t+'</b> · пять деталей меняются вместе';}});};
P.p2_pout=function(h){FPANEL(h,{map:function(v){return {bIn:-0.5,bOut:0.3,bGap:v.gap?0.9:0,open:0.85,gx:v.gaze==='away'?-0.8:0,puff:v.puff?1:0,pout:v.puff?1:0,teeth:v.teeth?1:0,mO:v.teeth?0.25:0,mC:v.teeth?-0.5:-0.2,lines:v.lines,blush:v.lines?0.4:0};},opt:{mark:'haru'},
  info:function(ps,v){var soft=(v.gaze==='away'?1:0)+(v.puff?1:0)+(v.lines?1:0),hard=(v.gaze==='front'?1:0)+(v.teeth?1:0)+(v.gap?1:0);var t=soft>=2&&hard<=1?'Обиженность':hard>=2?'Гнев':'Между обидой и гневом';return 'Смягчено '+soft+' · увеличить '+hard+' → <b>'+t+'</b>'+(t==='Обиженность'&&!v.lines?' (добавьте румянец — останется ощущение симпатии)':'');}});};
/* ---------- 3부 ---------- */
P.p3_smile=function(h){FPANEL(h,{map:function(v){return {mC:v.mc,low:v.low,open:1-0.3*v.low,bIn:v.bin,bOut:v.bin*0.3,mO:v.mc>=0.8?0.3:0};},opt:{},
  info:function(ps,v){var t;if(v.mc>=0.8)t='Радость';else if(v.low>=0.25&&v.mc>=0.2)t=v.bin>0.35?'Улыбка доверия — брови сильно подняты, примешивается тревога':'Улыбка доверия';else if(v.mc>=0.15)t='Улыбка только ртом — ближе к безразличию или натянутой улыбке';else t='Беспристрастное';return 'Уголки рта '+f2(v.mc,2)+' · нижнее веко '+f2(v.low,2)+' → <b>'+t+'</b>';}});};
P.p3_sparkle=function(h){FPANEL(h,{map:function(v){return {open:v.open,pupil:v.pupil,hl:v.hl,mC:v.mc,mO:v.mc>0.5?0.25:0.1,bIn:0.5,bOut:0.4,blush:0.2};},opt:{},
  extra:function(s,l,v){var eh=10*v.open,ir=7*v.pupil,ex=415,ey=140,sc=9;el('ellipse',{cx:ex,cy:ey,rx:85,ry:eh*sc/2,fill:'#fff',stroke:FC.ink,'stroke-width':4},s);var cp=el('clipPath',{id:'sp'+(++FID)},el('defs',{},s));el('ellipse',{cx:ex,cy:ey,rx:85,ry:eh*sc/2},cp);var g=el('g',{'clip-path':'url(#'+cp.id+')'},s);el('circle',{cx:ex,cy:ey,r:ir*sc/2,fill:FC.iris},g);el('circle',{cx:ex,cy:ey,r:ir*sc/4.5,fill:'#111522'},g);for(var i=0;i<v.hl;i++)el('circle',{cx:ex-ir*sc*0.18+i*ir*sc*0.2,cy:ey-ir*sc*0.18+i*ir*sc*0.12,r:ir*sc*(0.12-i*0.03),fill:'#fff'},g);
    ln(s,ex+95,ey-eh*sc/2,ex+95,ey+eh*sc/2,{stroke:C.orange,w:2});ktxt(s,ex+100,ey+4,'Глаза '+f2(eh,1),{size:12,fill:C.orange});ln(s,ex-ir*sc/2,ey+eh*sc/2+16,ex+ir*sc/2,ey+eh*sc/2+16,{stroke:C.teal,w:2});ktxt(s,ex,ey+eh*sc/2+32,'Зрачки '+f2(ir,1),{size:12,anchor:'middle',fill:C.teal});},
  info:function(ps,v){var eh=10*v.open,ir=7*v.pupil,r=clamp((eh-ir)/eh,0,1);var t;if(v.hl===0)t='Без бликов выглядит пустым или холодным';else if(r<=0.36&&v.mc>0.3)t='Сияющие глаза — трепет·восхищение';else if(r>=0.45)t='Много белка — ближе к замешательству или страху';else t='Обычно широко открытые глаза';return 'Доля белка глаза = ('+f2(eh,1)+' − '+f2(ir,1)+') ÷ '+f2(eh,1)+' = <b>'+f2(r,2)+'</b> → '+t;}});};
P.p3_serious=function(h){FPANEL(h,{map:function(v){return {bIn:v.bin,bOut:0.2,bGap:v.gap,mC:v.mc,teeth:v.teeth?1:0,mO:v.teeth?0.2:0,open:0.95};},opt:{},
  extra:function(s,l,v){gauge(s,330,90,200,'Сведение бровей (морщины от 0.45)',v.gap,0,1,v.gap>0.45?C.red:C.teal);gauge(s,330,150,200,'Высота внутренних концов бровей',v.bin,-1,0.2,C.navy,num(v.bin));},
  info:function(ps,v){var t;if(v.gap>0.45||v.teeth)t='Гнев — '+(v.gap>0.45?'Появилась морщина на переносице':'Обнажил зубы');else if(v.bin<=-0.2)t='Серьёзность';else t='Беспристрастное';return '<b>'+t+'</b>';}});};
P.p3_confident=function(h){FPANEL(h,{map:function(v){return {mC:0.8,mO:0.35,teeth:1,low:v.low,open:1-0.3*v.low,bIn:v.bin,bOut:0.3,bGap:v.gap?0.6:0,sweat:v.sweat,wave:v.gap?0.2:0};},opt:{},
  info:function(ps,v){var t;if(v.low>=0.5)t='Радость — улыбка даже в глазах';else if((v.gap||v.sweat>0)&&v.bin<0.1)t='Позёрство — межбровье'+(v.sweat?'·пот':'')+'в котором проступает тревога';else if(v.bin<=-0.2)t='Уверенность';else t='Улыбка (ближе к радости)';return 'Рот в той же улыбке · улыбка глазами '+f2(v.low,2)+' → <b>'+t+'</b>';}});};
/* ---------- 4부 ---------- */
P.p4_think=function(h){FPANEL(h,{map:function(v){var G={front:[0,0],up:[0.5,-0.8],down:[0.2,0.8],side:[0.9,0]}[v.gaze];return {gx:G[0],gy:G[1],hand:v.hand,bGap:v.gap,bIn:0.2+v.gap*0.3,bOut:-0.1,mC:-0.1,open:0.9};},opt:{mark:'doctor'},
  info:function(ps,v){var t;if((v.gaze==='up'||v.gaze==='down')&&v.hand)t='Беспокойство'+(v.gap>0.3?'(глубина)':'');else if(v.gaze==='up'||v.gaze==='down')t='Лёгкое беспокойство';else if(v.gaze==='side')t='Рассеянность';else t=v.hand?'Слушает':'Беспристрастное';if(v.gap>0.6)t+=' — брови слишком сведены, начинает выглядеть сердитым';return '<b>'+t+'</b>';}});};
P.p4_panic=function(h){FPANEL(h,{map:function(v){return {bIn:0.9*v.raise,bOut:0.8*v.raise,open:1+0.25*v.raise,pupil:v.pupil,mO:v.mo,mC:-0.35*v.mo,wave:0.3*v.mo,sweat:v.sweat};},opt:{mark:'doctor'},
  extra:function(s,l,v){var d=1+0.6*v.raise;gauge(s,330,80,200,'Расстояние бровь–глаз (обычно 1.0)',d,1,1.6,C.teal,f2(d,2));gauge(s,330,140,200,'Доля раскрытия',(d-1),0,0.6,C.orange,f2((d-1)*100,0)+'%');gauge(s,330,200,200,'Размер зрачков',v.pupil,0.5,1,C.navy);},
  info:function(ps,v){var d=1+0.6*v.raise,r=d-1,t;if(r>=0.4&&v.pupil<=0.75)t=v.mo>=0.4?'Сильное замешательство':'Растерянность';else if(r>=0.3)t=v.pupil>0.75?'Удивление':'Между удивлением и растерянностью';else t='Слегка удивлён';if(v.sweat>0)t+=' + пот — добавляет смущения';return 'Доля раскрытия = ('+f2(d,2)+' − 1) ÷ 1 = <b>'+f2(r*100,0)+'%</b> → '+t;}});};
P.p4_dodge=function(h){FPANEL(h,{faces:function(v){var dr={gx:v.gz==='away'?0.8:-0.4,gy:v.gz==='away'?-0.8:0,mC:0.45,mO:0.3,wave:0.4,sweat:v.sweat,bIn:0.4,bOut:0.3};var hr={open:1-v.half,eyeAsym:v.asym,bIn:(v.asym>0||v.half>0)?-0.4:0,bAsym:v.asym*0.5,mC:-0.3,gx:-0.3};return [[150,140,72,dr,{mark:'doctor'},'Доктор'],[410,140,72,hr,{mark:'haru'},'Ха-ру']];},
  info:function(ps,v){var d=v.gz==='away'?(v.sweat?'Уклончивость':'Притворно-смущённое бормотание (без пота)'):'Невозмутимая улыбка';var hh=v.asym>=0.3&&v.half>=0.15?'Подозрение':v.half>=0.3&&v.asym<0.2?'Как сонные глаза':v.asym>=0.3?'Ближе к подозрению (прикройте глаза немного больше)':'Обычно';return 'Доктор: <b>'+d+'</b> · Харю: <b>'+hh+'</b>';}});};
P.p4_tilt=function(h){FPANEL(h,{map:function(v){return {pitch:v.pitch,mC:0.45,mAsym:v.asym,bAsym:v.asym*0.8,low:v.low,open:0.85,gy:v.pitch>0.2?0.6:(v.pitch<-0.2?-0.6:0),tilt:0};},opt:{mark:'doctor'},
  extra:function(s,l,v){var cx=440,cy=150,a=-v.pitch*30;var g=el('g',{transform:'rotate('+f2(a,1)+' '+cx+' '+(cy+40)+')'},s);el('ellipse',{cx:cx,cy:cy,rx:50,ry:60,fill:FC.skin,stroke:C.ink,'stroke-width':2},g);el('circle',{cx:cx+30,cy:cy-6,r:5,fill:C.ink},g);pth(g,'M'+P2(cx+48,cy+6)+' l10,10 l-10,4',{stroke:C.ink,w:2});pth(g,'M'+P2(cx+20,cy+32)+' q14,6 24,-4',{stroke:C.ink,w:2});
    var gy=v.pitch>0.2?1:(v.pitch<-0.2?-1:0);arrow(s,cx+40,cy-6,cx+120,cy-6+gy*(v.pitch>0.2?40:-40)*(gy?1:0),{stroke:C.orange,w:2,head:9});ktxt(s,cx,cy+120,v.pitch>0.2?'Подбородок поднят, взгляд сверху вниз':v.pitch<-0.2?'Подбородок опущен, взгляд снизу вверх':'Голова прямо',{size:13,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){var t;if(v.pitch>=0.45)t='Презрение';else if(v.pitch<=-0.3&&v.asym>=0.3)t='Задние мысли';else if(v.pitch<=-0.3)t='Робкий взгляд исподлобья (смотрит вверх)';else t=v.asym>=0.3?'Улыбка с примесью насмешки':'Ближе к улыбке доверия';return 'Голова '+num(v.pitch)+' · один уголок рта '+f2(v.asym,2)+' → <b>'+t+'</b>';}});};
/* ---------- 5부 ---------- */
P.p5_sleepy=function(h){FPANEL(h,{map:function(v){if(v.yawn)return {open:0.05,cc:0,mO:1,mW:1.1,tear:1,bIn:0.2,bOut:-0.3,tilt:8,teeth:0};var k=v.k;return {open:Math.max(0.12,1-k),bIn:0.1*k,bOut:-0.35*k,mO:0.14*k,tilt:14*k,gy:0};},opt:{mark:'haru'},
  extra:function(s,l,v){var vis=v.yawn?0:Math.max(0.12,1-v.k);var ex=440,ey=150,R=60;el('circle',{cx:ex,cy:ey,r:R,fill:FC.iris},s);el('rect',{x:ex-R-4,y:ey-R-4,width:2*R+8,height:(1-vis)*2*R+4,fill:FC.skin,stroke:C.ink,'stroke-width':3},s);ln(s,ex-R-10,ey-R+(1-vis)*2*R,ex+R+10,ey-R+(1-vis)*2*R,{stroke:C.ink,w:4});ktxt(s,ex,ey+R+26,'Видимые зрачки '+f2(vis,2),{size:13,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){if(v.yawn)return '<b>Зевок</b> — глаза закрыты, рот широко открыт, в уголках глаз слёзы';var vis=Math.max(0.12,1-v.k);var t=vis>=0.75?'Обычно':vis>=0.45?'Сонливость':vis>=0.2?'Сонливость':'Вот-вот заснёт';return 'Видимые зрачки = (10 − '+f2(10*(1-vis),1)+') ÷ 10 = <b>'+f2(vis,2)+'</b> → '+t+' · нижнее веко без изменений';}});};
P.p5_temp=function(h){FPANEL(h,{map:function(v){var t=v.t;if(t>=30){var k=clamp((t-25)/15,0,1);return {bIn:0.5*k,bOut:-0.3*k,open:1-0.4*k,mC:-0.3*k,mO:0.3*k,mW:1.1,sweat:Math.round(3*k),sweatLen:1,blush:0.5*k,steam:k>0.6?1:0};}if(t<=5){var c=clamp((10-t)/20,0,1);return {bIn:0.3*c,bGap:0.7*c,open:1-0.45*c,mO:0.2*c,mW:1-0.4*c,teeth:c>0.5?1:0,wave:0.6*c,blush:0.45*c,shake:c>0.4?1:0};}return {};},opt:{mark:'moa'},
  extra:function(s,l,v){var x=310,y0=40,H=220;el('rect',{x:x,y:y0,width:24,height:H,rx:12,fill:'#eef2f6',stroke:'#c3cbd5'},s);var t=clamp((v.t+10)/50,0,1);el('rect',{x:x+5,y:y0+H*(1-t),width:14,height:H*t,rx:7,fill:v.t>=30?C.red:v.t<=5?C.blue:C.green},s);ktxt(s,x+40,y0+H*(1-t)+5,v.t+'℃',{size:15,fill:C.ink,weight:'bold'});    ktxt(s,x+70,80,'30℃↑ мышцы расслабляются',{size:12.5,fill:C.red});ktxt(s,x+70,104,'Открытый рот · опущенные уголки глаз · длинный пот · пар',{size:11.5});ktxt(s,x+70,210,'5℃↓ мышцы сжимаются',{size:12.5,fill:C.blue});ktxt(s,x+70,234,'Переносица · рот сжат · дрожь · румяные щёки',{size:11.5});},
  info:function(ps,v){return v.t>=30?'<b>Жара</b> — направление расслабления мышц':v.t<=5?'<b>Холод</b> — направление сжатия мышц':'<b>Обычно</b> — температура заметно не меняет лицо';}});};
P.p5_pain=function(h){FPANEL(h,{map:function(v){var b=v.mode==='endure'?NAMED.endure[1]:NAMED.sick[1];return ext(b,{dark:v.dark,bGap:v.gap,noseWr:v.nose?0.8:0});},opt:{mark:'doctor'},
  info:function(ps,v){var t;if(v.nose&&v.gap>0.4)t='Сдерживание — напряжение собирается в центре лица';else if(v.dark>=0.4)t='Плохое самочувствие (жар) — тени под глазами';else if(v.gap>0.6)t='Гримаса — может выглядеть как гнев';else t='Слегка усталое лицо';return '<b>'+t+'</b>';}});};
var FOOD={bite:['Откусить',{mO:0.8,mC:0.5,teeth:1,open:0.9,low:0.3,blush:0.3},'Широко открытый рот + приподнятые уголки + зубы'],yummy:['Вкусно',NAMED.yummy[1],'Закрытые глаза (дугой вверх) + пухлые щёки + румянец'],yuck:['Невкусно',NAMED.yuck[1],'Рот отвращения с приподнятой нижней губой + прищуренные глаза + пот'],
  spicy:['Острый вкус',{bIn:-0.2,bGap:0.9,open:0.08,cc:0,pout:1,noseWr:0.8,sweat:2,blush:0.5,lines:2},'Глаза, рот и переносица сжались к центру'],eager:['Торопливо',{bIn:-0.3,bOut:0.3,open:1.1,gy:0.8,mO:0.3,puff:1,sweat:1},'Взгляд прикован к еде (вниз) + надутые щёки + приподнятые брови'],
  drink:['Лицо подвыпившего человека',{bIn:0.4,bOut:-0.25,open:0.08,cc:1,mC:0.8,mO:0.7,blush:0.9,lines:4,tilt:6},'Мышцы расслаблены, выражение стало крупнее + румяные щёки (лёгкая встреча взрослых)']};
P.p5_food=function(h){FPANEL(h,{map:function(v){return FOOD[v.r][1];},opt:{mark:'moa'},
  extra:function(s,l,v){el('ellipse',{cx:440,cy:250,rx:90,ry:24,fill:'#fff',stroke:'#c3cbd5','stroke-width':2},s);el('ellipse',{cx:440,cy:244,rx:60,ry:12,fill:v.r==='drink'?'#e7eef7':'#f6e3c8'},s);ktxt(s,440,120,FOOD[v.r][0],{size:18,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){return '<b>'+FOOD[v.r][0]+'</b> — '+FOOD[v.r][2];}});};
/* ---------- 6부 ---------- */
P.p6_shout=function(h){FPANEL(h,{map:function(v){var mc=-(-0.1*v.mo+v.pos*0.7*v.mo)/0.09;return {mO:v.mo,mC:clamp(mc,-6,1),teeth:1,tongue:1,pupil:v.pupil,bIn:-0.7,bOut:0.45,bGap:0.55,open:1.05};},opt:{mark:'haru'},
  extra:function(s,l,v){var x=440,top=90,Hm=150*v.mo,w=110,cy=top+Hm*v.pos;el('path',{d:'M'+P2(x-w,cy)+' Q'+P2(x,top-20)+' '+P2(x+w,cy)+' Q'+P2(x,top+Hm*1.3)+' '+P2(x-w,cy)+'Z',fill:FC.lip,stroke:C.ink,'stroke-width':3},s);
    ln(s,x-w-20,top+Hm*0.5,x+w+20,top+Hm*0.5,{stroke:PC.guide,w:1.5,dash:'6 4'});el('circle',{cx:x-w,cy:cy,r:6,fill:C.orange},s);el('circle',{cx:x+w,cy:cy,r:6,fill:C.orange},s);ktxt(s,x,top+Hm+60,'Высота рта '+f2(40*v.mo,0)+'px → уголки рта '+f2(40*v.mo*v.pos,0)+'px ниже',{size:12.5,anchor:'middle',fill:C.ink});},
  info:function(ps,v){var t=v.pos>=0.35&&v.pos<=0.65?'Крик':v.pos<0.25?'Рот, открытый только вниз, как при зевке или удивлении':'Уголки рта слишком опущены — ближе к вою или гримасе';return 'Место уголков рта '+f2(v.pos,2)+'(центр 0.5) → <b>'+t+'</b>'+(v.pupil<=0.7&&t==='Крик'?' · маленькие зрачки делают крик агрессивным':'');}});};
P.p6_spell=function(h){FPANEL(h,{map:function(v){var p=lerpFace('neutral','shout',v.focus);if(v.focus<0.5){p.open=lerp(0.45,1,v.focus*2);p.mO=Math.max(p.mO,0.12);}p.under=v.under;return p;},opt:{mark:'haru'},
  extra:function(s,l,v){var x=440,y=250;el('line',{x1:x-60,y1:y+30,x2:x+20,y2:y-60,stroke:'#8a6d3b','stroke-width':6,'stroke-linecap':'round'},s);el('circle',{cx:x+24,cy:y-66,r:10+v.under*16,fill:'#ffe680',opacity:f2(0.4+0.6*v.under,2)},s);for(var i=0;i<6;i++){var a=rad(-90+i*60);ln(s,x+24+Math.cos(a)*16,y-66+Math.sin(a)*16,x+24+Math.cos(a)*(22+v.under*20),y-66+Math.sin(a)*(22+v.under*20),{stroke:'#e8a317',w:2,op:v.under});}ktxt(s,x,60,v.under>=0.5?'Свет идёт снизу':'Свет идёт сверху',{size:13,anchor:'middle',fill:C.ink,weight:'bold'});},
  info:function(ps,v){return (v.focus<0.4?'Спокойное заклинание':v.focus>0.6?'Выкрикиваемое заклинание':'Заклинание — между спокойствием и криком')+' · '+(v.under>=0.5?'<b>Свет снизу</b>: тени над глазами и на лбу создают загадочность':'<b>Обычный свет</b>: магическая сцена выглядит обычной');}});};
P.p6_impact=function(h){FPANEL(h,{map:function(v){return {eyeAsym:v.asym,bIn:-0.4,bOut:0.3,bGap:0.5,bAsym:v.asym*0.4,open:1,teeth:v.teeth?1:0,mO:v.teeth?0.22:0.1,mC:-0.3,tilt:v.tilt,sweat:1};},opt:{mark:'haru'},
  extra:function(s,l,v){var r=1-0.6*v.asym;gauge(s,330,90,200,'Высота большего глаза',10,0,10,C.navy,'10');gauge(s,330,140,200,'Высота меньшего глаза',10*r,0,10,C.orange,f2(10*r,1));gauge(s,330,190,200,'Асимметричное соотношение',r,0,1,r<=0.6?C.red:C.teal,f2(r,2));},
  info:function(ps,v){var r=1-0.6*v.asym,t=r<=0.6?'Момент шока':r<0.85?'Гримаса с лёгким шоком':'Обе стороны одинаковы — гримаса · гнев';return 'Асимметричное соотношение = '+f2(10*r,1)+' ÷ 10 = <b>'+f2(r,2)+'</b> → '+t;}});};
P.p6_faint=function(h){FPANEL(h,{map:function(v){return {bIn:0.7*v.brow,bOut:-0.3*v.brow,open:0.05,cc:+v.cc,mO:0.12,tilt:v.tilt,sweat:v.sweat};},opt:{mark:'haru'},
  info:function(ps,v){var t;if(v.brow>=0.4&&+v.cc===0)t='Обморок';else if(v.brow<0.25&&+v.cc===-1)t='сон';else t='Неоднозначность — попробуйте согласовать брови и закрытые глаза в одну сторону';if(t==='Обморок'&&v.tilt>=18)t+='(голова сильно наклонена, будто силы ушли)';return '<b>'+t+'</b>';}});};
/* ---------- 7부 ---------- */
var XF={emo:{shy:'shy',serious:'serious',dokit:'startled affection (heart-fluttering)',confident:'confident'},
  brow:{worried:'inner ends of the eyebrows raised (worried slant)',low:'inner eyebrows slightly lowered, NO furrow between the brows',up:'eyebrows raised high',furrow:'brows pulled together with a deep furrow'},
  eye:{away:'eyes glancing away to the side',front:'steady gaze straight ahead',wide:'eyes wide with large irises and two highlights',half:'eyes smiling only slightly'},
  mouth:{wave:'slightly wavy small mouth',down:'lips closed with corners slightly down',small:'small round open mouth with corners slightly lifted',grin:'grin showing teeth'},
  mark:{b2:'2–3 short diagonal blush hatch lines on each cheek',b4:'4 blush hatch lines on each cheek',none:'no symbols',sweat:'one small sweat drop on the temple'},
  k:{slight:'slight',clear:'clear',intense:'intense'},
  who:{moa:"Moa (adult in her twenties) with EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear, long ash-beige wavy hair, amber eyes — attach refs/moa_sheet.png",name:'Moa'},
  frame:{bust:'bust portrait, plain white background',none:''}};
var XK=['emo','brow','eye','mouth','mark','k','who','frame'],XN={emo:'Название эмоции',brow:'Брови',eye:'Глаза',mouth:'Рот',mark:'Знаки',k:'Сила',who:'Персонаж и фиксированные значения',frame:'Композиция и фон'};
function exprPrompt(o){var score=0,miss=[],warn=[];XK.forEach(function(k){if(o[k]&&o[k]!=='none'||(k==='mark'&&o[k]==='none')||(k==='frame'&&o[k]==='bust'))score++;else miss.push(XN[k]);});
  if(o.emo==='shy'&&o.eye==='front')warn.push('Смущение, но прямой взгляд — нужно отводить взгляд.');if(o.emo==='serious'&&o.brow==='furrow')warn.push('Серьёзность с морщиной между бровями — лицо становится злым.');if(o.emo==='serious'&&o.mouth==='grin')warn.push('Серьёзность не сочетается с улыбкой с видимыми зубами.');
  if(o.emo==='dokit'&&o.mark==='none')warn.push('Без символов внезапная тревога — это просто удивление.');if(o.emo==='confident'&&o.eye==='away')warn.push('Уверенность не отводит взгляд.');if(o.who==='name')warn.push('Одно название меняет лицо — используйте фиксированные значения и референс-лист.');if(o.frame==='none')warn.push('Без описания композиции сравнивать выражения трудно.');
  var t=[];if(o.who)t.push(XF.who[o.who]+'.');if(o.emo)t.push('Expression: '+(o.k?XF.k[o.k]+' ':'')+XF.emo[o.emo]+'.');['brow','eye','mouth','mark'].forEach(function(k){if(o[k])t.push(XN[k]==='Брови'?'Brows — '+XF.brow[o.brow]+'.':k==='eye'?'Eyes — '+XF.eye[o.eye]+'.':k==='mouth'?'Mouth — '+XF.mouth[o.mouth]+'.':'Marks — '+XF.mark[o.mark]+'.');});if(o.frame==='bust')t.push(XF.frame.bust+'.');t.push('No text, no letters, adult proportions.');
  return {text:t.join('\n'),score:score,miss:miss,warn:warn};}
function exprFace(o){var p={};if(o.emo)p=FP(NAMED[o.emo][1]);var B={worried:{bIn:0.6,bOut:-0.2,bGap:0},low:{bIn:-0.45,bOut:0.2,bGap:0},up:{bIn:0.8,bOut:0.7,bGap:0},furrow:{bIn:-0.8,bOut:0.4,bGap:0.9}},Y={away:{gx:-0.8,open:0.85},front:{gx:0,gy:0},wide:{open:1.2,hl:2,pupil:1},half:{low:0.15}},M={wave:{wave:0.5,mO:0,mC:0.1},down:{mC:-0.2,mO:0,teeth:0},small:{mO:0.35,mC:0.2,mW:0.7,teeth:0},grin:{mC:0.8,mO:0.35,teeth:1}},K={b2:{lines:3,blush:0.4},b4:{lines:4,blush:0.6},none:{lines:0,blush:0,sweat:0},sweat:{sweat:1}};
  [B[o.brow],Y[o.eye],M[o.mouth],K[o.mark]].forEach(function(x){if(x)for(var k in x)p[k]=x[k];});var m={slight:0.6,clear:1,intense:1.3}[o.k]||1;['bIn','bOut','mC','mO'].forEach(function(k){if(p[k]!=null)p[k]*=m;});if(p.lines)p.lines=Math.round(p.lines*m);return FP(p);}
function exprForm(box,on){var c=box;var F={};return {get:function(){var o={};XK.forEach(function(k){var e=c.querySelector('[name='+k+']');o[k]=e?e.value:'';});return o;}};}
P.p7_prompt=function(h){var W=560,H=300;var pb=document.createElement('div');pb.className='promptbox';pb.innerHTML='<b>Собранная фраза выражения</b><pre aria-live="polite"></pre><button type="button" class="btn copy">Копировать</button>';h.parentNode.appendChild(pb);
  var F=exprForm(ctl(h));function draw(){var o=F.get(),r=exprPrompt(o);var s=svgOf(h,W,H,'Образец лица, нарисованный по собранной формуле');el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);face(s,420,140,78,exprFace(o),{mark:o.who==='moa'?'moa':''});
    XK.forEach(function(k,i){var ok=!!o[k];el('rect',{x:120,y:16+i*33,width:ok?150:30,height:22,rx:5,fill:ok?C.teal:'#e3e8ee'},s);ktxt(s,112,32+i*33,XN[k],{size:12.5,anchor:'end',fill:C.ink});});
    pb.querySelector('pre').textContent=r.text;out(h).innerHTML='Чек-лист <b>'+r.score+' / 8</b>'+(r.miss.length?' · Не хватает: '+r.miss.join(', '):'')+(r.warn.length?'<br>'+tag(false,'⚠ '+r.warn.join(' ')):'<br>'+tag(true,'Конфликтов нет'));}
  allIn(h,draw);draw();};
P.p7_anchor=function(h){var W=560,H=300,seed=7;seg2(h,function(){seed++;draw();});allIn(h,draw);
  function draw(){var v=vals(h),p=v.p,n=v.n,all=Math.pow(p,n);var s=svgOf(h,W,H);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);var r=rng(seed*97+n);var bad=0;
    for(var i=0;i<n;i++){var x=40+(i%8)*68,y=50+Math.floor(i/8)*84;var ok=r()<p;if(!ok)bad++;face(s,x,y,22,{mC:0.4,low:0.3},{mark:ok?'moa':'',hair:ok?FC.hair:'#8a5a3c',body:false});if(!ok)el('circle',{cx:x+18,cy:y-24,r:8,fill:C.red},s);}
    lab(s,W/2,H-12,'(вероятность верного ответа на одну карточку)^число карточек = '+f2(p,2)+'^'+n+' = '+f2(all,3),{size:14});
    out(h).innerHTML='Вероятность, что все это одна и та же Моа <b>'+f2(all,2)+'</b> · карточки, в которых в этом розыгрыше смешался другой человек <b>'+bad+'</b> карточек (красные точки) — чем ниже вероятность, тем чаще ошибаются одна-две карточки.';}
  draw();};
P.p7_style=function(h){FPANEL(h,{map:function(v){var k=v.k,st=v.st;if(st==='anime')return {bIn:0.07*k,gx:-0.06*k,wave:0.07*k,lines:Math.round(0.6*k),blush:0.2+0.05*k,sweat:k>=7?1:0,mC:0.15};if(st==='semi')return {bIn:0.06*k,gx:-0.06*k,wave:0.03*k,lines:0,blush:0.08*k,hl:2,mC:0.15};return {bIn:0.05*k,gx:-0.05*k,lines:0,blush:0.06*k,hl:1,mC:0.12,dark:0.03*k,furrow:k>=6?0.4:0};},
  opt:{},extra:function(s,l,v){var T={anime:['Количество и размер знаков','Штриховой румянец','Капли пота','Преувеличение глаз и рта'],semi:['Знаки уменьшить','Лёгкий румянец','Влажные глаза (блики)','Слегка мышцы'],real:['Без знаков','Покраснение кожи','Мелкие морщинки у глаз','Влажные глаза']}[v.st];ktxt(s,330,70,{anime:'Аниме-стиль',semi:'Полуреалистичный',real:'Фотореализм'}[v.st]+'инструмент интенсивности',{size:15,fill:C.ink,weight:'bold'});T.forEach(function(t,i){el('rect',{x:330,y:90+i*42,width:200,height:32,rx:8,fill:'#f2f6fa',stroke:'#d5dbe2'},s);ktxt(s,344,111+i*42,t,{size:13,fill:C.navy});});},
  info:function(ps,v){return 'Сила '+v.k+' · '+{anime:'Аниме-стиль — передаётся символами',semi:'Полуреалистичный — меньше знаков, выразительность через кожу и глаза',real:'Фотореализм — без символов, через цвет кожи, морщины и влажные глаза (вымышленная взрослая модель)'}[v.st];}});};
var SHEET12=['neutral','trust','joy','shy','surprise','dokit','serious','anger','sad','longing','panic','sleepy'];
P.p7_sheet=function(h){var W=560,H=340,mode='one';seg2(h,function(x){mode=x;draw();});allIn(h,draw);
  function draw(){var v=vals(h),p=v.p;var s=svgOf(h,W,H);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);var r=rng(11+Math.round(p*100));
    SHEET12.forEach(function(k,i){var x=70+(i%4)*140,y=56+Math.floor(i/4)*98;var ok=mode==='one'?true:r()<p;el('rect',{x:x-62,y:y-48,width:124,height:92,rx:6,fill:'#fff',stroke:ok?'#d5dbe2':C.red,'stroke-width':ok?1:2.4},s);face(s,x,y,26,NAMED[k][1],{mark:ok?'moa':'',hair:ok?FC.hair:'#8a5a3c',body:false});ktxt(s,x,y+40,NAMED[k][0],{size:10.5,anchor:'middle',fill:C.muted});});
    var all=Math.pow(p,12);out(h).innerHTML=mode==='one'?'По одной карточке: в среднем 1 ÷ '+f2(p,2)+' = '+f2(1/p,2)+'раз → при 12 карточках <b>'+f2(12/p,1)+'</b> (карточки для проверки '+f2(12/p,1)+'шт.). Переделываем только неверные карточки.':'12 карточек за раз: вероятность угадать все '+f2(p,2)+'^12 = '+f2(all,3)+' → среднее <b>'+f2(1/all,1)+'</b> розыгрышей, примерно <b>'+f2(12/all,0)+'шт.</b>. Красная рамка — карточка другого человека, попавшая в эту выборку.';}
  draw();};
/* ---------- 8부 ---------- */
var CHECK8=['① Эмоция — совпадают ли задуманная эмоция и её доля?','② Детали — верны ли брови, глаза, рот, взгляд и поворот головы?','③ Сила — не слишком ли слабо или сильно?','④ Знаки — верны ли румянец, пот и слёзы?','⑤ Постоянные значения — тот же человек и тот же возраст?'];
var FAIL8=[1,1,1,2,3,3,4,3];
var FAILWHY8=['Название эмоции было, но без указаний по бровям, глазам и рту, поэтому все четыре карточки получились одинаковой улыбкой.','Уверенность, но глаза тоже широко улыбаются.','Одна морщина на переносице превратила серьёзность в гнев.','Направление эмоции верное, но сила слишком большая — получился громкий плач.','Не хватает символа румянца смущения.','В сигналах скрытых чувств (бегающий взгляд, пот) чего-то не хватает.','Выражение верное, но расположение ленты и ободка поменялось.','Короткая капля пота — прочитано как напряжение.'];
P.p8_check=function(h){var c=ctl(h),sel=c.querySelector('select');h.innerHTML='';var list=document.createElement('div');list.style.cssText='display:flex;flex-direction:column;gap:6px';h.appendChild(list);var done=0;
  function build(){list.innerHTML='';done=0;CHECK8.forEach(function(t,i){var b=document.createElement('button');b.type='button';b.className='btn';b.style.textAlign='left';b.textContent=t;b.addEventListener('click',function(){press(i,b);});list.appendChild(b);});out(h).innerHTML='Отметьте чек-лист <b>сверху вниз</b>.';}
  function press(i,b){var f=+sel.value,at=FAIL8[f];if(done>=99)return;if(i!==done){out(h).innerHTML='По порядку! Сначала <b>'+CHECK8[done].split(' — ')[0]+'</b>. Порядок — от эмоции к постоянным значениям.';return;}
    if(i<at){b.style.borderColor=C.green;b.style.background='#ecf7ef';b.textContent=CHECK8[i]+' — пройдено';done++;out(h).innerHTML=CHECK8[i].split(' — ')[0]+' Пройдено. Переходим к следующему пункту.';}
    else{b.style.borderColor=C.red;b.style.background='#fdeceb';b.textContent=CHECK8[i]+' — здесь ошибка';done=99;out(h).innerHTML='<b>'+CHECK8[i].split(' — ')[0]+'</b> — впервые ошибка здесь: '+FAILWHY8[f]+' карточка ошибки f ниже'+(f+1)+'смотрите, какую деталь исправить в';}}
  sel.addEventListener('change',build);build();};
P.p8_drift=function(h){FPANEL(h,{map:function(v){return {pupil:v.big?1.15:0.95,open:v.big?1.15:1,hl:v.big?2:1,mW:v.small?0.5:1,pout:v.small?1:0,blush:v.blush?0.9:0,lines:v.blush?2:0,puff:v.puff?1:0,mC:0.2};},opt:function(v){return {nonose:v.short};},extra:function(s,l,v){var n=['big','small','blush','puff','short'].filter(function(k){return v[k];}).length;gauge(s,330,100,200,'Признаки юности',n,0,5,n>=4?C.red:n>=2?C.orange:C.teal,n+' / 5');ktxt(s,330,170,n<=1?'Выглядит как взрослый':n<=3?'Начинает выглядеть моложе':'Выглядит как ребёнок — укажите взрослый возраст и пропорции',{size:13,fill:n>=4?C.red:C.ink,weight:'bold'});},
  info:function(ps,v){var n=['big','small','blush','puff','short'].filter(function(k){return v[k];}).length;return 'Сигнал '+n+'шт. — '+(n<=1?'Нормально':n<=3?'Внимание: в описании используйте adult in her twenties':'Внимание: переносите интенсивность выражения в символы и сохраняйте пропорции лица');}});
};
/* ===================== 실전 연습장 ===================== */
function practice(){tpl();var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'assemble');
  assemble();mixer();workshop();desk();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
/* 표정 조립대: 목표마다 판정 규칙 */
var ASM={serious:['Серьёзность',function(v){return [['Внутренние концы бровей опущены (−0.25 и ниже)',v.bIn<=-0.25],['Без морщины на переносице (ниже 0.45)',v.bGap<0.45],['Уголки рта слегка опущены (−0.5…0)',v.mC<=0&&v.mC>=-0.5&&v.mO<0.15],['Без знаков',v.lines===0&&v.sweat===0]];}],
 dokit:['Внезапная тревога',function(v){return [['Брови подняты (0.5 и выше)',v.bIn>=0.5],['Широко открытые глаза (1.1 и выше)',v.open>=1.1],['Рот открыт, уголки рта 0 и выше',v.mO>=0.2&&v.mC>=0],['Штриховка румянца, 3 и более линий',v.lines>=3]];}],
 dodge:['Уклончивость',function(v){return [['Взгляд уходит вверх (−0.5 и ниже)',v.gy<=-0.5],['Уголки рта подняты (0.2 и выше)',v.mC>=0.2],['Рот открыт (0.1 и выше)',v.mO>=0.1],['Пот: 1 и более',v.sweat>=1]];}],
 sleepy:['Сонливость',function(v){return [['Верхнее веко опущено (0.45 и ниже)',v.open<=0.45],['Брови опущены (внешние концы 0 и ниже)',v.bOut<=0],['Рот не улыбается (−0.3…0.2)',v.mC<=0.2&&v.mC>=-0.3],['Нет румянца и пота',v.lines===0&&v.sweat===0]];}]};
function assemble(){var S=document.getElementById('assemble');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value;var v={};['bIn','bOut','bGap','open','gy','mC','mO','lines','sweat'].forEach(function(n){v[n]=+q(n).value;});var it=ASM[tk][1](v);var all=it.every(function(x){return x[1];});if(all&&touched)hit[tk]=1;
    board(S.querySelector('.board'),it.map(function(x){return [x[0],x[1]?'Верно':'Пока',x[1]];}));
    var s=sv(S,'.g1',430,320,'Моё лицо');face(s,215,140,86,{bIn:v.bIn,bOut:v.bOut,bGap:v.bGap,open:v.open,gy:v.gy,mC:v.mC,mO:v.mO,lines:v.lines,blush:v.lines?0.2+0.08*v.lines:0,sweat:v.sweat},{mark:'moa'});lab(s,215,312,'Моё лицо');
    var s2=sv(S,'.g2',360,320,'Образец-цель');face(s2,180,140,80,NAMED[tk][1],{mark:'moa'});lab(s2,180,312,'Цель: '+ASM[tk][0]+(hit[tk]?' ✓':''));
    var M=[!!hit.serious,!!hit.dokit,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','Доктор','Цель: '+ASM[tk][0]+'. Верных пунктов '+it.filter(function(x){return x[1];}).length+' / 4.'],['moa','e10','Моа',all?'Жюри '+ASM[tk][0]+'(так и прочитали!)':'Некоторые детали ещё не подходят. Посмотрите на красные линии на верхней панели.'],['fruitfly','e09','Дрозофила',tk==='serious'?'Ключ к серьёзности — расслабленное межбровье.':tk==='dokit'?'Внезапная тревога — это удивление плюс румянец.':tk==='dodge'?'При уклончивости взгляд ускользает и появляется пот.':'При сонливости опускается только верхнее веко.']]);}
  wire(S,upd);upd();}
/* 감정 믹서 */
var MIX={dokit:['Внезапная тревога','surprise','joy',0.5],longing:['Трогательность','sad','joy',0.6],panic:['Растерянность','surprise','fear',0.5],scorn:['Презрение','disgust','anger',0.5]};
function mixer(){var S=document.getElementById('mixer');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value,T=MIX[tk],a=q('a').value,b=q('b').value,w=+q('w').value;var wa=a===T[1]?w:(b===T[1]?1-w:null);var pair=(a===T[1]&&b===T[2])||(a===T[2]&&b===T[1]);var okW=pair&&wa!=null&&Math.abs(wa-T[3])<=0.15+1e-9;if(pair&&okW&&touched)hit[tk]=1;
    board(S.querySelector('.board'),[['Две эмоции',EMO6[a][0]+' + '+EMO6[b][0],pair],['Соотношение',EMO6[a][0]+' '+f2(w,2)+' : '+EMO6[b][0]+' '+f2(1-w,2),okW],['Созданное выражение',ASM[tk]?ASM[tk][0]:T[0],pair&&okW],['Верное выражение',Object.keys(hit).length+' / 4',Object.keys(hit).length===4]]);
    var m=mixFace(a,b,w);var s=sv(S,'.g1',430,320,'Смешанное лицо');face(s,70,110,40,EMO6[a][1],{mark:'haru',body:false});lab(s,70,190,'A '+EMO6[a][0],{size:12});face(s,360,110,40,EMO6[b][1],{mark:'haru',body:false});lab(s,360,190,'B '+EMO6[b][0],{size:12});face(s,215,140,80,m,{mark:'haru'});lab(s,215,312,'Смешанное лицо');
    var s2=sv(S,'.g2',360,320,'Образец-цель');face(s2,180,140,80,NAMED[tk][1],{mark:'haru'});lab(s2,180,312,'Цель: '+T[0]+(hit[tk]?' ✓':''));
    var M=[!!hit.dokit,!!hit.panic,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','Доктор','Смешанное значение = доля × A + (1 − доля) × B. Внутренние концы бровей '+num(m.bIn)+', уголки рта '+num(m.mC)+'.'],['haru','e10','Ха-ру',pair?(okW?'Обе эмоции и соотношение совпали!':'Эмоция верная, попробуйте немного сдвинуть соотношение.'):'Попробуйте заново выбрать два чувства, из которых складывается это выражение.'],['fruitfly','e09','Дрозофила','Подсказка: '+T[0]+' — это сочетание двух соседних эмоций (карта выражений в оглавлении).']]);}
  wire(S,upd);upd();}
/* 표정 문장 공방 */
function workshop(){var S=document.getElementById('workshop');if(!S)return;var touched=false;var box=S.querySelector('.ow');
  var SEL={emo:[['','(выравнивание)'],['shy','Смущение'],['serious','Серьёзность'],['dokit','Внезапная тревога'],['confident','Уверенность']],brow:[['','(выравнивание)'],['worried','八 (внутренние концы подняты)'],['low','Внутренний край опущен, без морщины между бровями'],['up','Всё поднято'],['furrow','Морщина на переносице']],eye:[['','(выравнивание)'],['away','Избегает взгляда'],['front','Прямой взгляд'],['wide','Широко открыты · два блика'],['half','Глаза улыбаются меньше']],mouth:[['','(выравнивание)'],['wave','Волнистый рот'],['down','Сжат и слегка опущен'],['small','Слегка приоткрыт'],['grin','Улыбка с видимыми зубами']],mark:[['','(выравнивание)'],['b2','Штриховка румянца, 2–3 линии'],['b4','Штриховка румянца, 4 линии'],['none','Без знаков'],['sweat','Одна капля пота']],k:[['','(выравнивание)'],['slight','Слабо'],['clear','Отчётливо'],['intense','Сильно']],who:[['','(выравнивание)'],['moa','Моа (постоянные значения + базовый лист)'],['name','Только название']],frame:[['','(выравнивание)'],['bust','Выше груди, белый фон'],['none','(не указано)']]};
  box.innerHTML=XK.map(function(k){return '<label>'+XN[k]+' <select name="'+k+'">'+SEL[k].map(function(o){return '<option value="'+o[0]+'">'+o[1]+'</option>';}).join('')+'</select></label>';}).join('');
  var job=S.querySelector('[name=job]');var hitS=false,hitY=false;
  function get(){var o={};XK.forEach(function(k){o[k]=S.querySelector('[name='+k+']').value;});return o;}
  function upd(e){if(e)touched=true;var o=get(),r=exprPrompt(o);var add=job.value==='edit'?'\nInpaint ONLY the brows, eyes, mouth and cheeks; keep the hair, headband, ribbon, clothes and framing unchanged.':job.value==='sheet'?'\nMatch the intensity and framing of the other portraits in the expression sheet.':'';S.querySelector('.g1 pre').textContent=r.text+add;
    var need={key:o.who==='moa'&&o.frame==='bust',edit:o.who==='moa'&&!!o.emo,sheet:o.who==='moa'&&!!o.k&&o.frame==='bust'}[job.value];
    if(touched&&o.emo==='serious'&&o.brow==='low'&&o.eye==='front'&&o.mouth==='down')hitS=true;
    if(touched&&o.emo==='shy'&&o.brow==='worried'&&o.eye==='away'&&o.mark==='b2'&&o.mouth==='wave')hitY=true;
    board(S.querySelector('.board'),[['Чек-лист',r.score+' / 8',r.score===8],['Соответствие запрошенной ситуации',need?'Верно':'Недостаточно',need],['Предупреждение о конфликте',r.warn.length+'шт.',r.warn.length===0],['Серьёзность · смущение',(hitS?'Серьёзность ✓ ':'Серьёзность · ')+(hitY?'Смущение ✓':'Смущение'),hitS&&hitY]]);
    var s=sv(S,'.g2',360,300,'Образец, нарисованный по описанию');face(s,180,130,74,exprFace(o),{mark:o.who==='moa'?'moa':''});
    var M=[r.score===8&&r.warn.length===0,hitS,hitY];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','Доктор','Запрошенная ситуация: '+job.options[job.selectedIndex].text+'. '+(need?'Содержит нужные детали.':'Для этой ситуации не хватает необходимой детали (начните с персонажа, фиксированных значений и композиции).')],['moa','e10','Моа','Чек-лист '+r.score+' / 8'+(r.miss.length?', не хватает: '+r.miss.join(', '):'!')],['fruitfly','e09','Дрозофила',r.warn.length?r.warn[0]:'Конфликтов нет. Детали совпадают.']]);}
  wire(S,upd);var cp=S.querySelector('.copy');if(cp)cp.addEventListener('click',function(){var t=S.querySelector('.g1 pre').textContent;if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){cp.textContent='Скопировано';},function(){cp.textContent='Выберите и скопируйте вручную';});});upd();}
/* 진단 데스크 */
var DESK_CA=['Только слово эмоции (без деталей)','Улыбка до глаз','Морщина на переносице','Слишком сильно','Нет символа румянца','Нет взгляда и пота','Постоянные значения изменились','Короткая капля пота'];
var DESK_SYM=['Карточки радости, грусти, удивления и гнева все выглядят одинаковой мягкой улыбкой','Запрошена уверенность, но лицо открыто и радостно улыбается, даже глазами','Серьёзно слушающее лицо выглядит так, будто человек злится на спрашивающего','Трогательная сцена прощания, но рот широко открыт и человек громко рыдает','Смущённое от похвалы лицо, но выглядит так, будто человек думает о своём','Доктор, который отмахивается, смотрит прямо и спокойно улыбается','В одной из трёх карточек лента на другой стороне, в одной нет ободка','Лицо измученное жарой, но будто что-то напугало и напрягло'];
function desk(){var S=document.getElementById('desk');if(!S)return;var CA=DESK_CA,SYM=DESK_SYM;
  var cur=0,streak=0,seen={},wrong=0,right=0,touched=false;var r=rng(Date.now()%9999+1);
  function next(){cur=Math.floor(r()*8);S.querySelector('.sym').textContent='Симптомы: '+SYM[cur];var o=S.querySelector('.deskopts');o.innerHTML='';
    var opts=[cur];while(opts.length<4){var k=Math.floor(r()*8);if(opts.indexOf(k)<0)opts.push(k);}opts.sort(function(){return r()-.5;});
    opts.forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=CA[k];b.addEventListener('click',function(){touched=true;if(k===cur){streak++;right++;seen[cur]=1;b.classList.add('ok');setTimeout(next,500);}else{streak=0;wrong++;b.classList.add('no');}upd();});o.appendChild(b);});}
  function upd(){var n=Object.keys(seen).length;board(S.querySelector('.board'),[['Серия правильных ответов',streak,streak>=3],['Верный тип',n+' / 8',n===8],['Угадано',right,right>0],['Неверно',wrong,wrong===0]]);
    var M=[streak>=3,n===8,right>=5&&wrong===0];if(touched)missions(S.querySelector('.missions'),M,true);
    var s=sv(S,'.g2',360,200,'Типы верных ошибок');CA.forEach(function(t,i){el('rect',{x:16+(i%4)*86,y:20+Math.floor(i/4)*90,width:78,height:70,rx:8,fill:seen[i]?'#e8f6ec':'#f2f4f7',stroke:seen[i]?C.green:'#d5dbe2'},s);ktxt(s,55+(i%4)*86,60+Math.floor(i/4)*90,'f'+(i+1)+(seen[i]?' ✓':''),{size:14,anchor:'middle',fill:C.ink});});
    var s1=sv(S,'.g1',430,240,'Лицо с симптомами');var FK=['neutral','joy','anger','sad','shy','trust','neutral','hot'];face(s1,215,110,72,ext(NAMED[FK[cur]][1],cur===4?{lines:0,blush:0}:cur===7?{sweat:1,sweatLen:0,open:1.2,steam:0}:{}),{mark:cur===5?'doctor':'moa',body:false});
    say(S.querySelector('.talk'),[['doctor','e10','Доктор','Порядок: эмоция → детали → сила → знаки → постоянные значения.'],['sia','e10','Сия','Серия '+streak+'шт., верных типов '+n+' / 8.'],['x2','e09','Жюри X2',wrong?'Ошибки можно пересмотреть в карточках неудач в части 8.':'Ошибок пока нет!']]);}
  next();upd();}
/* 빈 표정 시트 (practice/sheet.html) */
var SHEET_TXT={neutral:['Горизонтально','Обычно, прямо','Закрыты','Нет'],trust:['Слегка округло','Нижнее веко немного приподнято','Уголки рта немного','Нет'],joy:['Немного поднято','Улыбающиеся глаза','Рот приоткрыт, уголки подняты','Лёгкий румянец'],shy:['八 (форма)','Избегает взгляда','Волнистая линия','2 штриха'],surprise:['Подняты высоко','Широко открыты','Округло приоткрыт','Нет'],dokit:['Поднято','Широко, два блика','Слегка приоткрыт · уголки рта подняты','4 штриха · пот'],
  serious:['Внутренний край опущен, межбровье расслаблено','Прямой взгляд','Сжат и слегка опущен','Нет'],anger:['Внутренний край опущен + морщина между бровями','Сверлящий взгляд','этот оскал','Нет'],sad:['八 (форма)','Наполовину, вниз','Уголки рта опущены','(слёзы)'],longing:['八 (форма)','Влажные глаза','Почти закрыты','2 штриха'],panic:['Сильно поднято','Маленькие зрачки','Приоткрыт, волнистый','Пот 2'],sleepy:['Обвисание','Верхнее веко опущено','Приоткрыт наполовину','Нет']};
function tpl(){var T=document.getElementById('tpl');if(!T)return;var sheet=T.querySelector('.tsheet');var mode='blank';
  function render(){sheet.innerHTML='';SHEET12.forEach(function(k,i){var d=document.createElement('div');d.className='tcut';
      var svg=el('svg',{viewBox:'0 0 240 200',role:'img','aria-label':'Выражение '+(i+1)+' место для картинки'});el('rect',{x:0,y:0,width:240,height:200,fill:'#fff'},svg);
      if(mode==='sample')face(svg,120,95,52,NAMED[k][1],{mark:'moa',body:false});else{el('rect',{x:1,y:1,width:238,height:198,fill:'#fff',stroke:'#3a3f47','stroke-width':2},svg);el('ellipse',{cx:120,cy:100,rx:52,ry:62,fill:'none',stroke:'#d5dbe2','stroke-dasharray':'5 5','stroke-width':1.5},svg);ln(svg,68,104,172,104,{stroke:'#e3e8ee',w:1});ln(svg,120,38,120,162,{stroke:'#e3e8ee',w:1});ktxt(svg,8,18,'NO. '+(i+1),{size:12,fill:'#9aa5b1'});}
      d.appendChild(svg);var labs=['Выражение','Брови','Глаза','Рот','Знаки'];var vals=mode==='sample'?[NAMED[k][0]].concat(SHEET_TXT[k]):['','','','',''];
      d.insertAdjacentHTML('beforeend',labs.map(function(l,j){return '<div class="trow'+(j?' small':'')+'"><b>'+l+'</b><span>'+vals[j]+'</span></div>';}).join(''));sheet.appendChild(d);});}
  T.querySelectorAll('[data-mode]').forEach(function(b){b.addEventListener('click',function(){mode=b.dataset.mode;T.querySelectorAll('[data-mode]').forEach(function(x){x.classList.toggle('on',x===b);});
    var f=T.querySelector('.thead');f.querySelectorAll('[data-sample]').forEach(function(x){x.textContent=mode==='sample'?x.dataset.sample:'';});render();});});
  var pr=T.querySelector('[data-print]');if(pr)pr.addEventListener('click',function(){window.print();});render();}
/* 프롬프트 복사 버튼 */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.promptbox .copy');if(!b||b.closest('#workshop'))return;var pre=b.parentNode.querySelector('pre');if(!pre)return;var t=pre.textContent;
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){b.textContent='Скопировано';},function(){b.textContent='Выберите и скопируйте вручную';});else b.textContent='Выберите и скопируйте вручную';});
/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);var LG=(document.documentElement.lang||'ko').slice(0,2);function tx(o){o=o||{};return o[LG]||o.en||o.ko||'';}
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='Поиск понятия (например: брови, румянец, смешивание)';inp.setAttribute('aria-label','Поиск по индексу знаний');
  var TY={Concept:'Понятие',Method:'Способ',Analogy:'Метафора',Application:'Употребление',OpenQuestion:'Открытый вопрос'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+tx(n.label)+' '+tx(n.definition)).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?tx(m.label):'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+tx(n.label)+'</b><span class="muted">'+(tx(n.label)===n.label.en?'':n.label.en)+'</span><div>'+tx(n.definition)+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">Соседи: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">Перейти к объяснению →</a></div>';}).join('');}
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

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='Не удалось загрузить эксперимент.';if(window.console)console.warn(k,e);}}});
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
