/* ===================== 실전 연습장 ===================== */
function practice(){tpl();var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'assemble');
  assemble();mixer();workshop();desk();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
/* 표정 조립대: 목표마다 판정 규칙 */
var ASM={serious:['진지함',function(v){return [['눈썹 안쪽 내림(−0.25 이하)',v.bIn<=-0.25],['미간 주름 없음(0.45 미만)',v.bGap<0.45],['입꼬리 살짝 내림(−0.5~0)',v.mC<=0&&v.mC>=-0.5&&v.mO<0.15],['기호 없음',v.lines===0&&v.sweat===0]];}],
 dokit:['철렁함',function(v){return [['눈썹 올림(0.5 이상)',v.bIn>=0.5],['크게 뜬 눈(1.1 이상)',v.open>=1.1],['입 벌림·입꼬리 0 이상',v.mO>=0.2&&v.mC>=0],['홍조 빗금 3줄 이상',v.lines>=3]];}],
 dodge:['얼버무림',function(v){return [['시선이 위로 도망(−0.5 이하)',v.gy<=-0.5],['입꼬리 올림(0.2 이상)',v.mC>=0.2],['입 벌림(0.1 이상)',v.mO>=0.1],['땀 1개 이상',v.sweat>=1]];}],
 sleepy:['졸음',function(v){return [['위 눈꺼풀 내림(0.45 이하)',v.open<=0.45],['눈썹이 처짐(바깥쪽 0 이하)',v.bOut<=0],['입은 웃지 않음(−0.3~0.2)',v.mC<=0.2&&v.mC>=-0.3],['홍조·땀 없음',v.lines===0&&v.sweat===0]];}]};
