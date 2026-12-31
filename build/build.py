# AI 学習ツールを組み立てる：python3 build/build.py <出力先>（既定はリポジトリの直下）
import json, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from src import S
from cards import CATS, CARDS
from prompt import ROLES, TASKS, READERS, FORMATS, LENS, TONES, CHECKS, TPL, TPL_SCENES
from imgdata import (IMG, IMG_MODES, IMG_PRESETS, IMG_STEPS, IMG_SECS, IMG_EDIT_PARTS, IMG_EDIT_KEEP, IMG_REF_IMGS, IMG_REF_KEEP, IMG_UP_FIX, IMG_UP_KEEP, IMG_UP_SIZE,
                     VID, VID_STEPS, VID_MODES, VID_HOW, VID_REF, VID_EDIT_PARTS, IMG_PRESET_CATS, VID_PRESETS, IMG_CARE, IMG_CARE_NG, IMG_COS, IMG_ALIAS, IMG_PARTSETS, IMG_PERSONS, PERSON_KEYS, IMG_TRENDS, IMG_TRENDS_UPDATED, IMG_PUREC, LOW_HARD, LOW_SOFT, VLOW, LOW_SKIRT)
from world import TL, TL_AREAS, CASES, TOOLS, TOOLS_AT, TOOLS_PICK, SAFE, HOWTO
from learn import MCQ, SKILLS, GLOSS
from system import LEVELS, DOMAINS, FW_DSS, FW_AIL, FW_UN_DIM, FW_UN_LV, GK, GP, FW_SRC, GOALS, EX, CASES2, PROJ, KATA, COURSE2, OLD_COURSE
COURSE = COURSE2
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
ROOT = os.path.dirname(HERE)
CHECKED = '2026-12-30'
JST = dt.timezone(dt.timedelta(hours=9))
VER = 'ai-' + dt.datetime.now(JST).strftime('%Y%m%d%H%M')
err = []
ids = [c['id'] for c in CARDS]
if len(set(ids)) != len(ids): err.append(('dup card', [i for i in ids if ids.count(i) > 1]))
CI = set(ids); CATK = {k for k, _ in CATS}
for c in CARDS:
    for f in ('id', 'cat', 'lv', 'name', 'en', 'one', 'df', 'easy', 'ana', 'field', 'why', 'ks', 'src', 'rel'):
        if f not in c: err.append(('card field', c.get('id'), f))
    if c['cat'] not in CATK: err.append(('cat', c['id']))
    for k in c['src']:
        if k not in S: err.append(('card src', c['id'], k))
    for r in c['rel']:
        if r not in CI: err.append(('rel', c['id'], r))
    for k in c['ks']:
        if k[0] not in ('k1', 'k2', 'k3', 'k4'): err.append(('ks', c['id'], k[0]))
    if not c['src']: err.append(('no src', c['id']))
def chk_cards(where, lst):
    for x in lst:
        if x not in CI: err.append((where, x))
def chk_src(where, lst):
    for x in lst:
        if x not in S: err.append((where, x))
for d in COURSE: chk_cards('course', d['cards'])
in_course = {x for d in COURSE for x in d['cards']}
for c in ids:
    if c not in in_course: err.append(('not in course', c))
for q in MCQ:
    if q['card'] not in CI: err.append(('mcq card', q['q'][:20]))
    if len(q['a']) != 4 or len(set(q['a'])) != 4: err.append(('mcq a', q['q'][:20]))
    chk_src('mcq src', q['src'])
for t in TL:
    chk_cards('tl', t['c']); chk_src('tl src', t['src'])
    if t['a'] not in TL_AREAS: err.append(('tl area', t['t']))
TL.sort(key=lambda t: t['d'])
for x in CASES: chk_cards('case', x['c']); chk_src('case src', x['src'])
for x in TOOLS: chk_src('tool src', x['src'])
for g in SAFE:
    for it in g['items']: chk_cards('safe', [it[1]]); chk_src('safe src', [it[2]])
