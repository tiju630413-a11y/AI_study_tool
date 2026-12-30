# 活用例の画面のスモークテスト：python3 tools/smoke_examples.py 390
import asyncio, sys, json, os
URL = os.environ.get('URL', 'http://127.0.0.1:8770/index.html')
OUTD = os.environ.get('SHOTS', '/tmp/exshots'); os.makedirs(OUTD, exist_ok=True)
from playwright.async_api import async_playwright
W=int(sys.argv[1])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':W,'height':800},device_scale_factor=2)
        errs=[]
        pg.on('pageerror', lambda e: errs.append('pageerror '+str(e)))
        pg.on('console', lambda m: errs.append('console '+m.text) if m.type=='error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(1200)
        async def shot(n, sel=None):
            if sel:
                el=await pg.query_selector(sel); await el.screenshot(path=f'{OUTD}/{W}_{n}.png')
            else: await pg.screenshot(path=f'{OUTD}/{W}_{n}.png')
        async def ovf():
            return await pg.evaluate("""(()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('#v *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+1&&!e.closest('.hs,.seg,.chips.hs,.out,pre'))bad.push(e.tagName+'.'+e.className+':'+Math.round(r.right))});return bad.slice(0,5)})()""")
        bad={}
        # home box
        box=await pg.query_selector('xpath=//b[contains(.,"SNS・記事の活用例")]/ancestor::div[contains(@class,"box")]')
        await box.screenshot(path=f'{OUTD}/{W}_home.png')
        await pg.click('[data-go="prompt:uses"]'); await pg.wait_for_timeout(500)
        bad['list']=await ovf(); await shot('list')
        n=await pg.evaluate("document.querySelectorAll('[data-xu]').length"); print('rows',n)
        await pg.click('[data-xfu="learn"]'); await pg.wait_for_timeout(200)
        print('learn rows', await pg.evaluate("document.querySelectorAll('#v .box [data-xu]').length"))
        await pg.click('[data-xfk="rubric"]'); await pg.wait_for_timeout(200)
        print('learn+rubric rows', await pg.evaluate("document.querySelectorAll('#v .box [data-xu]').length"))
        await pg.click('[data-xfu="all"]'); await pg.click('[data-xfk="all"]'); await pg.wait_for_timeout(200)
        # every detail
        ids=await pg.evaluate("[...document.querySelectorAll('#v .box [data-xu]')].map(e=>e.dataset.xu)")
        for i,id in enumerate(ids):
            await pg.evaluate("id=>{V.xu=id;render()}", id); await pg.wait_for_timeout(120)
            o=await ovf()
            if o: bad['d'+str(i)]=o
        await pg.evaluate("id=>{V.xu=null;render()}", None)
        await pg.click(f'[data-xu="{ids[5]}"]'); await pg.wait_for_timeout(300)
        await shot('detail_top')
        await pg.evaluate("document.querySelector('#app').scrollTop=99999"); await pg.wait_for_timeout(200); await shot('detail_bottom')
        await pg.click(f'[data-xr="{ids[5]}|ok"]'); await pg.wait_for_timeout(200)
        await pg.fill(f'[data-xnote="{ids[5]}"]', '研修の記述式で試した'); await pg.wait_for_timeout(100)
        await pg.click('[data-xcopy]'); await pg.wait_for_timeout(100)
        await pg.click('[data-xsave]'); await pg.wait_for_timeout(100)
        print('xr', await pg.evaluate("JSON.stringify(ST.xr)"), 'saved', await pg.evaluate("ST.saved.length"))
        print('adapt', (await pg.evaluate(f"adaptPrompt(xget('{ids[5]}'))"))[:80].replace('\n',' / '))
        await pg.click('[data-xunav]'); await pg.wait_for_timeout(200); print('nav ->', await pg.evaluate("V.xu"))
        await pg.click('[data-back="1"]'); await pg.wait_for_timeout(300); print('back ->', await pg.evaluate("[V.tab,V.pt,V.xu]"))
        await pg.click('[data-xs="new"]'); await pg.wait_for_timeout(300); bad['new']=await ovf(); await shot('new')
        await pg.click('[data-xfs="bsky"]'); await pg.wait_for_timeout(200); await shot('new_bsky')
        await pg.click('[data-xs="rec"]'); await pg.wait_for_timeout(300); bad['rec']=await ovf(); await shot('rec')
        await pg.click('[data-xrcopy]'); await pg.wait_for_timeout(100)
        # kata chip in detail
        await pg.click('[data-xs="cur"]'); await pg.click(f'[data-xu="{ids[0]}"]'); await pg.wait_for_timeout(200)
        await pg.click('[data-xfk2]'); await pg.wait_for_timeout(200); print('xfk2 ->', await pg.evaluate("[V.xfk,V.xu]"))
        # search
        await pg.click('#nav [data-tab="home"]'); await pg.wait_for_timeout(200)
        await pg.fill('#hq','議事録'); await pg.wait_for_timeout(300)
        print('search xs', await pg.evaluate("[...document.querySelectorAll('#v h4')].map(h=>h.textContent)"))
        await pg.fill('#hq',''); await pg.wait_for_timeout(200)
        # home after
        await pg.click('#nav [data-tab="home"]'); await pg.wait_for_timeout(200)
        await pg.click('#v .box [data-xu]'); await pg.wait_for_timeout(200); print('home open', await pg.evaluate("[V.tab,V.pt,!!V.xu]"))
        # dark
        await pg.evaluate("document.documentElement.setAttribute('data-theme','dark');render()"); await pg.wait_for_timeout(200); await shot('detail_dark')
        # empty / failure states
        await pg.evaluate("EXS.cur=[];EXS.state='ok';V.xu=null;V.xs='cur';render()"); await pg.wait_for_timeout(100); await shot('empty')
        await pg.evaluate("EXS.state='ng';render()"); await pg.wait_for_timeout(100)
        print('ng text', (await pg.evaluate("document.querySelector('#v .warn')?.textContent||''"))[:30])
        print('bad', {k:v for k,v in bad.items() if v})
        print('errors', errs)
        await b.close()
asyncio.run(main())