function assemble(){var S=document.getElementById('assemble');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value;var v={};['bIn','bOut','bGap','open','gy','mC','mO','lines','sweat'].forEach(function(n){v[n]=+q(n).value;});var it=ASM[tk][1](v);var all=it.every(function(x){return x[1];});if(all&&touched)hit[tk]=1;
    board(S.querySelector('.board'),it.map(function(x){return [x[0],x[1]?'맞음':'아직',x[1]];}));
    var s=sv(S,'.g1',430,320,'내 얼굴');face(s,215,140,86,{bIn:v.bIn,bOut:v.bOut,bGap:v.bGap,open:v.open,gy:v.gy,mC:v.mC,mO:v.mO,lines:v.lines,blush:v.lines?0.2+0.08*v.lines:0,sweat:v.sweat},{mark:'moa'});lab(s,215,312,'내 얼굴');
    var s2=sv(S,'.g2',360,320,'목표 견본');face(s2,180,140,80,NAMED[tk][1],{mark:'moa'});lab(s2,180,312,'목표: '+ASM[tk][0]+(hit[tk]?' ✓':''));
    var M=[!!hit.serious,!!hit.dokit,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','박사','목표: '+ASM[tk][0]+'. 맞은 항목 '+it.filter(function(x){return x[1];}).length+' / 4.'],['moa','e10','모아',all?'평가단이 '+ASM[tk][0]+'(으)로 읽었어요!':'아직 맞지 않은 부품이 있어요. 위 판에서 빨간 줄을 보세요.'],['fruitfly','e09','초파리',tk==='serious'?'진지함은 미간을 비우는 게 열쇠야.':tk==='dokit'?'철렁함은 놀람에 홍조를 더해.':tk==='dodge'?'얼버무림은 시선이 도망가고 땀이 나.':'졸음은 위 눈꺼풀만 내려와.']]);}
  wire(S,upd);upd();}
/* 감정 믹서 */
var MIX={dokit:['철렁함','surprise','joy',0.5],longing:['애틋함','sad','joy',0.6],panic:['당황','surprise','fear',0.5],scorn:['깔봄','disgust','anger',0.5]};
function mixer(){var S=document.getElementById('mixer');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value,T=MIX[tk],a=q('a').value,b=q('b').value,w=+q('w').value;var wa=a===T[1]?w:(b===T[1]?1-w:null);var pair=(a===T[1]&&b===T[2])||(a===T[2]&&b===T[1]);var okW=pair&&wa!=null&&Math.abs(wa-T[3])<=0.15+1e-9;if(pair&&okW&&touched)hit[tk]=1;
    board(S.querySelector('.board'),[['감정 둘',EMO6[a][0]+' + '+EMO6[b][0],pair],['비율',EMO6[a][0]+' '+f2(w,2)+' : '+EMO6[b][0]+' '+f2(1-w,2),okW],['만든 표정',ASM[tk]?ASM[tk][0]:T[0],pair&&okW],['맞힌 표정',Object.keys(hit).length+' / 4',Object.keys(hit).length===4]]);
    var m=mixFace(a,b,w);var s=sv(S,'.g1',430,320,'섞은 얼굴');face(s,70,110,40,EMO6[a][1],{mark:'haru',body:false});lab(s,70,190,'A '+EMO6[a][0],{size:12});face(s,360,110,40,EMO6[b][1],{mark:'haru',body:false});lab(s,360,190,'B '+EMO6[b][0],{size:12});face(s,215,140,80,m,{mark:'haru'});lab(s,215,312,'섞은 얼굴');
    var s2=sv(S,'.g2',360,320,'목표 견본');face(s2,180,140,80,NAMED[tk][1],{mark:'haru'});lab(s2,180,312,'목표: '+T[0]+(hit[tk]?' ✓':''));
    var M=[!!hit.dokit,!!hit.panic,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','박사','섞은 값 = 비율 × A + (1 − 비율) × B. 눈썹 안쪽 '+num(m.bIn)+', 입꼬리 '+num(m.mC)+'.'],['haru','e10','하루',pair?(okW?'두 감정도 비율도 맞았어요!':'감정은 맞는데 비율을 조금 옮겨 봐요.'):'이 표정에 들어가는 감정 둘을 다시 골라 봐요.'],['fruitfly','e09','초파리','힌트: '+T[0]+'은 이웃한 두 감정의 조합이야(목차 표정 지도).']]);}
  wire(S,upd);upd();}
/* 표정 문장 공방 */
function workshop(){var S=document.getElementById('workshop');if(!S)return;var touched=false;var box=S.querySelector('.ow');
  var SEL={emo:[['','(고르기)'],['shy','쑥스러움'],['serious','진지함'],['dokit','철렁함'],['confident','자신감']],brow:[['','(고르기)'],['worried','八자(안쪽 올림)'],['low','안쪽 내림, 미간 주름 없음'],['up','모두 올림'],['furrow','미간 주름']],eye:[['','(고르기)'],['away','시선 피함'],['front','정면 응시'],['wide','크게 뜸·하이라이트 2개'],['half','덜 웃는 눈']],mouth:[['','(고르기)'],['wave','물결 입'],['down','다물고 살짝 내림'],['small','작게 벌림'],['grin','이가 보이는 웃음']],mark:[['','(고르기)'],['b2','홍조 빗금 2~3줄'],['b4','홍조 빗금 4줄'],['none','기호 없음'],['sweat','땀 한 방울']],k:[['','(고르기)'],['slight','약하게'],['clear','분명하게'],['intense','강하게']],who:[['','(고르기)'],['moa','모아(고정값 + 기준 시트)'],['name','이름만']],frame:[['','(고르기)'],['bust','가슴 위, 흰 배경'],['none','(적지 않음)']]};
  box.innerHTML=XK.map(function(k){return '<label>'+XN[k]+' <select name="'+k+'">'+SEL[k].map(function(o){return '<option value="'+o[0]+'">'+o[1]+'</option>';}).join('')+'</select></label>';}).join('');
  var job=S.querySelector('[name=job]');var hitS=false,hitY=false;
  function get(){var o={};XK.forEach(function(k){o[k]=S.querySelector('[name='+k+']').value;});return o;}
  function upd(e){if(e)touched=true;var o=get(),r=exprPrompt(o);var add=job.value==='edit'?'\nInpaint ONLY the brows, eyes, mouth and cheeks; keep the hair, headband, ribbon, clothes and framing unchanged.':job.value==='sheet'?'\nMatch the intensity and framing of the other portraits in the expression sheet.':'';S.querySelector('.g1 pre').textContent=r.text+add;
    var need={key:o.who==='moa'&&o.frame==='bust',edit:o.who==='moa'&&!!o.emo,sheet:o.who==='moa'&&!!o.k&&o.frame==='bust'}[job.value];
    if(touched&&o.emo==='serious'&&o.brow==='low'&&o.eye==='front'&&o.mouth==='down')hitS=true;
    if(touched&&o.emo==='shy'&&o.brow==='worried'&&o.eye==='away'&&o.mark==='b2'&&o.mouth==='wave')hitY=true;
    board(S.querySelector('.board'),[['점검표',r.score+' / 8',r.score===8],['요청 상황 맞춤',need?'맞음':'부족',need],['충돌 경고',r.warn.length+'개',r.warn.length===0],['진지함·쑥스러움',(hitS?'진지 ✓ ':'진지 · ')+(hitY?'쑥스 ✓':'쑥스'),hitS&&hitY]]);
    var s=sv(S,'.g2',360,300,'문장대로 그린 견본');face(s,180,130,74,exprFace(o),{mark:o.who==='moa'?'moa':''});
    var M=[r.score===8&&r.warn.length===0,hitS,hitY];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','박사','요청 상황: '+job.options[job.selectedIndex].text+'. '+(need?'필요한 조각이 들어 있다.':'이 상황에 꼭 필요한 조각이 빠졌다(인물·고정값과 구도부터).')],['moa','e10','모아','점검표 '+r.score+' / 8'+(r.miss.length?', 빠진 것: '+r.miss.join(', '):'!')],['fruitfly','e09','초파리',r.warn.length?r.warn[0]:'충돌 없음. 조각이 서로 맞아.']]);}
  wire(S,upd);var cp=S.querySelector('.copy');if(cp)cp.addEventListener('click',function(){var t=S.querySelector('.g1 pre').textContent;if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){cp.textContent='복사했습니다';},function(){cp.textContent='직접 선택해 복사하세요';});});upd();}
/* 진단 데스크 */
var DESK_CA=['감정 낱말뿐(부품 없음)','눈까지 웃음','미간 주름','세기가 너무 셈','홍조 기호 빠짐','시선·땀 빠짐','고정값이 바뀜','땀이 짧은 방울'];
var DESK_SYM=['기쁨·슬픔·놀람·화 네 장이 모두 비슷한 부드러운 미소다','자신감을 요청했는데 눈까지 활짝 웃는 해맑은 얼굴이다','진지하게 듣는 얼굴이 질문한 사람에게 화난 것처럼 보인다','애틋한 배웅 장면인데 입을 크게 벌리고 엉엉 운다','칭찬을 들은 쑥스러운 얼굴인데 딴생각하는 것처럼 보인다','얼버무리는 박사가 정면을 보며 편안하게 웃고 있다','세 장 중 한 장은 리본이 반대쪽이고 한 장은 머리띠가 없다','더위에 지친 얼굴인데 무언가에 놀라 긴장한 것 같다'];
function desk(){var S=document.getElementById('desk');if(!S)return;var CA=DESK_CA,SYM=DESK_SYM;
  var cur=0,streak=0,seen={},wrong=0,right=0,touched=false;var r=rng(Date.now()%9999+1);
  function next(){cur=Math.floor(r()*8);S.querySelector('.sym').textContent='증상: '+SYM[cur];var o=S.querySelector('.deskopts');o.innerHTML='';
    var opts=[cur];while(opts.length<4){var k=Math.floor(r()*8);if(opts.indexOf(k)<0)opts.push(k);}opts.sort(function(){return r()-.5;});
    opts.forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=CA[k];b.addEventListener('click',function(){touched=true;if(k===cur){streak++;right++;seen[cur]=1;b.classList.add('ok');setTimeout(next,500);}else{streak=0;wrong++;b.classList.add('no');}upd();});o.appendChild(b);});}
  function upd(){var n=Object.keys(seen).length;board(S.querySelector('.board'),[['연속 정답',streak,streak>=3],['맞힌 종류',n+' / 8',n===8],['맞힘',right,right>0],['틀림',wrong,wrong===0]]);
    var M=[streak>=3,n===8,right>=5&&wrong===0];if(touched)missions(S.querySelector('.missions'),M,true);
    var s=sv(S,'.g2',360,200,'맞힌 실패 종류');CA.forEach(function(t,i){el('rect',{x:16+(i%4)*86,y:20+Math.floor(i/4)*90,width:78,height:70,rx:8,fill:seen[i]?'#e8f6ec':'#f2f4f7',stroke:seen[i]?C.green:'#d5dbe2'},s);ktxt(s,55+(i%4)*86,60+Math.floor(i/4)*90,'f'+(i+1)+(seen[i]?' ✓':''),{size:14,anchor:'middle',fill:C.ink});});
    var s1=sv(S,'.g1',430,240,'증상 얼굴');var FK=['neutral','joy','anger','sad','shy','trust','neutral','hot'];face(s1,215,110,72,ext(NAMED[FK[cur]][1],cur===4?{lines:0,blush:0}:cur===7?{sweat:1,sweatLen:0,open:1.2,steam:0}:{}),{mark:cur===5?'doctor':'moa',body:false});
    say(S.querySelector('.talk'),[['doctor','e10','박사','순서: 감정 → 부품 → 세기 → 기호 → 고정값.'],['sia','e10','시아','연속 '+streak+'개, 맞힌 종류 '+n+' / 8이에요.'],['x2','e09','평가단 X2',wrong?'틀린 건 8부 실패 카드에서 다시 보세요.':'아직 틀린 게 없어요!']]);}
  next();upd();}
