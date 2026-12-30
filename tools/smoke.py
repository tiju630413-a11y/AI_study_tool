# AI 学習ツールの通しの確認：python3 smoke.py 390  （URL は環境変数 URL）
import asyncio, sys, os, json
from playwright.async_api import async_playwright
URL = os.environ.get('URL', 'http://127.0.0.1:8770/index.html')
W = int(sys.argv[1]) if len(sys.argv) > 1 else 390
OUTD = os.environ.get('SHOTS', '/tmp/aishots'); os.makedirs(OUTD, exist_ok=True)
CHK = '''()=>{let w=[];document.querySelectorAll('#v *').forEach(e=>{const r=e.getBoundingClientRect();if(e.closest('svg')&&e.tagName.toLowerCase()!=='svg')return;if(r.right>innerWidth+0.5&&r.width>0&&!e.closest('.hs')&&!e.closest('.pst')&&!e.closest('.seg')&&!e.closest('pre'))w.push(e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,24))});const t=document.getElementById('v').innerText;return [w.slice(0,5),['undefined','NaN','[object','null'].filter(x=>t.includes(x))]}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': W, 'height': 820})
        pg = await ctx.new_page(); errs = []; bad = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console ' + m.text) if m.type == 'error' and 'favicon' not in m.text else None)
        async def chk(n, shot=False):
            await pg.wait_for_timeout(150)
            w = await pg.evaluate(CHK)
            if w[0] or w[1]: bad.append((n, w))
            if shot: await pg.screenshot(path=f'{OUTD}/{W}_{n}.png')
        async def click(sel): await pg.click(sel); await pg.wait_for_timeout(120)
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await chk('home', True)
        # 検索
        await pg.fill('#hq', 'RAG'); await pg.wait_for_timeout(200)
        n = await pg.evaluate("document.querySelectorAll('#v .li').length"); print('search RAG', n)
        if n < 2: bad.append(('search', n))
        await pg.fill('#hq', ''); await pg.wait_for_timeout(100)
        # 学ぶ：地図
        await click('#nav [data-tab="learn"]'); await chk('map', True)
        cells = await pg.evaluate("D.goals.map(g=>g.dom+':'+g.lv)")
        for c in cells:
            await pg.evaluate(f"(()=>{{V.tab='learn';V.lt='map';V.cell='{c}';render();}})()"); await chk('cell ' + c, c in ('know:1', 'safe:3'))
        await pg.evaluate("(()=>{V.cell=null;render();})()")
        await click('[data-cell="check:2"]'); await click('[data-can="check:2:0"]'); await click('[data-cellnav]'); await chk('cellnav')
        await click('[data-back="1"]'); await chk('map_after', True)
        await click('[data-mp="cert"]'); await chk('cert', True)
        await pg.evaluate("document.querySelectorAll('#v details').forEach(d=>d.open=true)"); await chk('cert_open', True)
        await click('[data-mp="fw"]'); await pg.evaluate("document.querySelectorAll('#v details').forEach(d=>d.open=true)"); await chk('fw', True)
        await click('#v .fwi [data-cell]'); await chk('fw_cell'); await click('[data-back="1"]')
        await click('[data-mp="goal"]')
        # 学ぶ：コース
        await click('[data-lt="course"]'); await chk('course', True)
        await click('[data-day="d01"]'); await chk('day1', True)
        await click('#v [data-card="llm"]'); await chk('card_llm', True)
        r = await pg.evaluate("[document.querySelector('#v h2').textContent, document.querySelectorAll('#v .srcl li').length]"); print('card', r)
        await click('[data-bm="llm"]')
        await click('[data-back="1"]'); await pg.fill('[data-rv="d01"]', 'LLM は予測で作る、を家族に説明できた。'); await click('[data-doneday="d01"]'); await chk('day1_done')
        await click('[data-dayjump="d02"]'); await click('#v [data-ex]'); await chk('day_to_ex', True); await click('[data-back="1"]'); await chk('day_back')
        await click('[data-back="1"]')
        days = await pg.evaluate("D.course.map(d=>d.id)")
        for did in days:
            await pg.evaluate(f"(()=>{{V.tab='learn';V.lt='course';V.day='{did}';render();}})()"); await chk('day ' + did, did in ('d15', 'd40'))
        await pg.evaluate("(()=>{V.day='d20';render();})()"); await click('[data-quizday="d20"]'); await chk('dayquiz')
        await pg.evaluate("(()=>{V.day=null;V.lt='course';render();})()")
        for lt in ['cards', 'gloss', 'quiz', 'skill']:
            await click(f'[data-lt="{lt}"]'); await chk('learn_' + lt, lt in ('cards', 'skill'))
        await click('[data-lt="cards"]'); await click('[data-cat="mlx"]'); await chk('cards_mlx', True); await click('[data-cat="all"]')
        # 全部のカード
        cards = await pg.evaluate("D.cards.map(c=>c.id)")
        for cid in cards:
            await pg.evaluate(f"(()=>{{V.tab='learn';V.card='{cid}';render();}})()"); await chk('card ' + cid, cid in ('metrics', 'history', 'agenteval'))
        await pg.evaluate("(()=>{V.card=null;V.lt='quiz';V.quiz=null;render();})()")
        await click('[data-quiz="all"]')
        for i in range(5):
            await click('.qa'); await chk('quiz%d' % i, i == 0)
            await click('[data-qnext="1"]')
        await chk('quiz_result', True)
        if await pg.query_selector('[data-quiz="wrong"]'): await click('[data-quiz="wrong"]'); await chk('quiz_wrong')
        await pg.evaluate("(()=>{V.quiz=null;render();})()"); await click('[data-quiz="cat:safe"]'); await chk('quiz_cat')
        await pg.evaluate("(()=>{V.tab='learn';V.card='rag';render();})()"); await click('[data-cardnav]'); await chk('cardnav', True)
        await pg.evaluate("(()=>{V.card=null;V.day='d04';render();})()"); await click('[data-dayjump="d05"]'); await chk('daynav')
        await pg.evaluate("(()=>{V.day=null;V.lt='quiz';render();})()")
        await click('[data-lt="skill"]'); await click('[data-sk="s_base:2"]'); await click('[data-sk="s_safe:1"]'); await chk('skill_res', True)
        await click('#v [data-day]'); await chk('skill_day')
        # 実践
        await click('#nav [data-tab="prac"]'); await chk('prac_ex', True)
        await click('[data-exlv="2"]'); await click('[data-exdom="data"]'); await chk('prac_filter', True)
        n = await pg.evaluate("document.querySelectorAll('#v .li').length"); print('ex filter', n)
        await click('[data-exlv="all"]'); await click('[data-exdom="all"]')
        for eid in await pg.evaluate("D.ex.map(x=>x.id)"):
            await pg.evaluate(f"(()=>{{V.tab='prac';V.ex='{eid}';V.cs=null;V.pj=null;V.kt=null;render();}})()"); await chk('ex ' + eid, eid in ('e15', 'e08'))
        await pg.evaluate("(()=>{V.ex='e15';render();})()")
        await pg.fill('[data-ans="ex:e15"]', 'TP 6・FN 4・FP 3・TN 87。正解率93%、適合率67%、再現率60%。再現率を重く見る。')
        for i, j in [(0, 2), (1, 2), (2, 1)]: await click(f'[data-rub="ex:e15:{i}:{j}"]')
        await pg.evaluate("document.querySelectorAll('#v details').forEach(d=>d.open=true)"); await chk('ex_scored', True)
        await click('[data-copygrade="ex:e15"]'); await click('[data-pdone="ex:e15"]')
        gp = await pg.evaluate("gradePrompt('ex','e15')"); print('=== grade prompt\n' + gp[:700])
        await click('[data-exnav]'); await chk('exnav')
        await pg.evaluate("(()=>{V.ex=null;V.pr='cs';render();})()"); await chk('prac_cs', True)
        for cid in await pg.evaluate("D.cs.map(x=>x.id)"):
            await pg.evaluate(f"(()=>{{V.tab='prac';V.ex=null;V.cs='{cid}';render();}})()"); await chk('cs ' + cid, cid == 'c5')
        await pg.evaluate("(()=>{V.cs='c5';render();})()"); await pg.fill('[data-ans="cs:c5"]', '任せる：読む・下書き。人：送信。'); await click('[data-rub="cs:c5:0:1"]'); await click('[data-pdone="cs:c5"]')
        await pg.evaluate("(()=>{V.cs=null;V.pr='pj';render();})()"); await chk('prac_pj', True)
        for pid in await pg.evaluate("D.pj.map(x=>x.id)"):
            await pg.evaluate(f"(()=>{{V.tab='prac';V.cs=null;V.pj='{pid}';render();}})()"); await chk('pj ' + pid, pid == 'p1')
        await pg.evaluate("(()=>{V.pj='p1';render();})()"); await click('[data-ms="p1:0"]'); await click('[data-ms="p1:1"]'); await pg.fill('[data-ans="pj:p1"]', '使う人：新入社員30名'); await chk('pj_checked', True)
        await pg.evaluate("(()=>{V.pj=null;V.pr='kata';render();})()"); await chk('prac_kata', True)
        for kid in await pg.evaluate("D.kata.map(x=>x.id)"):
            await pg.evaluate(f"(()=>{{V.tab='prac';V.pj=null;V.kt='{kid}';render();}})()"); await chk('kt ' + kid, kid == 'k1')
        await pg.evaluate("(()=>{V.kt='k1';render();})()"); await click('[data-copykata="k1"]')
        await pg.evaluate("(()=>{V.kt=null;V.pr='rec';render();})()"); await chk('prac_rec', True)
        nt = await pg.evaluate("notesText()"); print('=== notes\n' + nt[:400])
        await click('#nav [data-tab="home"]'); await chk('home_after', True)
        await pg.fill('#hq', '混同行列'); await pg.wait_for_timeout(200); await chk('search_ex', True); await pg.fill('#hq', '')
        # プロンプト（文章）
        await click('#nav [data-tab="prompt"]'); await chk('ptext', True)
        await pg.fill('#p_role', '研修の講師'); await click('[data-ptask="要約して"]'); await click('[data-pfmt="tbl"]'); await click('[data-plen="s"]'); await pg.fill('#p_ctx', '新入社員向けの研修の資料を、1分で読める要点にしたい。')
        await pg.select_option('#p_reader', '新入社員'); await click('[data-chk="cite"]'); await pg.fill('#p_mat', '資料の本文がここに入る。')
        for st in ['nat', 'md', 'xml']:
            await click(f'[data-pst="{st}"]'); out = await pg.evaluate("document.querySelector('#pout').textContent"); print('---', st, '\n' + out[:400])
        await chk('ptext_filled', True)
        await click('[data-copymeta="1"]')
        await click('[data-savep="1"]')
        await click('[data-pt="tpl"]'); await chk('tpl', True)
        await click('[data-tpl="t_minutes"]'); out = await pg.evaluate("document.querySelector('#pout').textContent"); print('--- tpl minutes\n' + out[:300])
        # 画像
        await click('[data-pt="image"]'); await chk('pimage0', True)
        steps = await pg.evaluate("D.imgsteps.map(x=>[x[0],x[2]])")
        stepof = {k: st for st, ks in steps for k in ks}
        for st, _ in steps:
            await click(f'[data-ist="{st}"]'); await chk('istep_' + st, True)
        for pid in await pg.evaluate("D.presets.map(p=>p.id)"):
            await click('[data-ist="use"]'); await click(f'[data-impre="{pid}"]'); await chk('preset ' + pid, pid in ('pr_kenshu', 'pr_food'))
        await click('[data-imreset="1"]') if await pg.query_selector('[data-imreset="1"]') else None
        await pg.evaluate("(()=>{IM.s={};IM.f={};IM.step='use';saveIM();render();})()")
        for sel in ['style:s_photo', 'num:n1', 'age:g30', 'sex:x_f', 'face:f_oval', 'face:f_glass', 'hlen:h_bob', 'hstyle:hs_str', 'hstyle:hs_bang', 'hcol:hc_dbr', 'expr:e_smile', 'pose:p_explain', 'wear:w_bc', 'item:i_tab', 'bg:b_class', 'time:t_morn', 'light:l_win', 'shot:c_waist', 'angle:v_eye', 'lens:z_50', 'dof:d_bokeh', 'tone:o_warm', 'mood:m_bright', 'mood:m_pro', 'avoid:v_text', 'avoid:v_hand', 'ar:a169']:
            k = sel.split(':')[0]
            cur = await pg.evaluate("IM.step")
            if cur != stepof[k]: await click(f'[data-ist="{stepof[k]}"]')
            await click(f'[data-im="{sel}"]')
        await click('[data-imrand="1"]'); await click('[data-imundo="1"]')
        await click('[data-imbig="1"]'); await chk('pimage_big', True); await click('[data-imbig="1"]')
        await click('[data-ist="out"]')
        for md in ['gem', 'gemen', 'head', 'sd', 'mj']:
            await click(f'[data-immode="{md}"]'); out = await pg.evaluate("document.querySelector('#iout').textContent"); print('===', md, '\n' + out)
        await chk('pimage1', True)
        await click('[data-ist="use"]'); await click('[data-im="subj:u_object"]'); await pg.fill('[data-imf="what"]', '白い陶器のマグカップ'); await click('[data-ist="out"]'); await click('[data-immode="gem"]')
        out = await pg.evaluate("document.querySelector('#iout').textContent"); print('=== object\n' + out)
        await click('[data-imedit="1"]'); await pg.fill('#ed_part', '背景'); await pg.fill('#ed_nw', '夕方の海辺'); await click('[data-imkeep="顔立ち"]')
        out = await pg.evaluate("document.querySelector('#iout').textContent"); print('=== edit\n' + out); await chk('pedit', True)
        await click('[data-imedit="0"]')
        # 動画
        await click('[data-pt="video"]'); await chk('video0', True)
        vsteps = await pg.evaluate("D.vidsteps.map(x=>x[0])")
        await pg.fill('[data-vf="vsubj"]', '30代の女性の講師'); await pg.fill('[data-vf="vact"]', 'ホワイトボードの前で、笑顔で説明を始める')
        for sel in ['vstyle:vs_real', 'bg:b_class', 'time:t_morn']: await click(f'[data-vm="{sel}"]')
        await click('[data-vst="cam"]'); await chk('video_cam', True)
        for sel in ['vshot:vh_med', 'vangle:va_eye', 'vmove:vm_dolly', 'vlens:vl_bokeh']: await click(f'[data-vm="{sel}"]')
        await click('[data-vst="feel"]')
        for sel in ['vlight:vg_soft', 'vpace:vp_slow']: await click(f'[data-vm="{sel}"]')
        await click('[data-vst="snd"]'); await chk('video_snd', True)
        for sel in ['vaudio:vo_line', 'vaudio:vo_amb', 'vaudio:vo_music', 'vratio:vr_169', 'vavoid:vx_text']: await click(f'[data-vm="{sel}"]')
        await pg.fill('[data-vf="vline"]', 'ようこそ、2027年の研修へ。')
        await click('[data-vst="out"]')
        for md in ['gem', 'en', 'head']:
            await click(f'[data-vmode="{md}"]'); out = await pg.evaluate("document.querySelector('#vout').textContent"); print('=== video', md, '\n' + out)
        await chk('video_out', True); await click('[data-savev="1"]')
        for mv in ['vm_pan', 'vm_zoom', 'vm_arc']:
            await click('[data-vst="cam"]'); await click(f'[data-vm="vmove:{mv}"]')
        await click('[data-pt="saved"]'); await chk('saved')
        # ニュース
        await click('#nav [data-tab="news"]'); await pg.wait_for_timeout(600); await chk('news_digest', True)
        await click('[data-nt="list"]'); await chk('news_list', True)
        n = await pg.evaluate("document.querySelectorAll('#v .news').length"); print('news items', n)
        await click('[data-nk="gov"]'); await chk('news_gov')
        await pg.fill('#nq', 'Gemini'); await pg.wait_for_timeout(200); n = await pg.evaluate("document.querySelectorAll('#v .news').length"); print('news search', n)
        await click('[data-nt="tl"]'); await chk('tl', True)
        await click('[data-tla="日本"]'); await chk('tl_jp')
        await click('[data-nt="case"]'); await chk('case', True)
        # もっと
        await click('#nav [data-tab="more"]'); await chk('safe', True)
        await click('[data-ck="before0"]'); await click('[data-sk="after"]'); await chk('safe_after')
        for mt in ['tools', 'how', 'src', 'about']:
            await click(f'[data-mt="{mt}"]'); await chk('more_' + mt, True)
        await click('[data-mt="how"]')
        for hid in await pg.evaluate("D.howto.map(h=>h.id)"):
            await click(f'[data-how="{hid}"]'); await chk('how ' + hid, hid == 'h_gem'); await click('[data-back="1"]')
        # ダーク
        await click('#thb'); await click('#nav [data-tab="home"]'); await chk('dark_home', True)
        await click('#nav [data-tab="prompt"]'); await click('[data-pt="image"]'); await chk('dark_image', True)
        await click('#thb')
        # 以前の記録の引きつぎ
        await pg.evaluate("(()=>{const j=JSON.parse(localStorage.getItem('ai-study-v1'));j.done=[0,1,13,'d01'];localStorage.setItem('ai-study-v1',JSON.stringify(j));})()")
        await pg.reload(); await pg.wait_for_timeout(600)
        print('migrated done', await pg.evaluate("ST.done"))
        await chk('home_migrated', True)
        print('errors', errs); print('bad', bad)
        await b.close()
asyncio.run(main())
