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
        # 候補：全部見られるか・絞り込み・並べ替え・検索
        await pg.evaluate("document.documentElement.removeAttribute('data-theme');EXS.state='init';loadEx()"); await pg.wait_for_timeout(800)
        await pg.evaluate("V.back=[];V.tab='prompt';V.pt='uses';V.xu=null;V.xs='new';V.xfs='all';V.xfc='all';V.xfu='all';V.xfk='all';V.xq='';V.xn=40;render()"); await pg.wait_for_timeout(200)
        tot=await pg.evaluate("EXS.cands.filter(x=>!EXS.skip.has(x.id)).length")
        shown=await pg.evaluate("document.querySelectorAll('.xnew').length"); print('cands', tot, 'shown', shown)
        clicks=0
        while await pg.query_selector('[data-xmore]'):
            await pg.click('[data-xmore]'); await pg.wait_for_timeout(60); clicks+=1
            if clicks>40: break
        print('after more', await pg.evaluate("document.querySelectorAll('.xnew').length"), 'clicks', clicks)
        await shot('new_all_bottom')
        await pg.evaluate("V.xn=40;render()")
        await pg.click('[data-xfc="media"]'); await pg.wait_for_timeout(150)
        print('media', await pg.evaluate("document.querySelector('#v p.mut[style*=\"margin:10px 0 0\"]')?.textContent"))
        await shot('new_media')
        await pg.click('[data-xfc="biz"]'); await pg.wait_for_timeout(150)
        print('biz', await pg.evaluate("document.querySelector('#v p.mut[style*=\"margin:10px 0 0\"]')?.textContent"))
        await pg.click('[data-xsort="pop"]'); await pg.wait_for_timeout(150)
        await pg.click('[data-xsk]'); await pg.wait_for_timeout(150)
        print('skip tags', await pg.evaluate("document.querySelectorAll('.tag.skip').length"))
        await pg.click('[data-xfc="all"]'); await pg.wait_for_timeout(100)
        await pg.fill('#xq','議事録'); await pg.wait_for_timeout(250)
        print('xq new', await pg.evaluate("document.querySelectorAll('.xnew').length"), 'focus', await pg.evaluate("document.activeElement.id"))
        bad['new2']=await ovf()
        await pg.click('[data-xs="cur"]'); await pg.wait_for_timeout(200)
        print('xq cur', await pg.evaluate("document.querySelectorAll('#v .box [data-xu]').length"))
        await pg.fill('#xq',''); await pg.wait_for_timeout(200)
        # ひな形に書きこむ
        mid=await pg.evaluate("EXS.cur.find(x=>x.use.includes('media')).id")
        await pg.evaluate("id=>{V.xu=id;render()}", mid); await pg.wait_for_timeout(200)
        await pg.click('details.xfill summary'); await pg.wait_for_timeout(100)
        await pg.fill('#xph0','テスト入力'); await pg.wait_for_timeout(100)
        print('filled', 'テスト入力' in (await pg.evaluate("document.querySelector('#xfill').textContent")), 'stored', await pg.evaluate("JSON.stringify(ST.xv).length>10"))
        await pg.click('[data-xshare]'); await pg.wait_for_timeout(100)
        await pg.click('[data-xb]'); await pg.wait_for_timeout(100)
        bad['fill']=await ovf(); await shot('fill')
        await pg.evaluate("document.querySelector('#app').scrollTop=0"); await shot('fill_top')
        await pg.click('[data-back="1"]'); await pg.wait_for_timeout(150)
        await pg.click('[data-xs="rec"]'); await pg.wait_for_timeout(150)
        print('rec h3', await pg.evaluate("[...document.querySelectorAll('#v h3')].map(h=>h.textContent)"))
        await shot('rec2')
        # 文字の大きさ
        await pg.click('#fzb'); await pg.wait_for_timeout(100); z1=await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--z')")
        await pg.click('#fzb'); await pg.wait_for_timeout(100); z2=await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--z')")
        bad['bigfont']=await ovf(); await shot('bigfont')
        await pg.click('#fzb'); await pg.wait_for_timeout(100); z3=await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--z')")
        print('fz', z1, z2, z3)
        await pg.evaluate("document.querySelector('#top').scrollIntoView()"); await pg.screenshot(path=f'{OUTD}/{W}_header.png', clip={'x':0,'y':0,'width':W,'height':60})
        print('bad', {k:v for k,v in bad.items() if v})
        print('errors', errs)
        await b.close()
asyncio.run(main())