for x in HOWTO: chk_cards('how', x['c']); chk_src('how src', x['src'])
for x in TPL:
    chk_cards('tpl', x['cards'])
    if x['scene'] not in TPL_SCENES: err.append(('tpl scene', x['id']))
    if x['task'] not in [t[0] for t in TASKS]: err.append(('tpl task', x['id']))
    if x['fmt'] not in [f[0] for f in FORMATS]: err.append(('tpl fmt', x['id']))
    for k in x['chk']:
        if k not in [c[0] for c in CHECKS]: err.append(('tpl chk', x['id'], k))
DAYIDS = [d['id'] for d in COURSE]
if len(set(DAYIDS)) != len(DAYIDS): err.append(('dup day', DAYIDS))
for x in SKILLS:
    chk_cards('skill', x['cards'])
    if x['day'] not in DAYIDS: err.append(('skill day', x['id']))
    if len(x['lv']) != 4: err.append(('skill lv', x['id']))
for g in GLOSS: chk_cards('gloss', [g[3]])
IGK = {g['k']: g for g in IMG}
KINDS = [o[0] for o in IGK['kind']['opts']]
SECK = {x[0] for x in IMG_SECS} | {'-'}
KPK = {x[0] for x in IMG_REF_KEEP} | {x[4] for x in IMG_REF_IMGS} | {'bgp'}
if len(IGK) != len(IMG): err.append(('img dup key',))
for g in IMG:
    k = g['k']
    if ('opts' in g) == ('free' in g): err.append(('img opts/free', k))
    for kd in g.get('on', []):
        if kd not in KINDS: err.append(('img on', k, kd))
    if g.get('kp') and g['kp'] not in KPK: err.append(('img kp', k, g['kp']))
    if k != 'kind' and not g.get('subj') and g.get('sec') not in SECK: err.append(('img sec', k, g.get('sec')))
    if 'opts' in g:
        oids = [o[0] for o in g['opts']]
        if len(set(oids)) != len(oids): err.append(('img dup', k))
        for o in g['opts']:
            if len(o) < 5 or not o[1]: err.append(('img opt', k, o[0]))
        for x in g.get('fo', []) + g.get('mo', []):
            if x not in oids: err.append(('img fo/mo', k, x))
    for wk, ids in g.get('when', {}).items():
        if wk not in IGK: err.append(('img when', k, wk)); continue
        for x in ids:
            if x not in [o[0] for o in IGK[wk].get('opts', [])]: err.append(('img when id', k, x))
PCATS = [c[0] for c in IMG_PRESET_CATS]
if len({p['id'] for p in IMG_PRESETS + VID_PRESETS}) != len(IMG_PRESETS) + len(VID_PRESETS): err.append(('preset dup id',))
for p in IMG_PRESETS:
    if p.get('c') not in PCATS: err.append(('preset cat', p['id']))
    kd = p['s'].get('kind')
    if kd not in KINDS: err.append(('preset kind', p['id']))
    for k, v in p['s'].items():
        g = IGK.get(k)
        if not g or 'opts' not in g: err.append(('preset key', p['id'], k)); continue
        if g.get('on') and kd not in g['on']: err.append(('preset hidden', p['id'], k))
        oids = {o[0] for o in g['opts']}
        for x in (v if isinstance(v, list) else [v]):
            if x not in oids: err.append(('preset val', p['id'], k, x))
            if kd == 'km' and x in g.get('fo', []): err.append(('preset fo', p['id'], x))
            if kd == 'kf' and x in g.get('mo', []): err.append(('preset mo', p['id'], x))
        if g.get('one') and isinstance(v, list): err.append(('preset one', p['id'], k))
        if not g.get('one') and not isinstance(v, list): err.append(('preset multi', p['id'], k))
    for k in p.get('f', {}):
        if k not in IGK or 'free' not in IGK[k]: err.append(('preset free', p['id'], k))
stepk = [k for _, _, ks in IMG_STEPS for k in ks]
if sorted(stepk) != sorted(k for k in IGK if k != 'kind'): err.append(('img steps', sorted(set(IGK) ^ set(stepk))))
VGK = {g['k']: g for g in VID}
if set(VGK) & set(IGK): err.append(('vid key clash', sorted(set(VGK) & set(IGK))))
for g in VID:
    if 'opts' in g:
        oids = [o[0] for o in g['opts']]
        if len(set(oids)) != len(oids): err.append(('vid dup', g['k']))
        for o in g['opts']:
            if len(o) != 4: err.append(('vid opt', o[0]))
    for kd in g.get('on', []):
        if kd not in KINDS: err.append(('vid on', g['k'], kd))
