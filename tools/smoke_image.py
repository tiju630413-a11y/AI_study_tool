# 画像・動画のプロンプト（文字だけで選ぶ）のスモークテスト：python3 tools/smoke_image.py 390
# 種類ごとに全部の段を開いて選び、5つの出力の形を組み立てて、おかしな文がないか・はみ出しがないかを見る。
import asyncio, sys, os, json, re
from playwright.async_api import async_playwright
URL = os.environ.get('URL', 'http://127.0.0.1:8770/index.html')
OUTD = os.environ.get('SHOTS', '/tmp/imshots'); os.makedirs(OUTD, exist_ok=True)
W = int(sys.argv[1])
BADPAT = re.compile(r'undefined|null|NaN|\[object|（）|、。|。、|が、。|、、|。。|\(\)|  +[a-z]|^\s*,|, ,|\.\.(?!\.)')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': W, 'height': 800}, device_scale_factor=2)
        errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
        pg.on('console', lambda m: errs.append('console ' + m.text) if m.type == 'error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(1000)
        ovf = "(()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('#v *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+1&&!e.closest('.hs,.seg,.out,pre,.chips.hs'))bad.push(e.tagName+'.'+e.className+':'+Math.round(r.right))});return bad.slice(0,5)})()"
        bad, odd, outs = {}, [], {}
        def chk(name, t):
            for line in t.split('\n'):
                m = BADPAT.search(line)
                if m: odd.append((name, m.group(0), line[:160]))
        async def shot(n): await pg.screenshot(path=f'{OUTD}/{W}_{n}.png')
        await pg.click('[data-go="prompt:image"]'); await pg.wait_for_timeout(300)
        print('svg in image view', await pg.evaluate("document.querySelectorAll('#v svg, #v .art').length"))
        await shot('img_top')
        kinds = await pg.evaluate("D.img[0].opts.map(o=>o[0])")
        for kd in kinds:
            await pg.click(f'[data-imkind="{kd}"]'); await pg.wait_for_timeout(150)
            steps = await pg.evaluate("imSteps().map(s=>s[0])")
            for st in steps:
                await pg.evaluate(f"(()=>{{IM.step='{st}';render(true)}})()"); await pg.wait_for_timeout(60)
                # 各項目の最初の選択肢（2つめもあれば）を押す
                gs = await pg.evaluate("[...document.querySelectorAll('#istep .imgsel')].map(e=>e.dataset.g).filter(Boolean)")
                for g in gs:
                    btns = await pg.query_selector_all(f'#istep .imgsel[data-g="{g}"] [data-im]:not([aria-disabled="true"])')
                    if btns:
                        await btns[min(1, len(btns) - 1)].click(); await pg.wait_for_timeout(25)
                    inp = await pg.query_selector(f'#istep .imgsel[data-g="{g}"] input[data-imf]')
                    if inp: await inp.fill({'what': 'テスト', 'text': '研修 2027', 'extra': '窓の外に桜', 'lnote': '顔の左に影', 'act': '新人を案内している'}.get(g, 'テスト')); await pg.wait_for_timeout(25)
                o = await pg.evaluate(ovf)
                if o: bad[kd + ':' + st] = o
                if kd in ('kf', 'ka', 'kv'): await shot(f'{kd}_{st}')
            for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
                t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()")
                outs[f'{kd}:{m}'] = t; chk(f'{kd}:{m}', t)
            n = await pg.evaluate("imCount()"); print(kd, 'steps', len(steps), 'count', n)
            await pg.evaluate("(()=>{IM.s={kind:IM.s.kind};IM.f={};saveIM();render(true)})()")
        # 女性・男性で選択肢が分かれる
        await pg.click('[data-imkind="km"]'); await pg.evaluate("(()=>{IM.step='wear';render(true)})()"); await pg.wait_for_timeout(100)
        print('male: blouse', await pg.evaluate("!!document.querySelector('[data-im=\"top:tp_blouse\"]')"), 'dress', await pg.evaluate("!!document.querySelector('[data-g=\"dress\"]')"), 'skirt', await pg.evaluate("!!document.querySelector('[data-im=\"bottom:bt_tight\"]')"))
        await pg.evaluate("(()=>{IM.step='hair';render(true)})()")
        print('male: twoblock', await pg.evaluate("!!document.querySelector('[data-im=\"hstyle:hs_two\"]')"), 'ponytail', await pg.evaluate("!!document.querySelector('[data-im=\"harr:ha_pony\"]')"))
        await pg.click('[data-imkind="kf"]'); await pg.evaluate("(()=>{IM.step='hair';render(true)})()"); await pg.wait_for_timeout(100)
        print('female: twoblock', await pg.evaluate("!!document.querySelector('[data-im=\"hstyle:hs_two\"]')"), 'ponytail', await pg.evaluate("!!document.querySelector('[data-im=\"harr:ha_pony\"]')"))
        await pg.click('[data-imkind="ka"]'); await pg.evaluate("(()=>{IM.step='ani';render(true)})()"); await pg.wait_for_timeout(100)
        print('dog breed before', await pg.evaluate("!!document.querySelector('[data-g=\"dogb\"]')")); await pg.click('[data-im="ani:an_dog"]'); await pg.wait_for_timeout(100)
        print('dog breed after', await pg.evaluate("!!document.querySelector('[data-g=\"dogb\"]')"))
        # おまかせセット
        pres = await pg.evaluate("D.presets.map(p=>p.id)")
        print('image preset cats', await pg.evaluate("(()=>{IM.step='use';IM.md='new';render(true);return [...document.querySelectorAll('[data-imprc]')].map(b=>b.textContent).join(' ')})()"))
        for pid in pres:
            await pg.evaluate(f"(()=>{{const p=D.presets.find(x=>x.id==='{pid}');IM.prc=p.c;PREXP['i'+p.c]=true;IM.step='use';IM.md='new';render(true)}})()"); await pg.wait_for_timeout(40)
            await pg.click(f'[data-impre="{pid}"]'); await pg.wait_for_timeout(60)
            hid = await pg.evaluate("Object.keys(IM.s).filter(k=>k!=='kind'&&!gShown(IG(k)))")
            if hid: odd.append((pid, 'hidden', str(hid)))
            for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
                t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()"); chk(f'{pid}:{m}', t); outs[f'{pid}:{m}'] = t
        await pg.evaluate("(()=>{IM.mode='gem';IM.step='use';IM.prc='season';render(true)})()"); await shot('presets')
        await pg.evaluate("(()=>{IM.step='out';render(true)})()"); await shot('preset_out')
        print('div labels', await pg.evaluate("(()=>{IM.s={kind:'kf'};IM.step='use';render(true);return document.querySelectorAll('#istep .cdiv').length})()"))
        # 女性・男性のタブ、セットの検索、選択肢の検索
        await pg.evaluate("(()=>{IM.step='use';IM.md='new';IM.prc='g_f';PREXP['ig_f']=true;PREXP['ig_m']=true;PREXP['ig_cos']=true;render(true)})()"); await pg.wait_for_timeout(100)
        nf = await pg.evaluate("document.querySelectorAll('#iprl [data-impre]').length"); kf = await pg.evaluate("D.presets.filter(p=>p.s.kind==='kf').length")
        await pg.click('[data-imprc="g_m"]'); await pg.wait_for_timeout(100)
        nm = await pg.evaluate("document.querySelectorAll('#iprl [data-impre]').length"); km = await pg.evaluate("D.presets.filter(p=>p.s.kind==='km').length")
        print('gender tabs', nf == kf, nm == km, nf, nm)
        await pg.fill('[data-prq="i"]', 'スーツ'); await pg.wait_for_timeout(100)
        print('preset search スーツ', await pg.evaluate("[...document.querySelectorAll('#iprl [data-impre]')].map(b=>b.textContent).join('／')"))
        await pg.fill('[data-prq="i"]', 'ねこ'); await pg.wait_for_timeout(100)
        print('preset search ねこ', await pg.evaluate("document.querySelectorAll('#iprl [data-impre]').length"))
        await shot('preset_search'); await pg.fill('[data-prq="i"]', '')
        await pg.click('[data-imkind="kf"]'); await pg.wait_for_timeout(100)
        await pg.fill('#imq', 'ぽにー'); await pg.wait_for_timeout(150)
        print('option search ぽにー', await pg.evaluate("[...document.querySelectorAll('#istep [data-im]')].map(b=>b.dataset.im).join(' ')"))
        await pg.click('#istep [data-im="harr:ha_pony"]'); await pg.wait_for_timeout(100)
        print('picked from search', await pg.evaluate("IM.s.harr"), 'still searching', await pg.evaluate("!!document.querySelector('[data-iqclr]')"), 'focus kept', await pg.evaluate("document.querySelector('#imq').value"))
        await pg.fill('#imq', '逆光'); await pg.wait_for_timeout(150); bad['osearch'] = await pg.evaluate(ovf); await shot('opt_search')
        await pg.click('[data-iqclr="1"]'); await pg.wait_for_timeout(100)
        print('search cleared', await pg.evaluate("!document.querySelector('[data-iqclr]') && document.querySelector('#imq').value===''"))
        # 水着・衣装（成人として上品に、の文が入る）、選んだもの、段の数、マイセット
        await pg.evaluate("(()=>{IM.md='new';IM.s={kind:'kf',wtheme:'wt_sw_one',bg:'b_pool'};IM.f={};render(true)})()")
        cares = {}
        for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
            t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()"); chk('care:' + m, t); cares[m] = bool(re.search('成人として|clearly adult|adult, tasteful', t))
        print('care in all modes', all(cares.values()), cares)
        print('chibi hidden with care', not await pg.evaluate("gOpts(IG('style')).some(o=>o[0]==='s_chibi')"), 'random never care', await pg.evaluate("(()=>{let n=0;for(let i=0;i<2000;i++){const S={kind:['kf','km','kp'][i%3]};randomStep(imAllGroups(),S,[]);if(CARE.has(S.wtheme))n++}return n})()") == 0)
        await pg.evaluate("(()=>{IM.mode='gem';IM.s={kind:'kf',hlen:'hl_l',harr:'ha_pony'};IM.f={what:'テスト'};IM.step='hair';render(true)})()"); await pg.wait_for_timeout(150)
        print('step badge', await pg.evaluate("document.querySelector('#ib_hair').textContent"))
        await pg.click('#iselb'); await pg.wait_for_timeout(120); await shot('selpanel'); bad['selpanel'] = await pg.evaluate(ovf)
        await pg.click('#isel [data-im="harr:ha_pony"]'); await pg.wait_for_timeout(120)
        print('sel remove', await pg.evaluate("IM.s.harr===undefined && document.querySelector('#ib_hair').textContent==='1'"))
        await pg.click('#iselb'); await pg.wait_for_timeout(100)
        await pg.evaluate("(()=>{IM.step='out';render(true)})()"); await pg.wait_for_timeout(150)
        await pg.fill('#imyname', 'スモークのセット'); await pg.click('[data-imysave="1"]'); await pg.wait_for_timeout(150)
        await pg.evaluate("(()=>{IM.s={kind:'km'};IM.step='use';IM.prc='my';render(true)})()"); await pg.wait_for_timeout(150)
        await shot('myset'); bad['myset'] = await pg.evaluate(ovf)
        await pg.click('#iprl [data-immy]'); await pg.wait_for_timeout(150)
        print('myset roundtrip', await pg.evaluate("IM.s.kind==='kf'&&IM.s.hlen==='hl_l'&&IM.f.what==='テスト'"))
        pg.once('dialog', lambda dlg: asyncio.ensure_future(dlg.accept()))
        await pg.evaluate("(()=>{IM.step='use';IM.prc='my';render(true)})()"); await pg.wait_for_timeout(120)
        await pg.click('#iprl [data-immydel]'); await pg.wait_for_timeout(250)
        print('myset deleted', await pg.evaluate("ST.myim.length===0"))
        # 人気のパーツのセット（顔立ち・髪型・ファッション）、さがすことば、コスチューム・水着のタブ
        r = await pg.evaluate("""(()=>{const out=[];D.partsets.forEach(p=>{const kd=p.g==='m'?'km':p.g==='f'?'kf':'kp';IM.md='new';IM.s={kind:kd};IM.f={};IM.step=p.step;PREXP['part:i:'+p.step]=true;render(true);
          const b=document.querySelector('[data-impset="'+p.id+'"]'); if(!b){out.push('nobtn '+p.id);return;} b.click(); if(!partOn(p))out.push('notapplied '+p.id); const c=imConflicts(); if(c.length)out.push('cf '+p.id);
          ['gem','gemen','sd','mj','head'].forEach(m=>{IM.mode=m;const t=buildImage();if(/undefined|null|NaN|（）|、。|。、|、、|。。/.test(t))out.push('bad '+p.id+' '+m)});});IM.mode='gem';return [D.partsets.length,out]})()""")
        print('partsets', r)
        r = await pg.evaluate("""(()=>{const out=[];let vs=0;PERX.forEach(p=>{IM.md='new';IM.s={kind:p.kind};IM.f={};IM.lock=[];IM.step='who';render(true);
          const b=document.querySelector('[data-imper="'+p.id+'"]');if(!b){out.push('no card '+p.id);return}b.click();
          if(!perOn(p,IM.s,false))out.push('not on '+p.id);if(PERK.some(k=>IG(k).rnd!==false&&!IM.lock.includes(k)))out.push('lock '+p.id);
          ['gem','gemen','sd','mj','head'].forEach(m=>{IM.mode=m;const t=buildImage();if(/undefined|null|NaN|（）|、。|。、|、、|。。/.test(t))out.push('bad '+p.id+' '+m);if(m==='gem'&&!t.includes(PER_JA))out.push('no per '+p.id)});IM.mode='gem';
          for(let i=0;i<15;i++){const w=perVary();if(!w){out.push('vary null '+p.id);break}vs++;if(!perOn(p,IM.s,false))out.push('vary changed '+p.id);if(arr(IM.s.wtheme).some(x=>CARE.has(x)))out.push('vary care '+p.id);const c=imConflicts(IM.s);if(c.length)out.push('vary conflict '+p.id+' '+c[0].slice(0,40))}});
          IM.per=null;IM.lock=[];return [PERX.length,vs,[...new Set(out)]]})()""")
        print('persons', r)
        await pg.evaluate("(()=>{IM.md='new';IM.s={kind:'kf'};IM.step='face';render(true)})()"); await pg.wait_for_timeout(120); await shot('partset_face'); bad['partset'] = await pg.evaluate(ovf)
        await pg.evaluate("(()=>{IM.s={kind:'kf'};IM.step='use';render(true)})()")
        hits = {}
        for q in ['バニーガール', 'チアガール', 'ビキニ', 'ナース']:
            await pg.fill('#imq', q); await pg.wait_for_timeout(120); hits[q] = await pg.evaluate("document.querySelectorAll('#istep [data-im]').length")
        await pg.fill('#imq', ''); print('alias search', hits)
        await pg.evaluate("(()=>{IM.prc='g_cos';render(true)})()"); print('cos tab', await pg.evaluate("document.querySelectorAll('#iprl [data-impre]').length"))
        # 文字の色と位置
        await pg.evaluate("(()=>{IM.s={kind:'kland',terrain:'tr_fuji',textcol:'tc_gold',textpos:'tp_top',font:'ft_brush'};IM.f={text:'謹賀新年'};IM.mode='gem';render(true)})()")
        print('text gem', await pg.evaluate("buildImage()"))
        print('text gemen', (await pg.evaluate("(()=>{IM.mode='gemen';return buildImage()})()"))[:300]); print('text sd', (await pg.evaluate("(()=>{IM.mode='sd';return buildImage()})()"))[:300]); print('text head', (await pg.evaluate("(()=>{IM.mode='head';return buildImage()})()"))[:300])
        # 添付画像をもとに作る
        await pg.evaluate("(()=>{IM.step='use';IM.prc='work';PREXP['iwork']=true;render(true)})()"); await pg.click('[data-impre="pr_kenshu"]'); await pg.click('[data-immd="ref"]'); await pg.wait_for_timeout(100)
        await pg.click('[data-imrimg="o"]'); await pg.click('[data-imrimg="ps"]'); await pg.wait_for_timeout(100)
        print('ref steps', await pg.evaluate("imSteps().map(s=>s[0])"), 'wear hidden', await pg.evaluate("!gShown(IG('wtheme'))"), 'face hidden', await pg.evaluate("!gShown(IG('eye'))"))
        bad['ref'] = await pg.evaluate(ovf); await shot('ref_top')
        for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
            t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()"); chk(f'ref:{m}', t); outs[f'ref:{m}'] = t
        print('ref gem has 2枚目', '2枚目' in outs['ref:gem'], 'mj --edit', '--edit' in outs['ref:mj'])
        # 直す・高画質に
        await pg.click('[data-immd="edit"]'); await pg.wait_for_timeout(100); await pg.click('[data-impart="背景"]'); await pg.fill('#ed_nw', '夕方の海辺'); await pg.click('[data-imkeep="顔立ち"]')
        for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
            t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()"); chk(f'edit:{m}', t); outs[f'edit:{m}'] = t
        bad['edit'] = await pg.evaluate(ovf); await shot('edit')
        await pg.click('[data-immd="up"]'); await pg.wait_for_timeout(100); await pg.click('[data-imupf="up_ai"]'); await pg.click('[data-imupf="up_noise"]')
        for m in ['gem', 'gemen', 'head', 'sd', 'mj']:
            t = await pg.evaluate(f"(()=>{{IM.mode='{m}';return buildImage()}})()"); chk(f'up:{m}', t); outs[f'up:{m}'] = t
        await pg.evaluate("(()=>{IM.mode='gem';render(true)})()"); bad['up'] = await pg.evaluate(ovf); await shot('up')
        # おまかせ・4案・コード・履歴
        await pg.click('[data-immd="new"]'); await pg.click('[data-imkind="kf"]'); await pg.wait_for_timeout(100)
        await pg.evaluate("(()=>{IM.step='who';render(true)})()"); await pg.click('[data-imlock="age"]'); await pg.click('[data-im="age:g40"]')
        await pg.click('[data-imrandall="1"]'); await pg.wait_for_timeout(100)
        print('lock kept', await pg.evaluate("IM.s.age"))
        await pg.evaluate("(()=>{IM.step='out';render(true)})()"); await pg.click('[data-imvar="1"]'); await pg.wait_for_timeout(150)
        print('variants', await pg.evaluate("IMV.length"), 'age in all', await pg.evaluate("IMV.every(v=>v.age==='g40')"))
        await pg.click('details.box:has(#imcode) summary'); await pg.wait_for_timeout(100)
        before = await pg.evaluate("buildImage()"); code = await pg.evaluate("imCode()")
        await pg.evaluate("(()=>{IM.s={kind:'ka'};render(true)})()"); await pg.evaluate("c=>{document.querySelector('#imcodein').value=c;document.querySelector('[data-imcodeload]').click()}", code); await pg.wait_for_timeout(100)
        print('code roundtrip', (await pg.evaluate("buildImage()")) == before)
        await pg.click('.sticky [data-copy="image"]'); await pg.wait_for_timeout(100); print('history', await pg.evaluate("ST.imh.length"))
        for m in ['gemen', 'mj', 'sd']:
            await pg.evaluate(f"(()=>{{IM.mode='{m}';render(true)}})()"); await pg.wait_for_timeout(50)
        print('translate helper (mj, with ja)', await pg.evaluate("(()=>{IM.mode='mj';IM.f.what='テスト';render(true);return !!document.querySelector('[data-imtr]')})()"))
        await pg.evaluate("(()=>{IM.mode='mj';render(true)})()"); await shot('out_mj'); bad['out'] = await pg.evaluate(ovf)
        # 前の版の保存からの引っ越し
        await pg.evaluate("""(()=>{const k=Object.keys(localStorage).find(x=>x.startsWith('ai-study'));const st=JSON.parse(localStorage.getItem(k));st.im={s:{subj:'u_person',sex:'x_f',face:['f_oval','f_glass','f_freck'],wear:'w_suit',hlen:'h_l',hstyle:['hs_wave','hs_pony'],age:'g20',bogus:'x'},f:{ldir:'左から',what:'講師'},mode:'gemen',edit:false,same:true,txt:true,lock:['age','nope']};localStorage.setItem(k,JSON.stringify(st));})()""")
        await pg.reload(); await pg.wait_for_timeout(900)
        print('migrated', await pg.evaluate("JSON.stringify([IM.md,IM.s,IM.f,IM.lock])"))
        # 動画
        await pg.click('[data-go="prompt:video"]'); await pg.wait_for_timeout(300)
        print('svg in video view', await pg.evaluate("document.querySelectorAll('#v svg, #v .art').length"))
        await shot('vid_top')
        for kd in kinds:
            await pg.click(f'[data-vkind="{kd}"]'); await pg.wait_for_timeout(100)
            steps = await pg.evaluate("vSteps().map(s=>s[0])")
            for st in steps:
                await pg.evaluate(f"(()=>{{VD.step='{st}';render(true)}})()"); await pg.wait_for_timeout(50)
                btns = await pg.evaluate("[...document.querySelectorAll('#vstep .imgsel')].map((e,i)=>i)")
                for i in btns:
                    bs = await pg.query_selector_all(f'#vstep .imgsel:nth-of-type({i + 1}) [data-vm]:not([aria-disabled="true"])')
                    if bs: await bs[min(2, len(bs) - 1)].click(); await pg.wait_for_timeout(20)
                    inp = await pg.query_selector(f'#vstep .imgsel:nth-of-type({i + 1}) input[data-vf]')
                    if inp: await inp.fill('テスト'); await pg.wait_for_timeout(20)
                o = await pg.evaluate(ovf)
                if o: bad['v' + kd + ':' + st] = o
                if kd == 'kf': await shot(f'v_{st}')
            for m in ['gem', 'en', 'head']:
                t = await pg.evaluate(f"(()=>{{VD.mode='{m}';return buildVideo()}})()"); chk(f'v{kd}:{m}', t); outs[f'v{kd}:{m}'] = t
            await pg.evaluate("(()=>{VD.s={kind:VD.s.kind};VD.f={};saveVD();})()")
        # 動画のおすすめセット
        await pg.evaluate("(()=>{VD.how='text';VD.step='what';render(true)})()"); await pg.wait_for_timeout(100)
        print('video preset cats', await pg.evaluate("[...document.querySelectorAll('[data-vprc]')].map(b=>b.textContent).join(' ')"))
        for pid in await pg.evaluate("D.vidpresets.map(p=>p.id)"):
            await pg.evaluate(f"(()=>{{const p=D.vidpresets.find(x=>x.id==='{pid}');VD.prc=p.c;PREXP['v'+p.c]=true;VD.step='what';render(true)}})()"); await pg.wait_for_timeout(40)
            await pg.click(f'[data-vpre="{pid}"]'); await pg.wait_for_timeout(50)
            hid = await pg.evaluate("Object.keys(VD.s).filter(k=>k!=='kind'&&!vShown(VG(k)))")
            if hid: odd.append((pid, 'hidden', str(hid)))
            for m in ['gem', 'en', 'head']:
                t = await pg.evaluate(f"(()=>{{VD.mode='{m}';return buildVideo()}})()"); chk(f'{pid}:{m}', t); outs[f'{pid}:{m}'] = t
        await pg.evaluate("(()=>{VD.mode='gem';VD.step='what';VD.prc='life';render(true)})()"); await shot('v_presets')
        await pg.evaluate("(()=>{VD.how='text';VD.step='what';render(true)})()"); await pg.wait_for_timeout(100)
        await pg.click('[data-vkind="kp"]'); await pg.fill('#vq', 'ドローン'); await pg.wait_for_timeout(150)
        print('video search ドローン', await pg.evaluate("[...document.querySelectorAll('#vstep [data-vm]')].map(b=>b.dataset.vm).join(' ')"))
        await pg.click('[data-vqclr="1"]'); await pg.wait_for_timeout(100)
        await pg.evaluate("(()=>{VD.prc='g_m';PREXP['vg_m']=true;render(true)})()"); print('video male tab', await pg.evaluate("document.querySelectorAll('#vprl [data-vpre]').length"), await pg.evaluate("D.vidpresets.filter(p=>p.s.kind==='km').length"))
        await pg.evaluate("(()=>{VD.how='text';VD.s={kind:'kf'};VD.step='what';PREXP['part:v:wear']=true;PREXP['part:v:hair']=true;render(true)})()"); await pg.wait_for_timeout(120)
        nb = await pg.evaluate("document.querySelectorAll('[data-vpset]').length")
        await pg.click('[data-vpset="fw_bikini"]'); await pg.wait_for_timeout(120)
        print('video partsets', nb, await pg.evaluate("VD.s.wtheme"), 'care', await pg.evaluate("(()=>{VD.mode='gem';return buildVideo().includes('成人として')})()"))
        for how in ['i2v', 'fl', 'ref', 'edit']:
            await pg.click(f'[data-vhow="{how}"]'); await pg.wait_for_timeout(100)
            if how == 'ref': await pg.click('[data-vref="s"]')
            if how == 'edit': await pg.click('[data-vpart="背景"]'); await pg.fill('#ved_nw', '夜の街にする')
            for m in ['gem', 'en', 'head']:
                t = await pg.evaluate(f"(()=>{{VD.mode='{m}';return buildVideo()}})()"); chk(f'v{how}:{m}', t); outs[f'v{how}:{m}'] = t
            o = await pg.evaluate(ovf)
            if o: bad['vhow:' + how] = o
        await pg.evaluate("(()=>{VD.mode='gem';VD.how='text';VD.step='out';render(true)})()"); await shot('v_out')
        json.dump(outs, open(f'{OUTD}/outs_{W}.json', 'w'), ensure_ascii=False, indent=1)
        print('odd', len(odd)); [print('  ', x) for x in odd[:40]]
        print('bad', {k: v for k, v in bad.items() if v})
        print('errors', errs[:8])
        await b.close()
asyncio.run(main())