/* 빈 표정 시트 (practice/sheet.html) */
var SHEET_TXT={neutral:['수평','보통, 정면','다묾','없음'],trust:['살짝 둥글게','아래 눈꺼풀 조금 올림','입꼬리 조금','없음'],joy:['조금 올림','웃는 눈','벌리고 입꼬리 올림','옅은 홍조'],shy:['八자','시선 피함','물결','빗금 2줄'],surprise:['높이 올림','크게 뜸','동그랗게 벌림','없음'],dokit:['올림','크게, 하이라이트 2','작게 벌림·입꼬리 올림','빗금 4줄·땀'],
  serious:['안쪽 내림, 미간 비움','정면 응시','다물고 살짝 내림','없음'],anger:['안쪽 내림 + 미간 주름','노려봄','이 드러냄','없음'],sad:['八자','반쯤, 아래','입꼬리 내림','(눈물)'],longing:['八자','젖은 눈','거의 다묾','빗금 2줄'],panic:['크게 올림','작은 검은자','벌림, 물결','땀 2'],sleepy:['처짐','위 눈꺼풀 내림','반쯤 벌림','없음']};
function tpl(){var T=document.getElementById('tpl');if(!T)return;var sheet=T.querySelector('.tsheet');var mode='blank';
  function render(){sheet.innerHTML='';SHEET12.forEach(function(k,i){var d=document.createElement('div');d.className='tcut';
      var svg=el('svg',{viewBox:'0 0 240 200',role:'img','aria-label':'표정 '+(i+1)+' 그림 자리'});el('rect',{x:0,y:0,width:240,height:200,fill:'#fff'},svg);
      if(mode==='sample')face(svg,120,95,52,NAMED[k][1],{mark:'moa',body:false});else{el('rect',{x:1,y:1,width:238,height:198,fill:'#fff',stroke:'#3a3f47','stroke-width':2},svg);el('ellipse',{cx:120,cy:100,rx:52,ry:62,fill:'none',stroke:'#d5dbe2','stroke-dasharray':'5 5','stroke-width':1.5},svg);ln(svg,68,104,172,104,{stroke:'#e3e8ee',w:1});ln(svg,120,38,120,162,{stroke:'#e3e8ee',w:1});ktxt(svg,8,18,'NO. '+(i+1),{size:12,fill:'#9aa5b1'});}
      d.appendChild(svg);var labs=['표정','눈썹','눈','입','기호'];var vals=mode==='sample'?[NAMED[k][0]].concat(SHEET_TXT[k]):['','','','',''];
      d.insertAdjacentHTML('beforeend',labs.map(function(l,j){return '<div class="trow'+(j?' small':'')+'"><b>'+l+'</b><span>'+vals[j]+'</span></div>';}).join(''));sheet.appendChild(d);});}
  T.querySelectorAll('[data-mode]').forEach(function(b){b.addEventListener('click',function(){mode=b.dataset.mode;T.querySelectorAll('[data-mode]').forEach(function(x){x.classList.toggle('on',x===b);});
    var f=T.querySelector('.thead');f.querySelectorAll('[data-sample]').forEach(function(x){x.textContent=mode==='sample'?x.dataset.sample:'';});render();});});
  var pr=T.querySelector('[data-print]');if(pr)pr.addEventListener('click',function(){window.print();});render();}
/* 프롬프트 복사 버튼 */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.promptbox .copy');if(!b||b.closest('#workshop'))return;var pre=b.parentNode.querySelector('pre');if(!pre)return;var t=pre.textContent;
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){b.textContent='복사했습니다';},function(){b.textContent='직접 선택해 복사하세요';});else b.textContent='직접 선택해 복사하세요';});