vstep = [k for _, _, ks in VID_STEPS for k in ks]
for p in VID_PRESETS:
    if p.get('c') not in PCATS: err.append(('vpreset cat', p['id']))
    if p.get('how', 'text') not in [h[0] for h in VID_HOW]: err.append(('vpreset how', p['id']))
    kd = p['s'].get('kind')
    if kd not in KINDS: err.append(('vpreset kind', p['id']))
    for k, v in p['s'].items():
        if k == 'kind': continue
        g = VGK.get(k) or IGK.get(k)
        if not g or 'opts' not in g: err.append(('vpreset key', p['id'], k)); continue
        if k not in vstep: err.append(('vpreset not in steps', p['id'], k))
        if g.get('on') and kd not in g['on']: err.append(('vpreset hidden', p['id'], k))
        oids = {o[0] for o in g['opts']}
        for x in (v if isinstance(v, list) else [v]):
            if x not in oids: err.append(('vpreset val', p['id'], k, x))
        if g.get('one') and isinstance(v, list): err.append(('vpreset one', p['id'], k))
        if not g.get('one') and not isinstance(v, list): err.append(('vpreset multi', p['id'], k))
    for k in p.get('f', {}):
        g = VGK.get(k) or IGK.get(k)
        if not g or 'free' not in g or k not in vstep: err.append(('vpreset free', p['id'], k))
for k in vstep:
    if k not in VGK and k not in IGK: err.append(('vid step', k))
if sorted(k for k in vstep if k in VGK) != sorted(VGK): err.append(('vid steps', sorted(set(VGK) ^ set(vstep))))
for x in TPL:
    if x['task'] not in [t[0] for t in TASKS]: err.append(('tpl task2', x['id']))
# ---- 第3段：体系と実践の検証 ----
DOMK = [k for k, _, _ in DOMAINS]; LVK = [k for k, _, _ in LEVELS]
DSSK = {g + ':' + it for g, _, its in FW_DSS for it in its}
AILK = {c for _, _, cs in FW_AIL for c, _ in cs}
UNK = {d + ':' + l for d, _ in FW_UN_DIM for l, _ in FW_UN_LV}
GKK = {n for n, _, _ in GK}; GPK = {n for n, _, _ in GP}
for n, t, cs in GK: chk_cards('gk ' + t, cs)
for n, t, its in GP:
    for it, cs in its: chk_cards('gp ' + it, cs)
for d in DOMK:
    for l in LVK:
        g = GOALS.get((d, l))
        if not g: err.append(('goal missing', d, l)); continue
        chk_cards('goal %s%d' % (d, l), g['cards'])
        for k in g['dss']:
            if k not in DSSK: err.append(('goal dss', d, l, k))
        for k in g['ail']:
            if k not in AILK: err.append(('goal ail', d, l, k))
        for k in g['un']:
            if k not in UNK: err.append(('goal un', d, l, k))
        for k in g['gk']:
            if k not in GKK: err.append(('goal gk', d, l, k))
        for k in g['gp']:
            if k not in GPK: err.append(('goal gp', d, l, k))
if len(GOALS) != len(DOMK) * len(LVK): err.append(('goal extra', len(GOALS)))
KATAK = {k['id'] for k in KATA}
def chk_rub(where, rub):
    if len(rub) != 3: err.append(('rub n', where))
    for r in rub:
        if len(r) != 2 or len(r[1]) != 3: err.append(('rub', where, r[0]))
exids = [x['id'] for x in EX]
if len(set(exids)) != len(exids): err.append(('dup ex', exids))
for x in EX:
    for f in ('id', 'lv', 'dom', 't', 'min', 'goal', 'task', 'steps', 'tool', 'rub', 'model', 'pit', 'next', 'cards', 'src'):
        if f not in x: err.append(('ex field', x.get('id'), f))
    if x['lv'] not in LVK or x['dom'] not in DOMK: err.append(('ex lv/dom', x['id']))
    chk_rub(x['id'], x['rub']); chk_cards('ex ' + x['id'], x['cards']); chk_src('ex ' + x['id'], x['src'])
    if x.get('kata') and x['kata'] not in KATAK: err.append(('ex kata', x['id']))
