# 画像のプロンプト（細かい項目・固定・4案・設定コード・履歴）のスモークテスト：python3 tools/smoke_image.py 390
import asyncio, sys, os
from playwright.async_api import async_playwright
URL = os.environ.get('URL', 'http://127.0.0.1:8770/index.html')
OUTD = os.environ.get('SHOTS', '/tmp/imshots'); os.makedirs(OUTD, exist_ok=True)
W = int(sys.argv[1])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': W, 'height': 800}, device_scale_factor=2)
        errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
        pg.on('console', lambda m: errs.append('console ' + m.text) if m.type == 'error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(1000)
        ovf = "(()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('#v *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+1&&!e.closest('.hs,.seg,.out,pre,.chips.hs,.vt,.pst,.ipv'))bad.push(e.tagName+'.'+e.className+':'+Math.round(r.right))});return bad.slice(0,5)})()"
        bad = {}
        async def shot(n): await pg.screenshot(path=f'{OUTD}/{W}_{n}.png')
        await pg.click('[data-go="prompt:image"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-imtxt]'); await pg.wait_for_timeout(200)
        print('txt mode', await pg.evaluate("IM.txt"), 'thumbs', await pg.evaluate("document.querySelectorAll('#istep .vt').length"))
        bad['use'] = await pg.evaluate(ovf); await shot('use_txt')
        await pg.click('[data-im="shoot:sp_id"]'); await pg.wait_for_timeout(100)
        # 各段をまわる
        steps = await pg.evaluate("imSteps().map(s=>s[0])"); print('steps', steps)
        sel = {'who': ['eye:ey_almond', 'brow:br_nat', 'eyecol:ec_dbr'], 'hair': ['bang:bg_side'], 'look': ['makeup:mk_nat', 'skin:sk_pore'], 'act': ['inten:in_low', 'wear:w_suit' , 'wcol:wc_nv', 'wpat:wp_stripe', 'acc:ac_badge'], 'place': ['season:se_spr'], 'cam': ['pos:ps_top'], 'fin': ['mat:mt_wood', 'sheet:sh_turn']}
        for st in steps:
            await pg.evaluate(f"(()=>{{IM.step='{st}';render(true)}})()"); await pg.wait_for_timeout(120)
            for k in sel.get(st, []):
                el = await pg.query_selector(f'[data-im="{k}"]')
                if el: await el.click(); await pg.wait_for_timeout(60)
                else: print('missing', k)
            o = await pg.evaluate(ovf)
            if o: bad[st] = o
            await shot('step_' + st)
        await pg.fill('[data-imf="ldir"]', '左前からのやわらかい光') if await pg.query_selector('[data-imf="ldir"]') else None
        await pg.evaluate("(()=>{IM.step='place';render(true)})()"); await pg.wait_for_timeout(100)
        await pg.fill('[data-imf="ldir"]', '左前からのやわらかい光'); await pg.wait_for_timeout(100)
        for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
            t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()")
            keys = {'gem': ['プロフィール用', '切れ長', '横に流した前髪', 'ナチュラルなメイク', '紺', 'ストライプ', '名札', '春', '上に文字', '木の質感', '設定画', '左前から'],
                    'gemen': ['profile photo', 'almond', 'side-swept', 'natural makeup', 'navy', 'striped', 'ID badge', 'spring', 'top for text', 'wood', 'turnaround', '左前から'],
                    'head': ['撮影の種類', '目：', '前髪', 'メイク', '紺', '身につけるもの', '春', '上に文字', '素材', '設定画', '左前から'],
                    'sd': ['profile photo', 'narrow eyes', 'side-swept', 'natural makeup', 'navy clothes', 'striped', 'id badge', 'spring', 'copy space', 'wood', 'turnaround'],
                    'mj': ['profile photo', 'almond', 'navy', 'spring', 'wood']}[m]
            miss = [k for k in keys if k not in t]
            print(m, 'len', len(t), 'missing', miss)
        await pg.evaluate("IM.mode='gem'")
        # 固定と全部おまかせ
        await pg.evaluate("(()=>{IM.step='who';render(true)})()"); await pg.wait_for_timeout(100)
        await pg.click('[data-imlock="eye"]'); await pg.wait_for_timeout(100)
        await pg.click('[data-imrandall]'); await pg.wait_for_timeout(200)
        print('locked eye kept', await pg.evaluate("IM.s.eye"), 'lock', await pg.evaluate("JSON.stringify(IM.lock)"))
        # できあがり：4案・コード・履歴
        await pg.evaluate("(()=>{IM.step='out';render(true)})()"); await pg.wait_for_timeout(150)
        await pg.click('[data-imvar]'); await pg.wait_for_timeout(200)
        print('variants', await pg.evaluate("IMV.length"), 'eye in all', await pg.evaluate("IMV.every(v=>v.eye===IM.s.eye)"))
        await pg.click('details:has([data-imvcopy="0"]) summary'); await pg.wait_for_timeout(100)
        await pg.click('[data-imvcopy="0"]'); await pg.wait_for_timeout(100)
        await pg.click('details:has([data-imvuse="1"]) summary'); await pg.wait_for_timeout(100)
        await shot('variants')
        await pg.click('[data-imvuse="1"]'); await pg.wait_for_timeout(150)
        code = await pg.evaluate("imCode()"); print('code', code[:20], len(code))
        before = await pg.evaluate("buildImage()")
        await pg.evaluate("(()=>{IM.s={};render(true)})()"); await pg.wait_for_timeout(100)
        await pg.click('details:has(#imcodein) summary'); await pg.wait_for_timeout(100)
        await pg.fill('#imcodein', code); await pg.click('[data-imcodeload]'); await pg.wait_for_timeout(200)
        print('code roundtrip', (await pg.evaluate("buildImage()")) == before)
        await pg.click('[data-copy="image"] >> nth=0'); await pg.wait_for_timeout(100)
        print('hist', await pg.evaluate("ST.imh.length"))
        await pg.click('details:has([data-imhcopy]) summary'); await pg.wait_for_timeout(100)
        await pg.click('details:has(ul.srcl) summary >> nth=0'); await pg.wait_for_timeout(100)
        bad['out'] = await pg.evaluate(ovf); await shot('out')
        await pg.evaluate("document.querySelector('#app').scrollTop=99999"); await pg.wait_for_timeout(100); await shot('out_bottom')
        bad_code = await pg.evaluate("imLoadCode('AIP1.@@@')"); print('bad code rejected', bad_code is False)
        # 絵に戻す
        await pg.evaluate("(()=>{IM.step='who';render(true)})()"); await pg.click('[data-imtxt]'); await pg.wait_for_timeout(200)
        print('pic mode thumbs', await pg.evaluate("document.querySelectorAll('#istep .vt').length"), 'txt groups chips', await pg.evaluate("document.querySelectorAll('#istep .imgsel .chips').length"))
        bad['who_pic'] = await pg.evaluate(ovf); await shot('who_pic')
        # 人以外
        await pg.evaluate("(()=>{IM.s.subj='u_food';IM.step='use';render(true)})()"); await pg.wait_for_timeout(100)
        print('food steps', await pg.evaluate("imSteps().map(s=>s[0]).join(',')"))
        print('bad', {k: v for k, v in bad.items() if v})
        print('errors', errs)
        await b.close()
asyncio.run(main())
