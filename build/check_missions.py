# 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요). 직접 조작하기 전에는 미션이 판정되지 않아야 하고, 조작하면 판정돼야 한다.
import asyncio
from playwright.async_api import async_playwright
async def setr(page,sc,name,v):
    await page.evaluate("([sc,n,v])=>{const e=document.querySelector('#'+sc+' [name=\"'+n+'\"]');if(e.type==='checkbox'){e.checked=v;}else e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}",[sc,name,v])
async def done(page,sc): return await page.evaluate("sc=>[...document.querySelectorAll('#'+sc+' .missions li')].map(l=>l.classList.contains('done'))",sc)
TARGETS={'serious':dict(bIn=-0.45,bOut=0.2,bGap=0,open=0.95,gy=0,mC=-0.2,mO=0,lines=0,sweat=0),
 'dokit':dict(bIn=0.8,bOut=0.6,bGap=0,open=1.2,gy=0,mC=0.2,mO=0.35,lines=4,sweat=1),
 'dodge':dict(bIn=0.5,bOut=0.4,bGap=0,open=0.9,gy=-0.8,mC=0.45,mO=0.3,lines=0,sweat=2),
 'sleepy':dict(bIn=0.1,bOut=-0.25,bGap=0,open=0.25,gy=0,mC=0,mO=0.1,lines=0,sweat=0)}
async def main():
    ok=True
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        page=await b.new_page();await page.route('**/fonts.g*/**',lambda r: r.abort())
        errs=[];page.on("pageerror",lambda e: errs.append(str(e)))
        await page.goto("http://localhost:8765/practice/index.html#assemble");await page.wait_for_timeout(800)
        r0=await done(page,'assemble');print('assemble before',r0);ok&=not any(r0)
        for t,vals in TARGETS.items():
            await setr(page,'assemble','target',t)
            for n,v in vals.items(): await setr(page,'assemble',n,v)
        r=await done(page,'assemble');print('assemble after',r);ok&=all(r)
        await page.click('.tabs button[data-t=mixer]')
        r0=await done(page,'mixer');print('mixer before',r0);ok&=not any(r0)
        for t,a,bb,w in [('dokit','surprise','joy',0.5),('longing','sad','joy',0.6),('panic','surprise','fear',0.5),('scorn','disgust','anger',0.5)]:
            await setr(page,'mixer','target',t);await setr(page,'mixer','a',a);await setr(page,'mixer','b',bb);await setr(page,'mixer','w',w)
        r=await done(page,'mixer');print('mixer after',r);ok&=all(r)
        await page.click('.tabs button[data-t=workshop]')
        r0=await done(page,'workshop');print('workshop before',r0);ok&=not any(r0)
        for vals in (dict(emo='serious',brow='low',eye='front',mouth='down',mark='none',k='clear',who='moa',frame='bust'),dict(emo='shy',brow='worried',eye='away',mouth='wave',mark='b2',k='clear',who='moa',frame='bust')):
            for n,v in vals.items(): await setr(page,'workshop',n,v)
        r=await done(page,'workshop');print('workshop after',r);ok&=all(r)
        await page.click('.tabs button[data-t=desk]')
        SYM=['네 장이 모두','눈까지 활짝','화난 것처럼','엉엉 운다','딴생각하는','편안하게 웃고','리본이 반대쪽','놀라 긴장한']
        CA=['감정 낱말뿐(부품 없음)','눈까지 웃음','미간 주름','세기가 너무 셈','홍조 기호 빠짐','시선·땀 빠짐','고정값이 바뀜','땀이 짧은 방울']
        r0=await done(page,'desk');print('desk before',r0);ok&=not any(r0)
        for _ in range(60):
            sym=await page.text_content('#desk .sym');k=[i for i,s in enumerate(SYM) if s in sym][0]
            await page.click(f"#desk .deskopts button:text-is('{CA[k]}')");await page.wait_for_timeout(560)
        r=await done(page,'desk');print('desk after',r);ok&=all(r)
        await page.goto("http://localhost:8765/practice/sheet.html");await page.wait_for_timeout(600)
        await page.click('[data-mode=sample]');await page.wait_for_timeout(200)
        t=await page.text_content('.tsheet');good='미간 비움' in t and '쑥스러움' in t;print('sheet sample',good);ok&=good
        print('errors',errs);ok&=not errs
        await b.close()
    print('미션 점검 통과' if ok else '미션 점검 실패')
asyncio.run(main())