csids = [x['id'] for x in CASES2]
for x in CASES2:
    for f in ('id', 'dom', 't', 'sit', 'ask', 'rub', 'model', 'cards'):
        if f not in x: err.append(('case field', x.get('id'), f))
    if x['dom'] not in DOMK: err.append(('case dom', x['id']))
    chk_rub(x['id'], x['rub']); chk_cards('case ' + x['id'], x['cards'])
    if x.get('kata') and x['kata'] not in KATAK: err.append(('case kata', x['id']))
pjids = {x['id']: len(x['ms']) for x in PROJ}
for x in PROJ:
    if x['dom'] not in DOMK or x['lv'] not in LVK: err.append(('proj dom/lv', x['id']))
    chk_cards('proj ' + x['id'], x['cards']); chk_src('proj ' + x['id'], x['src'])
    for m in x['ms']:
        for f in ('t', 'do', 'done'):
            if f not in m: err.append(('proj ms', x['id'], f))
for x in KATA: chk_cards('kata ' + x['id'], x['cards']); chk_src('kata ' + x['id'], x['src'])
chk_src('fw', FW_SRC)
usedp = set()
for d in COURSE:
    if d.get('lv') not in LVK: err.append(('day lv', d['id']))
    p = d['p']; usedp.add(p.split(':')[0])
    if p.startswith('e') and p not in exids: err.append(('day ex', d['id'], p))
    elif p.startswith('c') and p not in csids: err.append(('day case', d['id'], p))
    elif p.startswith('p'):
        pid, _, mi = p.partition(':')
        if pid not in pjids or not mi.isdigit() or not (1 <= int(mi) <= pjids[pid]): err.append(('day proj', d['id'], p))
for e in exids:
    if e not in usedp: err.append(('ex not in course', e))
for c in csids:
    if c not in usedp: err.append(('case not in course', c))
for d in DOMK:
    for l in LVK:
        n = sum(1 for x in EX if x['dom'] == d and x['lv'] == l) + (sum(1 for x in CASES2 if x['dom'] == d) if l == 3 else 0) + sum(1 for x in PROJ if x['dom'] == d and x['lv'] == l)
        if not n: err.append(('cell without practice', d, l))
for oc in OLD_COURSE: chk_cards('old course', oc)
used = set()
for c in CARDS: used |= set(c['src'])
for L in (TL, CASES, TOOLS, HOWTO):
    for x in L: used |= set(x['src'])
for q in MCQ: used |= set(q['src'])
for L in (EX, PROJ, KATA):
    for x in L: used |= set(x['src'])
used |= set(FW_SRC)
for g in SAFE:
    for it in g['items']: used.add(it[2])
used |= {'jp_dss', 'jp_dss2', 'jp_dss12', 'g_ws', 'a_pbp', 'o_pe', 'g_ps', 'g_img', 'jp_ppc', 'jp_cr2', 'jp_gl', 'owasp'}
used |= {'o_img', 'o_img15', 'mj_ver', 'mj_edit', 'mj_param', 'mj_sty', 'sai_35', 'g_omni', 'g_omni12'}  # 画像・動画の道具（imgvid.js）
_wt = {o[0] for g in IMG if g['k'] in ('wtheme', 'bg') for o in g['opts']}  # 注意の文がつくのは、服装のテーマ（水着など）と場所（試着室）
for x in IMG_CARE:
    if x not in _wt: err.append(('care id', x))
for k, ids in IMG_CARE_NG.items():
    _g = [g for g in IMG if g['k'] == k]
    for x in ids:
        if not _g or x not in {o[0] for o in _g[0]['opts']}: err.append(('care ng', k, x))
_GG = {g['k']: g for g in IMG}; _ST = {s[0]: s[2] for s in IMG_STEPS}; _pid = set()
for p in IMG_PARTSETS:
    if p['id'] in _pid: err.append(('partset dup', p['id']))
    _pid.add(p['id'])
    if p['step'] not in _ST: err.append(('partset step', p['id']))
    for k, v in p['s'].items():
        g = _GG.get(k)
        if not g or not g.get('opts'): err.append(('partset key', p['id'], k)); continue
        ids = {o[0] for o in g['opts']}; vals = v if isinstance(v, list) else [v]
        if bool(g.get('one')) == isinstance(v, list): err.append(('partset one/multi', p['id'], k))
        for x in vals:
            if x not in ids: err.append(('partset value', p['id'], k, x))
            if p['g'] == 'm' and x in (g.get('fo') or []): err.append(('partset fo', p['id'], x))
            if p['g'] == 'f' and x in (g.get('mo') or []): err.append(('partset mo', p['id'], x))
        on = g.get('on')
        if on and ((p['g'] == 'f' and 'kf' not in on) or (p['g'] == 'm' and 'km' not in on)): err.append(('partset hidden', p['id'], k))
_IG = {g['k']: g for g in IMG}; _VG = {g['k']: g for g in VID}
for _x in LOW_HARD + LOW_SOFT: assert any(o[0] == _x for o in _IG['angle']['opts']), ('low', _x)
for _x in VLOW: assert any(o[0] == _x for o in _VG['vangle']['opts']), ('vlow', _x)
for _k, _ids in LOW_SKIRT.items():
    for _x in _ids: assert any(o[0] == _x for o in _IG[_k]['opts']), ('lowskirt', _k, _x)
for _p, _r in IMG_PUREC.items():
    if _p not in {o[0] for o in _GG['purpose']['opts']}: err.append(('purec purpose', _p))
    for _k, _v in _r.items():
        _g = _GG.get(_k)
        if not _g or not _g.get('opts'): err.append(('purec key', _p, _k)); continue
        if bool(_g.get('one')) == isinstance(_v, list): err.append(('purec one/multi', _p, _k))
        for _x in (_v if isinstance(_v, list) else [_v]):
            if _x not in {o[0] for o in _g['opts']}: err.append(('purec value', _p, _k, _x))
_qid = set()
for k in PERSON_KEYS:
    if k not in _GG: err.append(('person key', k))
for p in IMG_PERSONS:
    if p['id'] in _qid: err.append(('person dup', p['id']))
    _qid.add(p['id'])
    if p['g'] not in ('f', 'm'): err.append(('person g', p['id']))
    for k, v in p['s'].items():
        g = _GG.get(k)
        if k not in PERSON_KEYS or not g or not g.get('opts'): err.append(('person key', p['id'], k)); continue
        ids = {o[0] for o in g['opts']}; vals = v if isinstance(v, list) else [v]
        if bool(g.get('one')) == isinstance(v, list): err.append(('person one/multi', p['id'], k))
        for x in vals:
            if x not in ids or x in IMG_CARE: err.append(('person value', p['id'], k, x))
            if p['g'] == 'm' and x in (g.get('fo') or []): err.append(('person fo', p['id'], x))
            if p['g'] == 'f' and x in (g.get('mo') or []): err.append(('person mo', p['id'], x))
        on = g.get('on')
        if on and 'k' + p['g'] not in on: err.append(('person hidden', p['id'], k))
for x in IMG_ALIAS:
    if not any(x in {o[0] for o in g.get('opts') or []} for g in IMG + VID): err.append(('alias id', x))
unused = set(S) - used
if unused: err.append(('unused src', sorted(unused)))
if err:
    for e in err: print('ERR', e)
    sys.exit(1)
FEEDS = json.load(open(os.path.join(ROOT, 'tools', 'feeds.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'tools', 'feeds.json')) else []
FEEDN = {f['id']: f['name'] for f in FEEDS}
XV = json.load(open(os.path.join(ROOT, 'tools', 'ex_vocab.json'), encoding='utf-8'))
XV.pop('_', None)
_cid = {c['id'] for c in CARDS}
_xbad = [k for k in XV['kata'] for c in k[2] if c not in _cid]
assert not _xbad, ('ex_vocab kata cards', _xbad)
D = dict(ver=VER, checked=CHECKED, cats=CATS, cards=CARDS, src=S, roles=ROLES, tasks=TASKS, readers=READERS, formats=FORMATS, lens=LENS, tones=TONES,
         checks=CHECKS, tpl=TPL, scenes=TPL_SCENES, img=IMG, imgmodes=IMG_MODES, presets=IMG_PRESETS, imgsteps=IMG_STEPS, imgsecs=IMG_SECS, imgedit=[IMG_EDIT_PARTS, IMG_EDIT_KEEP], imgref=[IMG_REF_IMGS, IMG_REF_KEEP], imgup=[IMG_UP_FIX, IMG_UP_KEEP, IMG_UP_SIZE],
         vid=VID, vidsteps=VID_STEPS, vidmodes=VID_MODES, presetcats=IMG_PRESET_CATS, vidpresets=VID_PRESETS, care=[IMG_CARE, IMG_CARE_NG, IMG_COS], alias=IMG_ALIAS, partsets=IMG_PARTSETS, persons=[PERSON_KEYS, IMG_PERSONS], trends=[IMG_TRENDS_UPDATED, IMG_TRENDS], purec=IMG_PUREC, low=[LOW_HARD, LOW_SOFT, VLOW, LOW_SKIRT], vidhow=VID_HOW, vidref=VID_REF, videdit=VID_EDIT_PARTS, tl=TL, tlareas=TL_AREAS, cases=CASES, tools=TOOLS, toolsat=TOOLS_AT,
         pick=TOOLS_PICK, safe=SAFE, howto=HOWTO, course=COURSE, mcq=MCQ, skills=SKILLS, gloss=GLOSS,
         levels=LEVELS, domains=DOMAINS, fw=dict(dss=FW_DSS, ail=FW_AIL, undim=FW_UN_DIM, unlv=FW_UN_LV, gk=GK, gp=GP, src=FW_SRC),
         goals=[dict(dom=k[0], lv=k[1], **v) for k, v in GOALS.items()], ex=EX, cs=CASES2, pj=PROJ, kata=KATA, oldcourse=OLD_COURSE, xv=XV)
js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
t = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
assert t.count('__DATA__') == 1 and t.count('__FEEDN__') == 1
art = open(os.path.join(HERE, 'art.js'), encoding='utf-8').read()
assert t.count('/*__ART__*/') == 1
iv = open(os.path.join(HERE, 'imgvid.js'), encoding='utf-8').read()
assert t.count('/*__IMGVID__*/') == 1
t = t.replace('__DATA__', js).replace('__FEEDN__', json.dumps(FEEDN, ensure_ascii=False)).replace('/*__ART__*/', art).replace('/*__IMGVID__*/', iv)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(t)
sw = open(os.path.join(HERE, 'sw.template.js'), encoding='utf-8').read().replace('__VER__', VER)
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
man = dict(name='AI 学習ツール', short_name='AI学習', start_url='./', scope='./', display='standalone', background_color='#f5f4f9', theme_color='#1d1b3a', lang='ja',
           description='AI のしくみ・プロンプト・毎日のニュース・安全な使い方を、公式の情報と日付つきで学ぶ非公式のツール',
           icons=[dict(src='icons/icon-192.png', sizes='192x192', type='image/png'), dict(src='icons/icon-512.png', sizes='512x512', type='image/png'), dict(src='icons/maskable-512.png', sizes='512x512', type='image/png', purpose='maskable')])
json.dump(man, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)
for src_name in ('icon-192.png', 'icon-512.png', 'maskable-512.png'):
    sp = os.path.join(HERE, 'icons', src_name)
    if os.path.exists(sp):
        open(os.path.join(OUT, 'icons', src_name), 'wb').write(open(sp, 'rb').read())
print(f'built {VER} {len(t)} bytes; {len(CARDS)} cards, {len(COURSE)} days, {len(EX)} ex, {len(CASES2)} cases, {len(PROJ)} proj, {len(KATA)} kata, {len(MCQ)} mcq, {len(TPL)} tpl, {len(TL)} tl, {len(S)} src, {len(GLOSS)} gloss, {len(FEEDN)} feeds, {len(HOWTO)} how, {len(IMG_PRESETS)} presets')
