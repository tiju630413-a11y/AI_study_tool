/* ================= 画像と動画のプロンプト（文字だけで選ぶ） =================
   項目は build/imgdata.py。選択肢：[id, 表示, 日本語, 英語, タグ]。タグの「||」の後ろは Negative prompt。 */
const PKS = ['kf', 'km', 'kp'];
const IGM = {}; D.img.forEach(g => { IGM[g.k] = g; });
function IG(k) { return IGM[k]; }
const KN2 = { kf: '人物', km: '人物', kp: '人物', ka: '動物', kv: '乗り物', kfood: '料理', kobj: '商品', kpl: '植物', kland: '場所', karch: '建物', kcr: '生き物', kdiag: '図' };
const KN2E = { kf: 'person', km: 'person', kp: 'person', ka: 'animal', kv: 'vehicle', kfood: 'dish', kobj: 'product', kpl: 'plant', kland: 'place', karch: 'building', kcr: 'creature', kdiag: 'diagram' };
const PONLY = { avoid: ['v_extra', 'v_limb', 'v_dist'], real: ['re_skin', 're_glam', 're_asym', 're_hand', 're_eye', 're_hair'], sheet: ['sh_expr', 'sh_outfit'] };
const OBJSHOT = {
  c_detail: ['細部のアップ', '構図は細部に寄ったアップ', 'an extreme close-up on a detail', 'extreme close-up'],
  c_close: ['ぐっと寄る', '構図はぐっと寄った画', 'a tight close-up of the subject', 'close-up'],
  c_waist: ['ほどよい距離', '構図はほどよい距離', 'a medium shot of the subject', 'medium shot'],
  c_full: ['全体が入る', '構図は全体が入る画', 'a full shot showing the whole subject', 'full shot'],
  c_wide: ['引き（まわりも入れる）', '構図は引きで、まわりも入れる', 'a wide shot including the surroundings', 'wide shot'],
  c_xwide: ['とても引き（景色が主役）', '構図はとても引きで、まわりの景色が主役', 'an extreme wide shot where the surroundings dominate', 'extreme wide shot'],
};
const REFSUBJ = ['num', 'rel', 'anum', 'ani', 'dogb', 'catb', 'aage', 'veh', 'vera', 'otype', 'fdish', 'plant', 'crtype', 'btype', 'terrain', 'dtype'];
const IM0 = { s: { kind: 'kp' }, f: {}, mode: 'gem', md: 'new', step: 'use', lock: [], vmode: 'empty', ed: { part: '', nw: '', keep: [] }, ref: { imgs: [], keep: ['face', 'hair', 'hcol', 'body'] }, up: { fix: ['up_res', 'up_sharp'], keep: ['face', 'comp'], size: 'us4' }, mjo: { raw: false, st: '' } };
if (ST.im && typeof ST.im === 'object' && !ST.im.md) ST.im.md = ST.im.edit ? 'edit' : ST.im.same ? 'ref' : 'new';
const IM = Object.assign(JSON.parse(JSON.stringify(IM0)), ST.im || {});
/* 前の版の選び方を、今の項目に移す */
const MIG = {
  face: { f_oval: ['fshape', 'fs_oval'], f_round: ['fshape', 'fs_round'], f_long: ['fshape', 'fs_long'], f_almond: ['eye', 'ey_almond'], f_bigeye: ['eye', 'ey_big'], f_freck: ['fmark', 'fm_freck'], f_beard: ['beard', 'be_short'], f_glass: ['glasses', 'gl_thin'], f_round_g: ['glasses', 'gl_round'], f_skin: ['skin', 'sk_pore'] },
  hstyle: { hs_up: ['harr', 'ha_low'], hs_pony: ['harr', 'ha_pony'], hs_bun: ['harr', 'ha_bun'], hs_bang: ['bang', 'bg_short'], hs_side: ['bang', 'bg_side'] },
  wear: { w_suit: ['wtheme', 'wt_suit'], w_bc: ['wtheme', 'wt_bc'], w_work: ['job', 'jb_factory'], w_lab: ['job', 'jb_lab'], w_tee: ['top', 'tp_tee'], w_knit: ['top', 'tp_knit'], w_coat: ['outer', 'ot_trench'], w_kimono: ['wtheme', 'wt_kimono'] },
  hlen: { h_vs: ['hlen', 'hl_vs'], h_s: ['hlen', 'hl_s'], h_bob: ['hlen', 'hl_bob'], h_m: ['hlen', 'hl_m'], h_l: ['hlen', 'hl_l'] },
  age: { g20: ['age', 'g20b'] },
};
function cleanS(S0, getG) {
  const S = {};
  Object.entries(S0 || {}).forEach(([k, v]) => {
    const g = getG(k); if (!g || !g.opts) return;
    const ok = arr(v).filter(id => g.opts.some(o => o[0] === id)); if (!ok.length) return;
    S[k] = g.one ? ok[0] : ok;
  });
  return S;
}
function migS(S0) {
  const S = Object.assign({}, S0 || {}), add = (k, id) => { const g = IG(k); if (!g) return; if (g.one) S[k] = S[k] || id; else S[k] = arr(S[k]).concat(arr(S[k]).includes(id) ? [] : [id]); };
  if (S.subj && !S.kind) S.kind = { u_person: S.sex === 'x_f' ? 'kf' : S.sex === 'x_m' ? 'km' : 'kp', u_animal: 'ka', u_object: 'kobj', u_land: 'kland', u_room: 'karch', u_food: 'kfood' }[S.subj] || 'kp';
  delete S.subj; delete S.sex;
  Object.entries(MIG).forEach(([k, m]) => {
    const v = arr(S[k]); if (!v.length) return; delete S[k];
    const g0 = IG(k), valid = id => g0 && g0.opts && g0.opts.some(o => o[0] === id);
    v.forEach(id => { if (valid(id)) add(k, id); else if (m[id]) add(m[id][0], m[id][1]); });
  });
  if (!S.kind) S.kind = 'kp';
  return cleanS(S, IG);
}
function migF(F0) {
  const F = {}; Object.entries(F0 || {}).forEach(([k, v]) => { if (typeof v !== 'string') return; if (k === 'ldir') k = 'lnote'; const g = IG(k); if (g && g.free !== undefined) F[k] = v.slice(0, 300); });
  return F;
}
(function migIM() {
  if (!IM.md || !['new', 'ref', 'edit', 'up'].includes(IM.md)) IM.md = IM.edit ? 'edit' : IM.same ? 'ref' : 'new';
  ['edit', 'same', 'txt', 'big'].forEach(k => delete IM[k]);
  ['ed', 'ref', 'up', 'mjo'].forEach(k => { if (!IM[k] || typeof IM[k] !== 'object') IM[k] = JSON.parse(JSON.stringify(IM0[k])); });
  IM.ed.keep = arr(IM.ed.keep); IM.ref.imgs = arr(IM.ref.imgs); IM.ref.keep = arr(IM.ref.keep); IM.up.fix = arr(IM.up.fix); IM.up.keep = arr(IM.up.keep);
  if (!D.imgmodes.some(m => m[0] === IM.mode)) IM.mode = 'gem';
  IM.s = migS(IM.s); IM.f = migF(IM.f); IM.lock = arr(IM.lock).filter(k => IG(k)); IM.q = ''; IM.prq = '';
  if (IM.per && !(D.persons[1].some(x => x.id === IM.per) || arr(ST.persons).some(x => x && x.id === IM.per))) IM.per = null;
})();
function saveIM() { ST.im = IM; save(); }
function kindOf(S) { return (S || IM.s).kind || 'kp'; }
function isPerson(S) { return PKS.includes(kindOf(S)); }
const CARE = new Set(D.care[0]), CARENG = D.care[1], COS = new Set(D.care[2] || []), ALIAS = D.alias || {};
function careW(S) { const kd = kindOf(S), g = IG('wtheme'); return PKS.includes(kd) && arr((S || IM.s).wtheme).some(x => CARE.has(x) && !(kd === 'km' && g.fo && g.fo.includes(x)) && !(kd === 'kf' && g.mo && g.mo.includes(x))); }
function isCare(S) { return careW(S) || (PKS.includes(kindOf(S)) && arr((S || IM.s).bg).some(x => CARE.has(x))); }
function careNGLabs(S) { const L = []; Object.entries(CARENG).forEach(([k, ids]) => { const g = IG(k); arr(S[k]).forEach(x => { if (ids.includes(x)) { const o = g && g.opts.find(y => y[0] === x); if (o) L.push(o[1]); } }); }); return L; }
function careNGNote(g, S) {
  let h = '';
  if (g.k === 'wtheme' && careNG(S)) h += `<p class="note gnote">水着や一部の衣装（うすく出ているもの）は、「${careNGLabs(S).map(esc).join('」「')}」と一緒には選べません。選ぶと「${careNGLabs(S).map(esc).join('」「')}」をはずします。</p>`;
  if (CARENG[g.k] && careW(S)) { const hid = CARENG[g.k].map(x => (g.opts.find(o => o[0] === x) || [])[1]).filter(Boolean); if (hid.length) h += `<p class="note gnote">「${hid.map(esc).join('」「')}」は、水着や一部の衣装と一緒には選べません。選ぶと、服装のテーマの「${careWLabs(S).map(esc).join('」「')}」をはずします。</p>`; }
  return h;
}
/* 下からの角度：真下から・地面すれすれは、スカート・ワンピース・一部の衣装と組み合わせない。人物を下から撮るときは、品のある写り方の文を入れる */
const LOWH = D.low[0], LOWS = D.low[1], VLOW = D.low[2], LOWSK = D.low[3], LOWHV = ['va_below', 'va_ground'];
function lowSkLabs(S) { const L = []; Object.entries(LOWSK).forEach(([k, ids]) => { const g = IG(k); arr(S[k]).forEach(x => { if (ids.includes(x)) { const o = g && g.opts.find(y => y[0] === x); if (o) L.push(o[1]); } }); }); return L; }
function lowSkOff(S1) { Object.entries(LOWSK).forEach(([k, ids]) => { const G2 = IG(k); if (!G2) return; if (G2.one) { if (ids.includes(S1[k])) delete S1[k]; } else { const v = arr(S1[k]).filter(x => !ids.includes(x)); if (v.length) S1[k] = v; else delete S1[k]; } }); }
function lowMod(S) { S = S || IM.s; return isPerson(S) && (LOWH.concat(LOWS)).includes(S.angle) && optOK(IG('angle'), S.angle, kindOf(S), S); }
function vlowMod(S) { S = S || VD.s; return isPerson(S) && VLOW.includes(S.vangle); }
const LOW_JA = '下から撮るときも、品のある写り方にし、スカートや服の中は写さない。';
const LOW_EN = 'Keep the low angle tasteful and modest, never showing anything under skirts or clothing.';
function careNG(S) { return Object.entries(CARENG).some(([k, ids]) => arr(S[k]).some(x => ids.includes(x))); }
/* 選択肢は、いつも同じ所に出す。いまの組み合わせで使えないものは、うすく出して理由を書く（optWhy）。
   直せるもの（fix）は、選ぶと、ぶつかる方をはずしてから選ぶ。出力やおまかせには optOK（使えるものだけ）を使う */
function careWLabs(S) { const g = IG('wtheme'); return arr(S.wtheme).filter(x => CARE.has(x)).map(x => (g.opts.find(o => o[0] === x) || [])[1]).filter(Boolean); }
function optWhy(g, id, kd, S) {
  const S0 = S || IM.s;
  if (g.k === 'wtheme' && CARE.has(id) && !arr(S0.wtheme).includes(id) && careNG(S0)) {
    const L = careNGLabs(S0);
    return { lab: '組み合わせ', msg: `「${L.join('」「')}」と一緒には選べません。選ぶと「${L.join('」「')}」をはずします。`, fix: S1 => { Object.entries(CARENG).forEach(([k, ids]) => { const G2 = IG(k); if (!G2) return; if (G2.one) { if (ids.includes(S1[k])) delete S1[k]; } else { const v = arr(S1[k]).filter(x => !ids.includes(x)); if (v.length) S1[k] = v; else delete S1[k]; } }); return `「${L.join('」「')}」をはずして`; } };
  }
  if (CARENG[g.k] && CARENG[g.k].includes(id) && careW(S0)) {
    const L = careWLabs(S0);
    return { lab: '組み合わせ', msg: `「${L.join('」「')}」と一緒には選べません。選ぶと「${L.join('」「')}」をはずします。`, fix: S1 => { const v = arr(S1.wtheme).filter(x => !CARE.has(x)); if (IG('wtheme').one || !v.length) delete S1.wtheme; else S1.wtheme = v; return `「${L.join('」「')}」をはずして`; } };
  }
  if (PKS.includes(kd) && (g.k === 'angle' && LOWH.includes(id) || g.k === 'vangle' && LOWHV.includes(id)) && lowSkLabs(S0).length) {
    const L = lowSkLabs(S0);
    return { lab: '組み合わせ', msg: `「${L.join('」「')}」と一緒には選べません（服の中が写りやすい角度のため）。選ぶと「${L.join('」「')}」をはずします。`, fix: S1 => { lowSkOff(S1); return `「${L.join('」「')}」をはずして`; } };
  }
  if (PKS.includes(kd) && LOWSK[g.k] && LOWSK[g.k].includes(id) && !arr(S0[g.k]).includes(id) && (LOWH.includes(S0.angle) || LOWHV.includes(S0.vangle))) {
    const V = LOWHV.includes(S0.vangle), ak = V ? 'vangle' : 'angle', a = (VG(ak).opts.find(o => o[0] === S0[ak]) || [])[1], to = V ? ['va_low', '下から'] : ['v_low', '下から（あおり）'];
    return { lab: '組み合わせ', msg: `カメラの角度「${a}」と一緒には選べません（服の中が写りやすい角度のため）。選ぶと、角度を「${to[1]}」に変えます。`, fix: S1 => { S1[ak] = to[0]; return `角度を「${to[1]}」に変えて`; } };
  }
  if (kd === 'km' && g.fo && g.fo.includes(id)) return { lab: '女性向け', msg: '女性向けの選択肢です。上の「何を作る」を「女性」か「人物」にすると選べます。' };
  if (kd === 'kf' && g.mo && g.mo.includes(id)) return { lab: '男性向け', msg: '男性向けの選択肢です。上の「何を作る」を「男性」か「人物」にすると選べます。' };
  if (!PKS.includes(kd) && PONLY[g.k] && PONLY[g.k].includes(id)) return { lab: '人物のとき', msg: '人物を写すときの選択肢です。上の「何を作る」を人物にすると選べます。' };
  if (g.k === 'shot' && !PKS.includes(kd) && !OBJSHOT[id]) return { lab: '人物のとき', msg: '人物を写すときの選択肢です。上の「何を作る」を人物にすると選べます。' };
  return null;
}
function optOK(g, id, kd, S) { return !optWhy(g, id, kd, S); }
/* 項目（グループ）は、「何を作る」で決まる組み合わせの中では、いつも出す（gVis）。いま効かない項目は理由を書く（gWhy） */
function gVis(g, S) { S = S || IM.s; return !!g && g.k !== 'kind' && !(g.on && !g.on.includes(kindOf(S))); }
function gWhy(g, S, ns) {
  S = S || (ns === 'v' ? VD.s : IM.s);
  if (!gVis(g, S) || gShown(g, S, ns)) return null;
  const GG = ns === 'v' ? VG : IG;
  if (g.when) {
    const miss = Object.entries(g.when).find(([k, ids]) => !arr(S[k]).some(x => ids.includes(x)));
    if (miss) {
      const [k, ids] = miss, G2 = GG(k), labs = ids.map(x => (G2.opts.find(o => o[0] === x) || [])[1]).filter(Boolean);
      return { msg: `「${G2.t}」が「${labs.join('」「')}」のときに使う項目です。ここで選ぶと「${G2.t}」を「${labs[0]}」にします。`, fix: S1 => { if (G2.one) S1[k] = ids[0]; else S1[k] = Array.from(new Set(arr(S1[k]).concat([ids[0]]))); return `「${G2.t}」を「${labs[0]}」にして`; } };
    }
  }
  if (ns !== 'v') {
    if (g.k === 'font' || g.k === 'textcol' || g.k === 'textpos') return { msg: '「入れる文字」を書いたときに効きます。先に選んでおけます。', soft: true };
    if (IM.md === 'ref') {
      if (REFSUBJ.includes(g.k) || g.k === 'sheet') return { msg: '「添付画像をもとに作る」では、写っているものは1枚目の画像のままです。変えるときは、上の「作り方」を「新しく作る」にします。', block: true };
      if (g.kp && refKeep().includes(g.kp)) return { msg: '添付画像のままにしている項目です。ここで選ぶと、上の「変えないもの」や添付の画像からはずして、選んだものに変えます。', fix: () => { IM.ref.keep = arr(IM.ref.keep).filter(x => x !== g.kp); IM.ref.imgs = arr(IM.ref.imgs).filter(i => { const r = D.imgref[0].find(x => x[0] === i); return !(r && r[4] === g.kp); }); return '添付画像のままにするのをやめて'; } };
    }
  }
  return null;
}
function optChip(g, o, sel, kd, S, at) {
  const w = optWhy(g, o[0], kd, S), on = sel.includes(o[0]), r = w ? o : optRow(g, o, kd), en = ENSHOW ? `<span class="oen">${esc(r[3] || '')}</span>` : '';
  return `<button class="chip sm opt${w ? ' off' : ''}" data-${at}="${g.k}:${o[0]}" aria-pressed="${on}"${w && !w.fix && !on ? ' aria-disabled="true"' : ''}${w ? ` title="${esc(w.msg)}"` : ''}>${esc(r[1])}${NWB(o[0])}${w ? `<span class="why">${esc(w.lab)}</span>` : ''}${en}</button>`;
}
let ENSHOW = false;
function enToggle() { return `<div class="entog"><button class="chip sm" data-enshow="1" aria-pressed="${ENSHOW}">英語の言い方も出す</button><span class="mut">選択肢の下に、プロンプトで使う英語を小さく出します（覚えるのに便利）</span></div>`; }
try { ENSHOW = localStorage.getItem('ai_enshow') === '1'; } catch (e) {}
function optRow(g, o, kd) { if (g.k === 'shot' && !PKS.includes(kd) && OBJSHOT[o[0]]) return [o[0]].concat(OBJSHOT[o[0]]); return o; }
function gOpts(g, S) { const kd = kindOf(S); return g.opts.filter(o => optOK(g, o[0], kd, S)).map(o => optRow(g, o, kd)); }
function refKeep() {
  if (IM.md !== 'ref') return [];
  const P = isPerson(), ks = arr(IM.ref.keep).filter(k => { const r = D.imgref[1].find(x => x[0] === k); return r && (!r[4] || P); });
  arr(IM.ref.imgs).forEach(i => { const r = D.imgref[0].find(x => x[0] === i); if (r) ks.push(r[4]); });
  return ks;
}
function gShown(g, S, ns) {
  S = S || IM.s;
  if (!g || g.k === 'kind') return false;
  if (g.on && !g.on.includes(kindOf(S))) return false;
  if (g.when) { for (const k in g.when) { if (!arr(S[k]).some(x => g.when[k].includes(x))) return false; } }
  if (ns !== 'v') {
    if ((g.k === 'font' || g.k === 'textcol' || g.k === 'textpos') && !(IM.f.text || '').trim()) return false;
    if (IM.md === 'ref') { if (REFSUBJ.includes(g.k) || g.k === 'sheet') return false; if (g.kp && refKeep().includes(g.kp)) return false; }
  }
  return true;
}
function selO(k, S) { S = S || IM.s; const g = IG(k); if (!g || !g.opts || !gShown(g, S)) return []; const kd = kindOf(S); return arr(S[k]).map(id => g.opts.find(o => o[0] === id)).filter(o => o && optOK(g, o[0], kd, S)).map(o => optRow(g, o, kd)); }
function one(k, i) { const o = selO(k)[0]; return o ? (o[i] || '') : ''; }
function many(k, i) { return selO(k).map(o => o[i]).filter(Boolean); }
function fr(k) { const g = IG(k); if (!g || !gShown(g)) return ''; return (IM.f[k] || '').trim(); }
const IMH = [];
function imPush() { IMH.push(JSON.stringify({ s: IM.s, f: IM.f })); if (IMH.length > 40) IMH.shift(); }
function imSteps() { return D.imgsteps.filter(st => st[2].some(k => gVis(IG(k)))); }
function imUIGroups() { return imSteps().flatMap(st => st[2]).map(IG).filter(g => gVis(g)); }
function imAllGroups() { return imSteps().flatMap(st => st[2]).map(IG).filter(g => gShown(g)); }
function imCount() { let n = 0, all = 0; imAllGroups().forEach(g => { all++; if (g.free !== undefined ? (IM.f[g.k] || '').trim() : selO(g.k).length) n++; }); return [n, all]; }
const NORND = ['vavoid', 'vreal', 'vlen', 'vres', 'vcut', 'vaudio', 'vfx'];
function randomStep(groups, S, lk) {
  const LK = arr(lk);
  groups.forEach(g => {
    if (!g.opts || g.rnd === false || g.k === 'kind' || NORND.includes(g.k) || LK.includes(g.k)) return;
    const os = g.opts.filter(o => optOK(g, o[0], kindOf(S), S) && o[2] !== '' && !CARE.has(o[0]) && !(isPerson(S) && (LOWH.includes(o[0]) || VLOW.includes(o[0]) && o[0] !== 'va_low')));
    if (!os.length) return;
    const o = os[Math.floor(Math.random() * os.length)][0];
    if (g.one) S[g.k] = o; else if (Math.random() < .6) S[g.k] = [o]; else delete S[g.k];
  });
}
/* ---------- 文を組み立てる ---------- */
const cap = s => s ? s[0].toUpperCase() + s.slice(1) : s;
const an = w => /^[aeiou]/i.test(w) ? 'an' : 'a';
function ratio() { const s = selO('ar')[0]; return s ? s[5] : ''; }
function arLabel() { const s = selO('ar')[0]; return s ? s[1].replace(/（.*/, '') : ''; }
function tagSplit(t) { const i = (t || '').indexOf('||'); return i < 0 ? [t || '', ''] : [t.slice(0, i), t.slice(i + 2)]; }
function imEntries() {
  const E = [];
  imAllGroups().forEach(g => {
    if (g.subj || g.sec === '-' || !g.sec) return;
    if (g.free !== undefined) { const v = fr(g.k); if (v) E.push({ g, ja: [v], en: [v], tag: [v], neg: [] }); return; }
    const os = selO(g.k).filter(o => o[2] || o[3]); if (!os.length) return;
    const tg = os.map(o => tagSplit(o[4])[0]).filter(Boolean), ng = os.map(o => tagSplit(o[4])[1]).filter(Boolean);
    E.push({ g, ja: os.map(o => o[2]).filter(Boolean), en: os.map(o => o[3]).filter(Boolean), tag: g.k === 'avoid' ? [] : tg, neg: g.k === 'avoid' ? tg : ng });
  });
  return E;
}
function bySec(E) { const M = {}; E.forEach(e => { (M[e.g.sec] = M[e.g.sec] || []).push(e); }); return M; }
function secJa(M) {
  const out = [];
  D.imgsecs.forEach(([k, pre, , , jj]) => {
    const L = M[k]; if (!L) return;
    const merged = [], own = []; L.forEach(e => { if (e.g.own) own.push(`${e.g.jp || ''}${e.ja.join(e.g.jj || '、')}。`); else merged.push(...e.ja); });
    if (merged.length) out.push(jj === '。' ? merged.map(x => x + '。').join('') : `${pre}${merged.join('、')}。`);
    out.push(...own);
  });
  return out;
}
function secEn(M) {
  const out = [];
  D.imgsecs.forEach(([k, , lab]) => {
    const L = M[k]; if (!L) return;
    const merged = [], own = []; L.forEach(e => { if (e.g.own && e.g.ep) own.push(`${e.g.ep}: ${e.en.join(e.g.jj === 'と' ? ' and ' : ', ')}.`); else merged.push(...e.en); });
    if (merged.length) out.push(`${lab}: ${merged.join(', ')}.`);
    out.push(...own);
  });
  return out;
}
function secHead(M) {
  const out = [];
  D.imgsecs.forEach(([k, , , hd]) => {
    const L = M[k]; if (!L) return;
    const parts = L.filter(e => !(e.g.own && e.g.jp)).map(e => e.ja.join(e.g.hj || '、')).concat(L.filter(e => e.g.own && e.g.jp).map(e => `${e.g.hl || e.g.jp.replace(/は、$/, '')}：${e.ja.join('・')}`));
    out.push(`【${hd}】${parts.join('／')}`);
  });
  return out;
}
function subjJa() {
  const kd = kindOf(), w = fr('what'), bg = one('bg', 2), R = IM.md === 'ref';
  const wp = w ? `（${w}）` : '';
  if (PKS.includes(kd)) {
    const who = R ? '1枚目の画像の人物' : `${one('rel', 2)}${one('num', 2) || '1人の'}${one('age', 2)}${one('region', 2)}${kd === 'kf' ? '女性' : kd === 'km' ? '男性' : '人物'}`;
    const L = [bg && bg + 'で', one('pose', 2)].filter(Boolean);
    return L.length ? `${who}${wp}が、${L.join('、')}${one('pose', 2) ? '' : 'にいる'}。`.replace('でにいる', 'にいる') : `${who}${wp}。`;
  }
  if (kd === 'ka') {
    const who = R ? '1枚目の画像の動物' : `${one('anum', 2)}${one('aage', 2)}${one('dogb', 2) || one('catb', 2) || one('ani', 2) || '動物'}`;
    const L = [bg && bg + 'で', one('apose', 2)].filter(Boolean);
    return L.length ? `${who}${wp}が、${L.join('、')}${one('apose', 2) ? '' : 'にいる'}。`.replace('でにいる', 'にいる') : `${who}${wp}。`;
  }
  if (kd === 'kv') {
    const who = R ? '1枚目の画像の乗り物' : `${one('vera', 2)}${one('veh', 2) || '乗り物'}`;
    const L = [bg && bg + 'で', one('vhmove', 2)].filter(Boolean);
    return L.length ? `${who}${wp}が、${L.join('、')}${one('vhmove', 2) ? '' : 'にある'}。`.replace('でにある', 'にある') : `${who}${wp}。`;
  }
  if (kd === 'kcr') { const who = R ? '1枚目の画像の生き物' : (one('crtype', 2) || '空想の生き物'); return `${who}${wp}が、${bg ? bg + 'に' : ''}いる。`; }
  if (kd === 'kland') { const t = R ? '1枚目の画像の場所' : (one('terrain', 2) || w || '自然'); return `${t}${t !== w ? wp : ''}の風景。`; }
  if (kd === 'karch') { const t = R ? '1枚目の画像の建物' : (one('btype', 2) || w || '建物'); return `${t}${t !== w ? wp : ''}。`; }
  if (kd === 'kdiag') { const t = R ? '1枚目の画像の図' : (one('dtype', 2) || '図解'); return `${w || '〔テーマ〕'}を説明する、${t}。`; }
  const nm = R ? `1枚目の画像の${KN2[kd]}` : kd === 'kfood' ? (one('fdish', 2) || w || '料理') : kd === 'kobj' ? (one('otype', 2) || w || '商品') : `${one('pstate', 2)}${one('plant', 2) || w || '植物'}`;
  return `主題は${nm}${nm.includes(w) ? '' : wp}。${bg ? `場所は${bg}。` : ''}`;
}
function bgAt(bg) { return /^(under|above|by|inside|in |in front|on |at |among|near|beside|along|across|through|underwater)/.test(bg) ? ' ' + bg : ` ${/background$/.test(bg) ? 'against' : 'in'} ${bg}`; }
function plural(base, n) { const pl = { woman: 'women', man: 'men', person: 'people' }[base] || base + 's'; return { n2: 'two ' + pl, n3: 'a small group of three or four ' + pl, n5: 'a large group of ' + pl }[n] || base; }
function subjEn() {
  const kd = kindOf(), w = fr('what'), bg = one('bg', 3), R = IM.md === 'ref';
  const wp = w ? ` (${w})` : '', at = bg ? bgAt(bg) : '';
  if (PKS.includes(kd)) {
    if (R) return `the same person as in Image 1${wp}${one('pose', 3) ? ', ' + one('pose', 3) : ''}${at}`;
    const base = kd === 'kf' ? 'woman' : kd === 'km' ? 'man' : 'person', n = IM.s.num || 'n1', rg = one('region', 3);
    let s = n === 'n1' ? `${an(rg || base)} ${rg ? rg + ' ' : ''}${base}` : plural(base, n).replace(/(women|men|people)$/, (rg ? rg + ' ' : '') + '$1');
    if (one('age', 3)) s += ' ' + one('age', 3).replace('their', n === 'n1' ? (kd === 'kf' ? 'her' : kd === 'km' ? 'his' : 'their') : 'their');
    if (one('rel', 3)) s += ` (${one('rel', 3)})`;
    return s + wp + (one('pose', 3) ? ', ' + one('pose', 3) : '') + at;
  }
  if (kd === 'ka') {
    if (R) return `the same animal as in Image 1${wp}${one('apose', 3) ? ', ' + one('apose', 3) : ''}${at}`;
    const nm = one('dogb', 3) || one('catb', 3) || one('ani', 3) || 'animal', ag = one('aage', 3), n = IM.s.anum;
    const core = `${ag ? ag + ' ' : ''}${nm}`;
    const pl = x => /(fish|sheep|deer|Inu)$/.test(x) ? x : /(s|x|ch|sh)$/.test(x) ? x + 'es' : x + 's';
    const head = n === 'an2' ? `two ${pl(core)}` : n === 'an3' ? `a ${nm} parent with its young` : n === 'anm' ? `a group of ${pl(core)}` : `${an(core)} ${core}`;
    return head + wp + (one('apose', 3) ? ', ' + one('apose', 3) : '') + at;
  }
  if (kd === 'kv') {
    if (R) return `the same vehicle as in Image 1${wp}${one('vhmove', 3) ? ', ' + one('vhmove', 3) : ''}${at}`;
    const core = `${one('vera', 3) ? one('vera', 3) + ' ' : ''}${one('veh', 3) || 'vehicle'}`;
    return `${an(core)} ${core}${wp}${one('vhmove', 3) ? ', ' + one('vhmove', 3) : ''}${at}`;
  }
  if (R) return `the same ${KN2E[kd]} as in Image 1${wp}${at}`;
  if (kd === 'kcr') { const c = one('crtype', 3) || 'imaginary creature'; return `${an(c)} ${c}${wp}${at}`; }
  if (kd === 'kland') return `${one('terrain', 3) || w || 'a natural landscape'}${one('terrain', 3) ? wp : ''}`;
  if (kd === 'karch') return `${one('btype', 3) || w || 'a building'}${one('btype', 3) ? wp : ''}`;
  if (kd === 'kdiag') return `${one('dtype', 3) || 'a diagram'} explaining ${w || '[topic]'}`;
  if (kd === 'kfood') return `${one('fdish', 3) || w || 'a dish'}${one('fdish', 3) ? wp : ''}${at}`;
  if (kd === 'kobj') return `${one('otype', 3) || w || 'a product'}${one('otype', 3) ? wp : ''}${at}`;
  return `${one('plant', 3) || w || 'a plant'}${one('pstate', 3) ? ' ' + one('pstate', 3) : ''}${one('plant', 3) ? wp : ''}${at}`;
}
function subjTags() {
  const kd = kindOf(), T = [];
  const add = k => many(k, 4).forEach(t => { const x = tagSplit(t)[0]; if (x) T.push(x); });
  if (PKS.includes(kd)) { if (IM.md !== 'ref') { add('num'); add('rel'); add('age'); add('region'); T.push(kd === 'kf' ? (IM.s.num && IM.s.num !== 'n1' ? 'women' : 'woman') : kd === 'km' ? (IM.s.num && IM.s.num !== 'n1' ? 'men' : 'man') : 'person'); } add('pose'); }
  else if (kd === 'ka') { ['anum', 'aage', 'ani', 'dogb', 'catb', 'apose'].forEach(add); }
  else if (kd === 'kv') { ['vera', 'veh', 'vhmove'].forEach(add); }
  else { T.push(IG('kind').opts.find(o => o[0] === kd)[4]); ['fdish', 'otype', 'plant', 'pstate', 'terrain', 'btype', 'crtype', 'dtype'].forEach(add); }
  const w = fr('what'); if (w) T.push(w);
  add('bg');
  return T;
}
/* ---------- 添付画像をもとに作る ---------- */
function refList() {
  const kd = kindOf(), P = isPerson();
  const L = [{ n: 1, key: 'main', ja: P ? 'もとにする人物（キャラクター）' : `もとにする${KN2[kd]}`, en: P ? 'the person (character) to keep' : `the ${KN2E[kd]} to keep` }];
  D.imgref[0].forEach(r => { if (arr(IM.ref.imgs).includes(r[0]) && (P || r[0] !== 'o')) L.push({ n: L.length + 1, key: r[0], ja: r[2], en: r[3] }); });
  return L;
}
function refKeepItems() { const P = isPerson(); return D.imgref[1].filter(r => arr(IM.ref.keep).includes(r[0]) && (!r[4] || P)); }
function refJa() {
  const kd = kindOf(), nm = KN2[kd], L = refList(), keep = refKeepItems();
  const s = ['添付した画像の使い方：' + L.map(x => `${x.n}枚目は${x.ja}`).join('、') + '。'];
  s.push(`1枚目の${nm}と同じ${nm}で、新しい画像を作ってください。`);
  if (keep.length) s.push(`${keep.map(r => r[2]).join('、')}は、1枚目の画像のまま、まったく変えないでください。`);
  L.forEach(x => {
    if (x.key === 'o') s.push(`服は${x.n}枚目の服に替え、ポーズに合わせて自然に着せてください。`);
    if (x.key === 'ps') s.push(`ポーズは${x.n}枚目の見本と同じにしてください。`);
    if (x.key === 'b') s.push(`背景は${x.n}枚目の画像の場所にしてください。`);
    if (x.key === 'it') s.push(isPerson() ? `${x.n}枚目の小物を持たせてください。` : `${x.n}枚目の小物を、そばに置いてください。`);
    if (x.key === 's') s.push(`画風は${x.n}枚目の画像に合わせてください。`);
  });
  return s;
}
function refJaEnd() { return '光と影、色温度は、新しい場面に合わせて自然にそろえてください。指定していないアクセサリー・文字・ロゴは足さないでください。'; }
function refEn() {
  const kd = kindOf(), nm = KN2E[kd], L = refList(), keep = refKeepItems();
  const s = ['Inputs: ' + L.map(x => `Image ${x.n} is ${x.en}`).join('. ') + '.'];
  s.push(`Create a new image of the same ${nm} as in Image 1.`);
  if (keep.length) { const k = keep.map(r => r[3]); s.push(`Do not change the ${k.length > 1 ? k.slice(0, -1).join(', ') + ' or ' + k[k.length - 1] : k[0]} in any way.`); }
  L.forEach(x => {
    if (x.key === 'o') s.push(`Replace only the clothing with the outfit from Image ${x.n}, fitting the garments naturally to the pose.`);
    if (x.key === 'ps') s.push(`Match the pose shown in Image ${x.n}.`);
    if (x.key === 'b') s.push(`Use the location in Image ${x.n} as the background.`);
    if (x.key === 'it') s.push(isPerson() ? `Have them hold the prop from Image ${x.n}.` : `Place the prop from Image ${x.n} beside it.`);
    if (x.key === 's') s.push(`Match the art style of Image ${x.n}.`);
  });
  return s;
}
function refEnEnd() { return 'Match lighting, shadows and color temperature to the new scene. Do not add accessories, text, logos or watermarks that were not requested.'; }
/* ---------- いまある画像を直す・高画質にする ---------- */
function upItems(L, keys) { return L.filter(r => arr(keys).includes(r[0])); }
function buildUp() {
  const m = IM.mode, fx = upItems(D.imgup[0], IM.up.fix), kp = upItems(D.imgup[1], IM.up.keep), sz = (D.imgup[2].find(x => x[0] === IM.up.size) || [])[2] || '';
  if (m === 'sd') {
    const pos = ['same image, faithful restoration'].concat(fx.map(r => tagSplit(r[4])[0]).filter(Boolean)), neg = fx.map(r => tagSplit(r[4])[1]).filter(Boolean).concat(['changed face', 'extra objects', 'text']);
    return `Prompt:\n${pos.join(', ')}\n\nNegative prompt:\n${neg.join(', ')}\n\n（img2img に元の画像を入れ、変化の量〔denoising strength〕は小さめにして、アップスケーラーと組み合わせる。よく使われる方法で、道具によってちがいます）`;
  }
  if (m === 'gemen' || m === 'mj') {
    const s = ['Restore and enhance this image.'];
    fx.forEach(r => s.push(cap(r[3]) + '.'));
    if (kp.length) s.push(`Keep the ${kp.map(r => r[3]).join(', ')} exactly as in the original.`);
    s.push('Do not add new objects or text. Keep everything else the same.');
    if (sz && m === 'gemen') s.push(`Output at ${sz} resolution if available.`);
    const t = s.join(' ');
    if (m === 'mj') return `${t} --edit 〔画像のURL〕\n（Midjourney で作った画像なら、まず 4K のアップスケーラー〔V8.2・V9〕で大きくする。ほかの画像を直すときは、この文と --edit を使う）`;
    return t;
  }
  if (m === 'head') {
    const L = ['次の画像を、きれいに仕上げ直してください。', `【やること】${fx.map(r => r[2]).join('／') || 'おまかせ'}`];
    if (kp.length) L.push(`【変えないもの】${kp.map(r => r[2]).join('、')}（元の画像のまま）`);
    L.push('【注意】新しい物や文字は足さず、ほかの所はそのまま');
    if (sz) L.push(`【仕上がりの大きさ】${sz}（アプリや API で解像度を選べるときは、その設定で）`);
    return L.join('\n');
  }
  const s = ['この画像を、きれいに仕上げ直してください。'];
  fx.forEach(r => s.push(r[2] + '。'));
  if (kp.length) s.push(`${kp.map(r => r[2]).join('、')}は、元の画像のまま変えないでください。`);
  s.push('新しい物や文字は足さず、ほかの所はそのままにしてください。');
  if (sz) s.push(`仕上がりは${sz}の解像度で（アプリや API で解像度を選べるときは、その設定で）。`);
  return s.join('');
}
function buildEdit() {
  const m = IM.mode, part = IM.ed.part.trim() || '〔変えたい所〕', nw = IM.ed.nw.trim() || '〔新しい内容〕', keep = IM.ed.keep;
  if (m === 'gemen' || m === 'mj' || m === 'sd') {
    const t = `Edit this image: change only the ${part} to ${nw}.${keep.length ? ' Keep the following exactly as in the original: ' + keep.join(', ') + '.' : ''} Keep everything else the same. Match the original lighting direction and perspective so the change blends in naturally.`;
    const tail = m === 'mj' ? ' --edit 〔画像のURL〕\n（Web では画像を添付して「Edit with prompt」。変える所だけを書く）' : m === 'sd' ? '\n（Stable Diffusion 系では、変える所をぬって〔inpaint〕使う）' : '';
    return t + tail + '\n（日本語の欄は英語に直してから使ってください）';
  }
  if (m === 'head') return ['次の画像を直してください。', `【変える所】${part}`, `【どう変えるか】${nw}`, keep.length ? `【そのまま残すもの】${keep.join('、')}` : '', '【注意】ほかの所はそのまま。光の向きと遠近を元の画像に合わせて、自然になじむように'].filter(Boolean).join('\n');
  return `この画像の${part}だけを、${nw}に変えてください。${keep.length ? keep.join('・') + 'は、元の画像のまま変えないでください。' : ''}ほかの所も、そのままにしてください。光の向きと遠近を元の画像に合わせて、自然になじむようにしてください。`;
}
/* ---------- 新しく作る・添付画像をもとに作る ---------- */
function mjParams(neg) {
  const P = [];
  if (ratio()) P.push(`--ar ${ratio()}`);
  if (IM.mjo.raw) P.push('--raw');
  if (IM.mjo.st) P.push(`--stylize ${IM.mjo.st}`);
  if (IM.s.res === 'r2' || IM.s.res === 'r4') P.push('--hd');
  const no = neg.filter(x => !/hands|fingers|limbs|distorted|quality|blurry|face|eyes|asymmetr|symmetr|lighting|proportion|shadow|banding|exposed|noise|grain|oversharpen|lines/i.test(x));
  if (no.length) P.push(`--no ${Array.from(new Set(no)).slice(0, 8).join(', ')}`);
  if (IM.md === 'ref') P.push('--edit ' + refList().slice(0, 4).map(x => `〔${x.n}枚目の画像のURL〕`).join(' '));
  return P.join(' ');
}
const CARE_JA = '成人として描く。服は着くずさず上品に、肌の露出や体の線を強調しない、健全な表現にする。';
const CARE_EN = 'Depict a clearly adult person. Keep the outfit neat and tasteful, with a wholesome, non-sexualized presentation that does not emphasize skin or body shape.';
const CARE_NEG = ['nsfw', 'nudity', 'sexualized', 'childlike'];
function buildImage() {
  if (IM.md === 'edit') return buildEdit();
  if (IM.md === 'up') return buildUp();
  const m = IM.mode, R = IM.md === 'ref', E = imEntries(), M = bySec(E);
  const txt = fr('text'), ex = fr('extra');
  if (m === 'sd') {
    const pos = [one('purpose', 4), one('style', 4), one('shoot', 4)].filter(Boolean).concat(subjTags());
    E.forEach(e => pos.push(...e.tag));
    if (txt) pos.push(`text "${txt}"`, one('font', 4), one('textcol', 4), one('textpos', 4));
    if (ex) pos.push(ex);
    if (!E.some(e => e.g.k === 'qual')) pos.push('high quality', 'detailed');
    if (isCare()) pos.push('adult', 'tasteful', 'modest');
    if (lowMod()) pos.push('tasteful', 'modest');
    if (perNow()) pos.push('consistent character, same face');
    const neg = (isCare() ? CARE_NEG : []).concat(lowMod() ? ['upskirt', 'nsfw'] : []).concat(E.flatMap(e => e.neg)).concat(many('avoid', 4).length ? [] : ['lowres', 'blurry']).concat(isPerson() || ['ka', 'kcr'].includes(kindOf()) ? ['bad anatomy'] : []);
    const notes = [];
    if (ratio()) notes.push(`比 ${ratio()} は、生成の設定の幅と高さで指定`);
    if (IM.s.res === 'r2' || IM.s.res === 'r4') notes.push('高い解像度は、生成の設定の大きさや、アップスケーラー（hires.fix など）で');
    if (R) notes.push('添付画像は、IP-Adapter（顔・人物）や ControlNet（ポーズ）などの拡張機能で渡す。よく使われる方法で、道具によってちがいます');
    if (perNow()) notes.push('同じ人物にそろえるには、1枚目にできた画像を IP-Adapter（顔）などで渡すと、そろいやすい');
    notes.push('自由な欄は英語で書くと確実です');
    return `Prompt:\n${Array.from(new Set(pos.filter(Boolean))).join(', ')}\n\nNegative prompt:\n${Array.from(new Set(neg)).join(', ')}\n\n` + notes.map(x => `（${x}）`).join('\n');
  }
  if (m === 'gemen' || m === 'mj') {
    const s = [];
    if (R) s.push(...refEn());
    if (one('purpose', 3)) s.push(`Purpose: ${one('purpose', 3)}.`);
    const st = one('style', 3);
    s.push(`${cap(st || 'an image')} of ${subjEn()}.`);
    if (one('shoot', 3)) s.push(`Shoot it ${one('shoot', 3)}.`);
    s.push(...secEn(M));
    if (txt) s.push(`Include the exact text "${txt}"${one('font', 3) ? ' in ' + one('font', 3) : ''}${one('textcol', 3) ? ' ' + one('textcol', 3) : ''}${one('textpos', 3) ? ', ' + one('textpos', 3) : ''}, clearly legible, with no other text.`);
    if (ex) s.push(ex + (/[.。]$/.test(ex) ? '' : '.'));
    if (isCare()) s.push(CARE_EN);
    if (lowMod()) s.push(LOW_EN);
    if (perNow()) s.push(PER_EN);
    if (R) s.push(refEnEnd());
    if (m === 'gemen') { if (one('res', 3)) s.push(one('res', 3) + ' if available.'); if (ratio()) s.push(one('purpose', 3) ? `Aspect ratio ${ratio()}.` : `Aspect ratio ${ratio()} (for ${one('ar', 3)}).`); return s.join(' ') + '\n（日本語の欄は英語に直すと確実です）'; }
    return s.join(' ') + ' ' + mjParams((isCare() ? CARE_NEG : []).concat(lowMod() ? ['upskirt'] : [], E.flatMap(e => e.neg), many('avoid', 4))) + (R ? '\n（Web では画像を添付して「Edit with prompt」。参照は4枚まで）' : '');
  }
  if (m === 'head') {
    const L = [];
    if (R) { L.push(`【添付した画像】${refList().map(x => `${x.n}枚目：${x.ja}`).join('／')}`); const k = refKeepItems(); if (k.length) L.push(`【変えないもの】${k.map(r => r[2]).join('、')}（1枚目のまま）`); }
    if (one('purpose', 2)) L.push(`【用途】${one('purpose', 2)}`);
    if (one('style', 2)) L.push(`【画風】${one('style', 2)}`);
    if (one('shoot', 1)) L.push(`【撮影の種類】${one('shoot', 1)}（${one('shoot', 2)}）`);
    L.push(`【主題】${subjJa().replace(/^主題は/, '').replace(/。$/, '').replace(/。場所は/, '（場所：') + (/。場所は/.test(subjJa()) ? '）' : '')}`);
    L.push(...secHead(M));
    if (txt) { const tx = [one('font', 2) && '書体：' + one('font', 2), one('textcol', 2) && '色：' + one('textcol', 2), one('textpos', 2) && '位置：' + one('textpos', 2)].filter(Boolean); L.push(`【入れる文字】「${txt}」${tx.length ? '（' + tx.join('／') + '）' : ''}`); }
    if (ex) L.push(`【付け足し】${ex}`);
    if (isCare()) L.push(`【表現】${CARE_JA.replace(/。$/, '')}`);
    if (lowMod()) L.push(`【下からの角度】${LOW_JA.replace(/。$/, '')}`);
    if (perNow()) L.push(`【同じ人物】${PER_JA.replace(/。$/, '')}`);
    if (one('res', 1) && one('res', 2)) L.push(`【解像度】${one('res', 1)}`);
    if (ratio()) L.push(one('purpose', 2) ? `【比】${ratio()}` : `【用途と比】${arLabel()}・${ratio()}`);
    if (R) L.push('【注意】光と影は新しい場面に合わせる。指定していないアクセサリー・文字・ロゴは足さない');
    return (R ? '添付した画像をもとに、次の内容で画像を作ってください。\n' : '次の内容で画像を作ってください。\n') + L.join('\n');
  }
  const s = [];
  if (R) s.push(...refJa());
  if (one('purpose', 2)) s.push(`用途：${one('purpose', 2)}。`);
  if (one('style', 2)) s.push(`${one('style', 2)}。`);
  if (one('shoot', 2)) s.push(`${one('shoot', 2)}。`);
  s.push(subjJa());
  s.push(...secJa(M));
  if (txt) s.push(`画像の中に「${txt}」という文字を、${one('font', 2) || '読みやすい書体'}で入れる。${one('textcol', 2) ? '文字の色は' + one('textcol', 2) + '。' : ''}${one('textpos', 2) ? '文字は' + one('textpos', 2) + 'に置く。' : ''}はっきり読めるようにし、ほかの文字は入れない。`);
  if (ex) s.push(ex + (/[。.]$/.test(ex) ? '' : '。'));
  if (isCare()) s.push(CARE_JA);
  if (lowMod()) s.push(LOW_JA);
  if (perNow()) s.push(PER_JA);
  if (R) s.push(refJaEnd());
  if (one('res', 2)) s.push(`${one('res', 2)}（アプリや API で選べるときは、その設定で）。`);
  if (ratio()) s.push(one('purpose', 2) ? `画像の比は ${ratio()} で。` : `${arLabel()}に使うので、画像の比は ${ratio()} で。`);
  return s.join('').replace(/。。/g, '。').replace(/、、/g, '、');
}
function chkStep(ns, k) { const st = (ns === 'v' ? D.vidsteps : D.imgsteps).find(x => x[2].includes(k)); return st ? ns + ':' + st[0] + ':' + k : ''; }
function chkBox(ns, it) {
  const n = it.filter(x => x[0]).length, L = selItems(ns), off = L.filter(x => x.off).length, tips = [];
  if (L.length > 30) tips.push(`選んだものが多い（${L.length}個）と、AI が一部を落としやすくなります。大事なものから残すのも手です。`);
  if (off) tips.push(`いまの組み合わせでは効かない選択が ${off} 個あります。上の「選んだもの」で確かめられます。`);
  return `<div class="box chk"><div class="row"><b style="flex:1">プロンプトの点検</b><span class="score">決めた項目 ${n} / ${it.length}</span></div><ul class="chkl">${it.map(([ok, lab, hint, go]) => `<li class="${ok ? 'ok' : 'ng'}"><span class="cmk" aria-hidden="true">${ok ? '✓' : '・'}</span><span class="ctx"><b>${esc(lab)}</b>${ok ? '' : `<span class="chn">${esc(hint)}</span>`}</span>${!ok && go ? `<button class="gbtn" data-chkgo="${esc(go)}" aria-label="${esc(lab)}を選びに行く">選ぶ →</button>` : ''}</li>`).join('')}</ul>${tips.map(t => `<p class="note" style="margin:6px 0 0">${esc(t)}</p>`).join('')}</div>`;
}
function checkImage() {
  if (IM.md === 'edit') return `<p class="mut">直すときは、変える所を1つにしぼり、残すものをはっきり書くと、思わぬ所が変わりにくくなります。</p>`;
  if (IM.md === 'up') return `<p class="mut">変えないもの（顔立ち・構図など）を選んでおくと、高画質にするときに中身が変わりにくくなります。</p>`;
  const kd = kindOf(), P = isPerson();
  const main = { ka: 'ani', kv: 'veh', kfood: 'fdish', kobj: 'otype', kpl: 'plant', kland: 'terrain', karch: 'btype', kcr: 'crtype', kdiag: 'dtype' }[kd];
  const it = [[!!IM.s.style || refKeep().includes('style'), '画風', '決めると、毎回の見た目がそろいます。', chkStep('i', 'style')],
    [P ? !!(IM.s.pose || IM.s.wtheme || IM.s.job || IM.md === 'ref') : (IM.md === 'ref' || !!IM.s[main] || !!(IM.f.what || '').trim()), P ? '服装かポーズ' : '主題', P ? '服装かポーズを決めると、人物の印象がはっきりします。' : '何を写すか（料理名・物の種類など）を決めると、ねらいどおりになりやすくなります。', P ? chkStep('i', 'wtheme') : chkStep('i', main)],
    [!!(IM.s.bg || IM.s.obg || IM.s.terrain || IM.s.btype || kd === 'kdiag'), '場所・背景', '場所や背景を決めると、絵にまとまりが出ます。', chkStep('i', gVis(IG('bg')) ? 'bg' : 'obg')], [!!(IM.s.light || kd === 'kdiag'), '光', '光を決めると、写真らしさや雰囲気が上がります。', chkStep('i', 'light')],
    [!!(IM.s.shot || IM.s.angle || IM.s.lens || kd === 'kdiag'), 'カメラ', '写る範囲や角度を決めると、思った構図に近づきます。', chkStep('i', 'shot')], [!!IM.s.ar, '用途と比', '使う場所（SNS・資料など）に合わせて、縦長・横長を決めます。', chkStep('i', 'ar')]];
  return chkBox('i', it) + cfHTML(imConflicts());
}
function cfHTML(cf) { return cf.length ? `<div class="box warn" style="margin-top:6px"><b>気になる組み合わせ</b><ul style="margin:4px 0 0;padding-left:1.2em">${cf.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>` : ''; }
function imConflicts(S0) {
  const S = S0 || IM.s, has = k => arr(S[k]).length > 0, is = (k, ids) => arr(S[k]).some(x => ids.includes(x)), out = [];
  if (!isPerson(S)) return out;
  if (is('facing', ['fc_back']) && (is('gaze', ['gz_cam']) || has('expr'))) out.push('後ろ姿だと、表情や目線は写りません。「振り返る」にするか、表情・目線を外すと伝わりやすくなります。');
  if (is('shot', ['c_detail', 'c_close', 'c_bust']) && (has('shoes') || has('bottom'))) out.push('顔や胸から上の構図だと、靴や下の服は写りません。見せたいなら「ひざから上」か「全身」にします。');
  if (is('season', ['se_sum', 'se_esu']) && is('outer', ['ot_down', 'ot_chester', 'ot_pea', 'ot_duffle', 'ot_mods', 'ot_quilt', 'ot_gown', 'ot_fleece'])) out.push('夏に冬のコートは、季節が合わず不自然に見えます。');
  if (is('time', ['t_night', 't_mid']) && is('light', ['l_hard', 'l_komore', 'l_shade', 'l_cloudy'])) out.push('夜に昼の光（強い日ざし・木もれ日など）を選んでいます。夜なら「暖かい電球」「月明かり」などが合います。');
  if (is('time', ['t_noon', 't_morn']) && is('light', ['l_moon', 'l_fire'])) out.push('朝や昼に、月明かり・花火の光を選んでいます。');
  const SW = [...COS].filter(x => x.startsWith('wt_sw_') && x !== 'wt_sw_wet');
  if (is('wtheme', SW) && (is('season', ['se_win']) || is('weather', ['we_snow']))) out.push('冬や雪の中で水着は不自然に見えます。季節を夏にするか、室内のプールにします。');
  if (is('wtheme', SW) && is('bg', ['b_office', 'b_meet', 'b_class', 'b_cowork', 'b_lobby', 'b_factory', 'b_ware', 'b_constr', 'b_lab', 'b_server', 'b_hosp', 'b_station', 'b_train', 'b_shrine', 'b_temple', 'b_chapel'])) out.push('水着と場所が合っていません。海辺・プール・リゾートなどにすると自然です。');
  if (is('phone', ['ph_facehide', 'ph_noface', 'ph_feet', 'ph_hand']) && (has('expr') || is('gaze', ['gz_cam']) || has('makeup'))) out.push('顔を隠す・写さない撮り方なので、表情や目線・メイクは写りません。');
  if (is('phone', ['ph_noface', 'ph_feet']) && is('shot', ['c_close', 'c_bust', 'c_detail'])) out.push('「顔なしのコーデ写真」「靴と足もと」は、構図を「全身」か何も選ばないにすると合います。');
  if (is('phone', ['ph_mirror', 'ph_mirrorfull', 'ph_elevator']) && is('facing', ['fc_back'])) out.push('鏡越しの自撮りで後ろ姿にすると、鏡に映る向きがわかりにくくなります。');
  if (is('wtheme', [...COS]) && has('job')) out.push('衣装・水着と、職業の服が両方入っています。どちらか一方にすると服がまざりません。');
  if (is('wtheme', [...COS]) && (has('dress') || has('bottom'))) out.push('衣装・水着と、ワンピースやボトムスの指定が重なっています。どちらかにすると伝わりやすくなります。');
  if (is('wtheme', SW.filter(x => x !== 'wt_sw_trunks' && x !== 'wt_sw_shorts')) && (has('top') || has('outer'))) out.push('水着の上にトップスや上着を選んでいます。はおるなら「水着とラッシュパーカー」「水着と T シャツ」も使えます。');
  if ((has('icol') || has('ipat')) && !(has('item') || has('acc') || has('hacc') || has('pcase'))) out.push('小物の色や柄は、「持ち物・小物」「身につけるもの」「髪飾り」「スマホケース」のどれかを選ぶと、何の色なのかが伝わります。');
  if (has('pcase') && !(is('item', ['i_phone']) || is('phone', ['ph_mirror', 'ph_mirrorfull', 'ph_elevator', 'ph_shopwin', 'ph_facehide', 'ph_hand', 'ph_stick']))) out.push('スマホケースは、スマホが写るとき（鏡越しの自撮り・手元だけ・持ち物のスマホなど）に写ります。');
  if (careW(S) && is('scene', ['sc_meet', 'sc_present', 'sc_train', 'sc_interview', 'sc_remote'])) out.push('仕事の場面と衣装が合っていません。衣装に合う場面を選ぶと伝わりやすくなります。');
  return out;
}
/* ---------- 画面 ---------- */
IM.step = IM.step || 'use';
function viewImage() {
  if (LASTVIEW !== 'prompt:image' && !KEEPSTEP.i) { IM.step = 'use'; IM.q = ''; }
  KEEPSTEP.i = false;
  let h = `<h2>画像のプロンプト</h2><p class="lead">項目をタップして選ぶと、プロンプトになります。左の段（1 用途と画風）から順に選び、「次へ」で右へ進みます。選ばなかった所は AI にまかせます。「固定」にした項目は、おまかせでも変わりません。</p>`;
  h += `<label class="f">作り方</label><div class="seg mode hs" role="group" aria-label="作り方">${[['new', '新しく作る'], ['ref', '添付画像をもとに作る'], ['edit', 'いまある画像を直す'], ['up', '高画質にする']].map(([k, l]) => `<button data-immd="${k}" aria-pressed="${IM.md === k}">${l}</button>`).join('')}</div>`;
  if (IM.md === 'edit') return h + editHTML() + imOut();
  if (IM.md === 'up') return h + upHTML() + imOut();
  h += `<label class="f">何を作る</label><div class="seg mode hs" role="group" aria-label="何を作る">${IG('kind').opts.map(o => `<button data-imkind="${o[0]}" aria-pressed="${kindOf() === o[0]}">${esc(o[1])}</button>`).join('')}</div>`;
  h += enToggle();
  if (IM.md === 'ref') h += refHTML();
  const steps = imSteps(); if (IM.step !== 'out' && !steps.some(x => x[0] === IM.step)) IM.step = steps[0][0];
  h += imBar() + `<div class="xbar osearch"><input type="search" id="imq" value="${esc(IM.q || '')}" placeholder="選択肢をさがす（例：ポニーテール）" aria-label="選択肢をさがす"></div>`;
  h += `<div id="istep">${imStepHTML()}</div>`;
  setTimeout(() => { tabsCenter('i'); showApplied(); }, 0);
  return h;
}
function imBar() { const [n] = imCount(); return `<div class="ipv" id="ipv"><div class="ipvrow"><button class="btn sm" data-copy="image">コピー</button><button class="btn sm ghost" data-imundo="1" ${IMH.length ? '' : 'disabled'}>もどす</button><button class="btn sm ghost" data-imrandall="1">全部おまかせ</button><button class="btn sm ghost" data-selshow="i" aria-expanded="${!!SELOPEN.i}" id="iselb">選んだもの<b class="cntb" id="icnt">${n}</b></button></div><div class="seg ist hs" role="group" aria-label="段" id="isteps">${stepTabs('i')}</div></div><div id="isel">${selHTML('i')}</div>`; }
const SELOPEN = { i: false, v: false };
function selItems(ns) {
  const V = ns === 'v', S = V ? VD.s : IM.s, F = V ? VD.f : IM.f, out = [];
  const groups = V ? vSteps().flatMap(st => st[2]).map(VG).filter(g => gVis(g, S)) : imUIGroups();
  groups.forEach(g => {
    const t = V && g.k === 'bg' ? '場所' : g.t.replace(/（いくつでも）/, ''), act = V ? vShown(g) : gShown(g);
    if (g.free !== undefined) { const v = (F[g.k] || '').trim(); if (v) out.push({ k: g.k, t, l: v.length > 18 ? v.slice(0, 18) + '…' : v, free: true, off: !act }); return; }
    const kd = kindOf(S);
    arr(S[g.k]).forEach(id => { const o = g.opts.find(x => x[0] === id); if (o) out.push({ k: g.k, id, t, l: o[1], off: !act || !optOK(g, id, kd, S) }); });
  });
  return out;
}
function selHTML(ns) {
  if (!SELOPEN[ns]) return '';
  const L = selItems(ns), V = ns === 'v';
  if (!L.length) return `<div class="box mini selp"><p class="mut" style="margin:0">まだ何も選んでいません。</p></div>`;
  return `<div class="box mini selp"><div class="row"><b style="flex:1">選んだもの（${L.length}）</b><span class="mut" style="font-size:calc(12px*var(--z))">タップで外す</span></div><div class="chips" style="margin-top:6px">${L.map(x => x.free ? `<button class="chip sm" data-${V ? 'vfclr' : 'imfclr'}="${x.k}" aria-label="${esc(x.t)}の「${esc(x.l)}」を外す"><span class="mut">${esc(x.t)}：</span>${esc(x.l)}${x.off ? '<span class="why">いまは効かない</span>' : ''} ×</button>` : `<button class="chip sm${x.off ? ' off' : ''}" data-${V ? 'vm' : 'im'}="${x.k}:${x.id}" aria-label="${esc(x.t)}の「${esc(x.l)}」を外す${x.off ? '（いまの組み合わせでは効かない）' : ''}"><span class="mut">${esc(x.t)}：</span>${esc(x.l)}${x.off ? '<span class="why">いまは効かない</span>' : ''} ×</button>`).join('')}</div>${L.some(x => x.off) ? '<p class="note" style="margin:6px 0 0">「いまは効かない」は、選んだままですが、いまの組み合わせではプロンプトに入りません。</p>' : ''}</div>`;
}
function stepCount(st, ns) {
  const V = ns === 'v', S = V ? VD.s : IM.s, F = V ? VD.f : IM.f;
  return st[2].map(V ? VG : IG).filter(g => g && (V ? vShown(g) : gShown(g))).filter(g => g.free !== undefined ? (F[g.k] || '').trim() : (V ? vSel(g.k).length : selO(g.k).length)).length;
}
function stepTabs(ns) {
  const V = ns === 'v', steps = V ? vSteps() : imSteps(), cur = V ? VD.step : IM.step, at = V ? 'vst' : 'ist';
  return steps.map(([k, t], i) => { const c = stepCount(steps[i], ns); return `<button data-${at}="${k}" aria-pressed="${cur === k}">${i + 1} ${esc(t)}<span class="bdg" id="${ns}b_${k}">${c || ''}</span></button>`; }).join('') + `<button data-${at}="out" aria-pressed="${cur === 'out'}">できあがり</button>`;
}
function updTabs(ns) {
  const V = ns === 'v', steps = V ? vSteps() : imSteps();
  steps.forEach(st => { const el = $('#' + ns + 'b_' + st[0]); if (el) el.textContent = stepCount(st, ns) || ''; });
  const p = $('#' + ns + 'sel'); if (p) p.innerHTML = selHTML(ns);
}
function refHTML() {
  const P = isPerson(), nm = KN2[kindOf()];
  let h = `<div class="box"><b>添付する画像</b><p class="note" style="margin:4px 0 6px">1枚目は、もとにする${P ? '人物・キャラクター' : nm}の画像です。ほかに添付するものを選びます。</p><div class="chips"><button class="chip sm" aria-pressed="true" disabled>1枚目：${P ? '人物・キャラクター' : esc(nm)}</button>${D.imgref[0].filter(r => P || r[0] !== 'o').map(r => `<button class="chip sm" data-imrimg="${r[0]}" aria-pressed="${arr(IM.ref.imgs).includes(r[0])}">${esc(r[1])}</button>`).join('')}</div>`;
  h += `<p class="lab">1枚目のまま変えないもの</p><div class="chips">${D.imgref[1].filter(r => !r[4] || P).map(r => `<button class="chip sm" data-imrkeep="${r[0]}" aria-pressed="${arr(IM.ref.keep).includes(r[0])}">${esc(r[1])}</button>`).join('')}</div>`;
  h += `<p class="note" style="margin:6px 0 0">変えないものと、見本の画像で決まる項目（服・ポーズ・背景など）は、下の段に出ません。変える所だけを選びます。添付できる枚数は道具でちがいます（Gemini は人物4〜5人・合わせて14枚まで、Midjourney の --edit は4枚まで）。</p>${P ? '<p class="note" style="margin:6px 0 0"><b>人物の画像は、自分で作った画像か、写っている本人から使ってよいと言われたものだけにします。</b>ほかの人の写真や投稿の画像をもとに、その人に似せた画像は作らないでください。</p>' : ''}</div>`;
  return h;
}
function editHTML() {
  let h = `<label class="f" for="ed_part">変えたい所</label><div class="chips" style="margin-bottom:6px">${D.imgedit[0].map(k => `<button class="chip sm" data-impart="${esc(k)}" aria-pressed="${IM.ed.part === k}">${esc(k)}</button>`).join('')}</div><input type="text" id="ed_part" value="${esc(IM.ed.part)}" placeholder="例：背景">`;
  h += `<label class="f" for="ed_nw">どう変えるか</label><input type="text" id="ed_nw" value="${esc(IM.ed.nw)}" placeholder="例：夕方の海辺">`;
  h += `<label class="f">そのまま残すもの</label><div class="chips">${D.imgedit[1].map(k => `<button class="chip sm" data-imkeep="${esc(k)}" aria-pressed="${IM.ed.keep.includes(k)}">${esc(k)}</button>`).join('')}</div>`;
  return h;
}
function upHTML() {
  let h = `<label class="f">直したいこと（いくつでも）</label><div class="chips">${D.imgup[0].map(r => `<button class="chip sm" data-imupf="${r[0]}" aria-pressed="${arr(IM.up.fix).includes(r[0])}">${esc(r[1])}</button>`).join('')}</div>`;
  h += `<label class="f">変えないもの</label><div class="chips">${D.imgup[1].map(r => `<button class="chip sm" data-imupk="${r[0]}" aria-pressed="${arr(IM.up.keep).includes(r[0])}">${esc(r[1])}</button>`).join('')}</div>`;
  h += `<label class="f">仕上がりの大きさ</label><div class="chips">${D.imgup[2].map(r => `<button class="chip sm" data-imups="${r[0]}" aria-pressed="${IM.up.size === r[0]}">${esc(r[1])}</button>`).join('')}</div><p class="note">解像度は、アプリや API の設定で選べるときは、そちらで決めます（Gemini は 1K・2K・4K）。Midjourney で作った画像は、4K のアップスケーラーが使えます（V8.2・V9）。</p>`;
  return h;
}
const YOMI = [['笑顔', 'えがお'], ['着物', 'きもの'], ['浴衣', 'ゆかた'], ['和服', 'わふく'], ['眼鏡', 'めがね'], ['猫', 'ねこ'], ['犬', 'いぬ'], ['鳥', 'とり'], ['魚', 'さかな'], ['花', 'はな'], ['桜', 'さくら'], ['雪', 'ゆき'], ['雨', 'あめ'], ['海', 'うみ'], ['山', 'やま'], ['空', 'そら'], ['星', 'ほし'], ['月', 'つき'], ['夜', 'よる'], ['朝', 'あさ'], ['春', 'はる'], ['夏', 'なつ'], ['秋', 'あき'], ['冬', 'ふゆ'], ['車', 'くるま'], ['服', 'ふく'], ['髪', 'かみ'], ['顔', 'かお'], ['祭', 'まつり'], ['傘', 'かさ'], ['靴', 'くつ'], ['帽子', 'ぼうし']];
const toHira = t => YOMI.reduce((a, [k, y]) => a.split(k).join(y), String(t || '').normalize('NFKC')).replace(/[\u30a1-\u30f6]/g, ch => String.fromCharCode(ch.charCodeAt(0) - 0x60)).toLowerCase().replace(/[\s　・（）()「」]/g, '');
function hit(text, q) { const T = toHira(text); return String(q || '').trim().split(/[\s　]+/).filter(Boolean).every(w => T.includes(toHira(w))); }
const GCAT = [['g_f', '女性', p => p.s.kind === 'kf'], ['g_m', '男性', p => p.s.kind === 'km'], ['g_cos', 'コスチューム・水着', p => PKS.includes(p.s.kind) && arr(p.s.wtheme).some(x => COS.has(x))], ['g_food', '料理・飲み物', p => p.s.kind === 'kfood'], ['g_veh', '乗り物', p => p.s.kind === 'kv'], ['g_ani', '動物', p => p.s.kind === 'ka']];
function myList(ns) { const L = arr(ns === 'v' ? ST.myvd : ST.myim); return L.filter(x => x && x.id && x.s && typeof x.s === 'object'); }
function presetCats(list, ns) { return [['my', 'マイセット', myList(ns)]].concat(GCAT.map(([k, l, f]) => [k, l, list.filter(f)]).filter(x => x[2].length), D.presetcats.map(([k, l]) => [k, l, list.filter(p => p.c === k)]).filter(x => x[2].length)); }
const PTXT = {};
function presetText(p, ns) {
  if (p.my) return p.name;
  if (PTXT[p.id]) return PTXT[p.id];
  const G = ns === 'v' ? VG : IG; let t = p.name;
  Object.entries(p.s).forEach(([k, v]) => { const g = G(k); if (g && g.opts) arr(v).forEach(id => { const o = g.opts.find(x => x[0] === id); if (o) t += '／' + o[1] + (ALIAS[id] ? '／' + ALIAS[id] : ''); }); });
  Object.values(p.f || {}).forEach(v => { t += '／' + v; });
  return (PTXT[p.id] = t);
}
function presetList(list, ns, cur) {
  const q = ((ns === 'v' ? VD.prq : IM.prq) || '').trim(), cats = presetCats(list, ns), my = myList(ns).map(x => Object.assign({ my: true }, x));
  const first = cats.find(x => x[0] !== 'my' || x[2].length) || cats[0];
  const c = cats.some(x => x[0] === cur) ? cur : first[0], pre = ns === 'v' ? 'vpre' : 'impre', ca = ns === 'v' ? 'vprc' : 'imprc', mya = ns === 'v' ? 'vmy' : 'immy';
  const L = q ? my.concat(list).filter(p => hit(presetText(p, ns), q)) : c === 'my' ? my : cats.find(x => x[0] === c)[2];
  const btn = p => setCard(p, ns, p.my ? mya : pre);
  let body;
  if (!q && c === 'my') body = my.length ? `<div class="setgrid">${my.map(p => `<div class="setw">${btn(p)}<button class="gbtn" data-${mya}del="${esc(p.id)}" aria-label="「${esc(p.name)}」を消す">消す</button></div>`).join('')}</div>` : '<p class="mut" style="margin:8px 0 0">まだありません。「できあがり」の画面で、いまの選び方に名前をつけて保存できます。</p>';
  else if (!L.length) body = '<p class="mut" style="margin:8px 0 0">見つかりませんでした。上の分類から選ぶこともできます。</p>';
  else body = q ? `<div class="setgrid">${L.map(btn).join('')}</div>` : setGrid(L, ns + c, btn, p => setOn(p, ns));
  return `<div class="ptabs hs" role="tablist" aria-label="セットの分類">${cats.map(([k, l, CL]) => `<button role="tab" data-${ca}="${k}" aria-selected="${!q && k === c}">${esc(l)}<span class="tn">${CL.length}</span></button>`).join('')}</div>` + (q ? `<p class="note" style="margin:6px 0 0">「${esc(q)}」のセット：${L.length}件</p>` : '') + body;
}
const SUMK = ['wtheme', 'job', 'fdish', 'veh', 'ani', 'otype', 'plant', 'terrain', 'btype', 'crtype', 'dtype', 'phone', 'scene', 'mvp', 'mvfood', 'mvv', 'bg', 'vstyle', 'style'];
const PREXP = {}, SETN = 6;
function setGrid(items, key, card, on) {
  const open = !!PREXP[key], many = items.length > SETN;
  const shown = !many || open ? items : items.filter((x, i) => i < SETN || on(x));
  return `<div class="setgrid">${shown.map(card).join('')}</div>` + (many ? `<button class="gbtn more" data-prexp="${esc(key)}" aria-expanded="${open}">${open ? 'たたむ' : `すべて見る（${items.length}）`}</button>` : '');
}
function setSum(p, ns) {
  const G = ns === 'v' ? VG : IG, labs = [];
  SUMK.forEach(k => { if (labs.length >= 3) return; const v = arr(p.s[k])[0]; const g = v && G(k); const o = g && g.opts && g.opts.find(x => x[0] === v); if (!o) return; const l = o[1].replace(/（[^）]*）/g, ''); if (!labs.some(x => x.includes(l) || l.includes(x)) && !p.name.includes(l)) labs.push(l); });
  const n = Object.keys(p.s).filter(k => k !== 'kind').length + Object.keys(p.f || {}).filter(k => (p.f[k] || '').trim()).length;
  return [n, labs.join('・')];
}
function setOn(p, ns) { const S = ns === 'v' ? VD.s : IM.s; return Object.entries(p.s).every(([k, v]) => JSON.stringify(arr(S[k]).slice().sort()) === JSON.stringify(arr(v).slice().sort())); }
function setCard(p, ns, attr, name) {
  const [n, sum] = setSum(p, ns);
  return `<button class="setb" data-${attr}="${esc(p.id)}" aria-pressed="${setOn(p, ns)}"><span class="setn">${p.my ? '★ ' : ''}${esc(name || p.name)}${p.my ? '' : NWB('p:' + p.id)}</span><span class="sets">${n}項目${sum ? '・' + esc(sum) : ''}</span></button>`;
}
function mySaveHTML(ns) {
  const n = myList(ns).length;
  return `<details class="box"${n ? '' : ' open'}><summary><b>マイセットに保存（${n} / 50）</b></summary><p class="note" style="margin:6px 0">いまの選び方に名前をつけて保存します。「おすすめセット」の「マイセット」から、いつでも呼び出せます。この端末の中だけに保存します。</p><div class="row" style="gap:6px;flex-wrap:nowrap"><input type="text" id="${ns}myname" maxlength="40" placeholder="名前（例：会社のプロフィール写真）" aria-label="マイセットの名前" style="flex:1;min-width:0"><button class="btn sm" data-${ns === 'v' ? 'vmy' : 'imy'}save="1">保存</button></div></details>`;
}
function presetBox(list, cur, catAttr, preAttr, title, ns) {
  const q = (ns === 'v' ? VD.prq : IM.prq) || '';
  return `<section class="imgsel pbox setbox" aria-label="${title}"><div class="sethead"><b>${title}</b><span class="setpill">まとめて入る</span></div><p class="note" style="margin:2px 0 8px">1回のタップで、いくつもの項目がまとめて入ります（${list.length}）。入れたあとで1つずつ変えられます。</p><input type="search" data-prq="${ns}" value="${esc(q)}" placeholder="セットをさがす（例：年賀状）" aria-label="おすすめセットをさがす"><div id="${ns}prl">${presetList(list, ns, cur)}</div></section>`;
}
const PARTT = { face: '人気の顔立ちのセット', hair: '人気の髪型のセット', wear: '人気のファッションのセット' };
function vPartKeys(step) { const st = D.imgsteps.find(x => x[0] === step), vk = vSteps().flatMap(x => x[2]); return st ? st[2].filter(k => vk.includes(k)) : []; }
function partList(step, ns) {
  const V = ns === 'v', S = V ? VD.s : IM.s, kd = kindOf(S);
  if (!PKS.includes(kd) || (!V && (IM.md === 'edit' || IM.md === 'up')) || (V && VD.how === 'edit')) return [];
  const vk = V ? vPartKeys(step) : null;
  return (D.partsets || []).filter(p => p.step === step && (!p.g || (p.g === 'f' && kd !== 'km') || (p.g === 'm' && kd !== 'kf')) && (!V || Object.keys(p.s).some(k => vk.includes(k))));
}
function partOn(p, ns) { const V = ns === 'v', S = V ? VD.s : IM.s, vk = V ? vPartKeys(p.step) : null; const E = Object.entries(p.s).filter(([k]) => !V || vk.includes(k)); return E.length > 0 && E.every(([k, v]) => JSON.stringify(arr(S[k]).slice().sort()) === JSON.stringify(arr(v).slice().sort())); }
function partSum(p, ns) { const V = ns === 'v', vk = V ? vPartKeys(p.step) : null, labs = []; Object.entries(p.s).forEach(([k, v]) => { if ((V && !vk.includes(k)) || labs.length >= 3) return; const g = IG(k), o = g && g.opts.find(x => x[0] === arr(v)[0]); if (!o) return; const l = o[1].replace(/（[^）]*）/g, ''); if (!p.name.includes(l) && !labs.some(x => x.includes(l) || l.includes(x))) labs.push(l); }); return labs.join('・'); }
function partHTML(step, ns) {
  const L = partList(step, ns); if (!L.length) return '';
  const kp = kindOf(ns === 'v' ? VD.s : IM.s) === 'kp', lab = p => p.name + (kp && p.g ? (p.g === 'f' ? '（女性）' : '（男性）') : '');
  return `<section class="imgsel setbox mini" aria-label="${PARTT[step]}"><div class="sethead"><b>${PARTT[step]}</b><span class="setpill">まとめて入る</span></div><p class="note" style="margin:2px 0 6px">${ns === 'v' ? (step === 'wear' ? '服と色' : '髪の長さと色') + 'だけ' : 'この段の項目だけ'}に、まとめて入ります（${L.length}）。よくある雰囲気の組み合わせで、実在の人に似せるものではありません。</p>${setGrid(L, 'part:' + (ns || 'i') + ':' + step, p => `<button class="setb" data-${ns === 'v' ? 'vpset' : 'impset'}="${p.id}" aria-pressed="${partOn(p, ns)}"><span class="setn">${esc(lab(p))}</span><span class="sets">${esc(partSum(p, ns))}</span></button>`, p => partOn(p, ns))}</section>`;
}
/* ---------- 同じ人物で作り続ける ---------- */
const PERK = D.persons[0], PERMAX = 30;
const PERX = D.persons[1].map(p => ({ id: p.id, name: p.name, kind: 'k' + p.g, s: p.s, ex: true }));
function perList() { return arr(ST.persons).filter(x => x && x.id && x.name && x.s && typeof x.s === 'object' && PKS.includes(x.kind)); }
function perFind(id) { return id ? (perList().find(x => x.id === id) || PERX.find(x => x.id === id) || null) : null; }
function perKeys(V) { if (!V) return PERK; const vk = vSteps().flatMap(x => x[2]); return PERK.filter(k => vk.includes(k)); }
function perAll(kd) { const ok = p => kd === 'kp' || p.kind === kd || p.kind === 'kp'; return perList().filter(ok).concat(PERX.filter(ok)); }
function perOn(p, S, V) { if (!p) return false; const ks = perKeys(V); return kindOf(S) === p.kind && ks.some(k => arr(p.s[k]).length) && ks.every(k => JSON.stringify(arr(S[k]).slice().sort()) === JSON.stringify(arr(p.s[k]).slice().sort())); }
function perSum(p, V) { const labs = []; ['age', 'hcol', 'hlen', 'hstyle', 'build', 'region', 'glasses', 'beard'].forEach(k => { if (labs.length >= 4 || (V && !perKeys(true).includes(k))) return; const g = IG(k), o = g && g.opts && g.opts.find(x => x[0] === arr(p.s[k])[0]); if (o && !(k === 'region' && o[0] === 'rg_jp') && !(k === 'beard' && o[0] === 'be_none')) { const l = o[1].replace(/（[^）]*）/g, ''); if (!p.name.includes(l)) labs.push(l); } }); return labs.join('・'); }
function perNow(V) { if (V ? (VD.how === 'edit' || !PKS.includes(kindOf(VD.s))) : (IM.md !== 'new' || !isPerson())) return null; const p = perFind(V ? VD.per : IM.per); return perOn(p, V ? VD.s : IM.s, V) ? p : null; }
function perBar(ns) {
  const V = ns === 'v', p = perFind(V ? VD.per : IM.per); if (!p) return ''; const on = perOn(p, V ? VD.s : IM.s, V), a = V ? 'v' : 'im';
  const btns = [on && !V ? `<button class="btn sm" data-impervary="1">服・表情・ポーズを変える</button>` : '', on && V && VD.how !== 'ref' ? `<button class="btn sm" data-vhow="ref">参照画像でそろえる</button>` : '',
    !on && !V && !p.ex ? `<button class="btn sm" data-impersave2="1">上書き保存</button>` : '', !on ? `<button class="btn sm ghost" data-${a}per="${esc(p.id)}">もとの人物にもどす</button>` : '', `<button class="btn sm ghost" data-${a}peroff="1">はずす</button>`].filter(Boolean).join('');
  return `<div class="perbar${on ? '' : ' off'}" role="status"><span class="pt">${on ? `人物「${esc(p.name)}」で作っています` : `「${esc(p.name)}」から、顔・髪・体を変えています`}</span><span class="row">${btns}</span></div>`;
}
function personHTML(ns) {
  const V = ns === 'v', S = V ? VD.s : IM.s, kd = kindOf(S);
  if (!PKS.includes(kd) || (V ? VD.how === 'edit' : IM.md !== 'new')) return '';
  const L = perAll(kd), cur = perFind(V ? VD.per : IM.per), a = V ? 'v' : 'im';
  const card = p => { const b = `<button class="setb" data-${a}per="${esc(p.id)}" aria-pressed="${perOn(p, S, V)}"><span class="setn">${p.ex ? '' : '★ '}${esc(p.name)}${kd === 'kp' && p.kind !== 'kp' ? (p.kind === 'kf' ? '（女性）' : '（男性）') : ''}</span><span class="sets">${esc(perSum(p, V))}</span></button>`; return p.ex || V ? b : `<div class="setw">${b}<button class="gbtn" data-perdel="${esc(p.id)}" aria-label="「${esc(p.name)}」を消す">消す</button></div>`; };
  let h = `<section class="imgsel setbox mini perbox" aria-label="同じ人物で作り続ける"><div class="sethead"><b>同じ人物で作り続ける</b><span class="setpill">顔・髪・体を固定</span></div>`;
  h += V ? `<p class="note" style="margin:2px 0 6px">画像で保存した人物も選べます。動画で入るのは、年代・顔立ち（地域）・体格・髪の長さと色だけです。顔までそろえるときは、作り方を「参照画像でそろえる」にして、画像で作った人物の画像を参照に入れます。参照に入れるのは、自分で作った画像だけにします。</p>`
    : `<p class="note" style="margin:2px 0 6px">人物を選ぶと、顔・髪・体の項目が入って「固定」になります。あとは服装や表情・ポーズ・場所だけを変えて、同じ人物で何枚も作れます。架空の人物のためのしくみで、実在の人に似せる使い方はしないでください。</p>`;
  h += perBar(ns) + `<p class="lab">${perList().some(p => L.includes(p)) ? '保存した人物（★）と、人物の例' : '人物の例'}（${L.length}）</p>` + setGrid(L, 'per:' + ns, card, p => !!cur && p.id === cur.id);
  if (!V) { const n = perList().length; h += `<details class="box" style="margin:8px 0 0"><summary><b>いまの顔・髪・体を、人物として保存（${n} / ${PERMAX}）</b></summary><p class="note" style="margin:6px 0">「人物」「顔」「髪」「メイク・肌」の段で選んだものを保存します。服装・表情・ポーズは保存しません。この端末の中だけに保存します。</p><div class="row" style="gap:6px;flex-wrap:nowrap"><input type="text" id="ipername" maxlength="30" placeholder="名前（例：架空のモデルA）" aria-label="人物の名前" style="flex:1;min-width:0"><button class="btn sm" data-impersave="1">保存</button></div></details>`; }
  return h + `</section>`;
}
function perApply(p, V) {
  const S = V ? VD.s : IM.s, ks = perKeys(V); if (V) vPush(); else imPush();
  if (PKS.includes(p.kind)) S.kind = p.kind;
  const ks2 = perKeys(V);
  PERK.forEach(k => delete S[k]);
  Object.entries(p.s).forEach(([k, v]) => { if (ks2.includes(k) && (V ? VG(k) : IG(k))) S[k] = Array.isArray(v) ? v.slice() : v; });
  if (V) { VD.per = p.id; saveVD(); }
  else { IM.lock = Array.from(new Set(arr(IM.lock).concat(PERK.filter(k => { const g = IG(k); return g && g.opts && g.rnd !== false; })))); IM.per = p.id; IMV = []; saveIM(); }
  APPLIED = { ns: V ? 'v' : 'i', name: p.name, n: Object.keys(p.s).filter(k => ks2.includes(k)).length };
  return ks;
}
function perSaveS() { const s = {}; PERK.forEach(k => { const g = IG(k); if (g && g.opts && gShown(g) && arr(IM.s[k]).length) s[k] = Array.isArray(IM.s[k]) ? IM.s[k].slice() : IM.s[k]; }); return s; }
const VARY_EXPR = ['e_smile', 'e_soft', 'e_laugh', 'e_shy', 'e_calm', 'e_cool', 'e_wink', 'e_kind', 'e_mischief', 'e_genki', 'e_elegant', 'e_relax', 'e_curious', 'e_conf'];
const VARY_POSE = ['p_stand', 'p_contra', 'p_hip', 'p_pocket', 'p_lean', 'p_model', 'p_sit', 'p_cross', 'p_stairs', 'p_squat', 'p_sidesit', 'p_walk', 'p_coffeewalk', 'p_lookback', 'p_lookup', 'p_window', 'p_wave', 'p_heart', 'p_hheart', 'p_think', 'p_cup', 'p_read', 'p_hold2', 'p_selfie', 'p_shopbag'];
const VARY_GAZE = ['gz_cam', 'gz_side', 'gz_far', 'gz_down'], VARY_HAND = ['hd_cheek', 'hd_hair', 'hd_peace', 'hd_dpeace'];
const HANDPOSE = ['p_hip', 'p_pocket', 'p_wave', 'p_heart', 'p_hheart', 'p_think', 'p_cup', 'p_read', 'p_hold2', 'p_selfie', 'p_coffeewalk', 'p_shopbag'];
const pick = a => a[Math.floor(Math.random() * a.length)];
function perVary() {
  const S = IM.s, kd = kindOf(S), lock = arr(IM.lock), wk = D.imgsteps.find(x => x[0] === 'wear')[2];
  const okv = (k, id) => { const g = IG(k); return !!g && !!g.opts && g.opts.some(o => o[0] === id) && optOK(g, id, kd, S) && !CARE.has(id); };
  const ws = (D.partsets || []).filter(p => p.step === 'wear' && (!p.g || kd === 'kp' || (p.g === 'f' && kd === 'kf') || (p.g === 'm' && kd === 'km')) && !partOn(p) && Object.entries(p.s).every(([k, v]) => arr(v).every(id => okv(k, id))));
  if (!ws.length) return null;
  imPush(); const w = pick(ws);
  wk.forEach(k => { if (!lock.includes(k)) delete S[k]; });
  Object.entries(w.s).forEach(([k, v]) => { if (!lock.includes(k)) S[k] = Array.isArray(v) ? v.slice() : v; });
  const set1 = (k, ids) => { if (lock.includes(k)) return; const c = ids.filter(id => okv(k, id) && id !== S[k]); if (c.length) S[k] = pick(c); };
  set1('expr', VARY_EXPR); set1('pose', VARY_POSE); set1('gaze', VARY_GAZE);
  if (!lock.includes('hand')) { if (HANDPOSE.includes(S.pose) || Math.random() < .5) delete S.hand; else { const c = VARY_HAND.filter(id => okv('hand', id)); if (c.length) S.hand = [pick(c)]; } }
  IMV = []; saveIM();
  APPLIED = { ns: 'i', name: w.name + '＋表情・ポーズ', n: Object.keys(w.s).length + 3 };
  return w;
}
const PER_JA = 'この人物は、シリーズで何枚も使う同じ人物として描く。顔立ち・髪型・髪の色・体つきは、ここに書いたとおりに保ち、変えるのは服装・表情・ポーズ・場所だけにする。';
const PER_EN = 'This is the same recurring character across a series: keep the face, hairstyle, hair color and build exactly as described, and change only the outfit, expression, pose and setting.';
const PERV_JA = '人物の顔立ち・髪型・髪の色・体つきは、最初から最後まで変えない。';
const PERV_EN = 'Keep the same person throughout, with the same face, hairstyle, hair color and build.';
/* ---------- 新着（人気の要素の追加） ---------- */
const KEEPSTEP = { i: false, v: false }, NEWDAYS = 30;
const TRUPD = D.trends[0], TRL = D.trends[1];
const NEWD = {}; TRL.forEach(e => { const id = e.preset ? 'p:' + e.preset : e.group ? (e.grow ? 'gg:' + e.k : 'g:' + e.k) : e.id; if (!NEWD[id] || NEWD[id] < e.at) NEWD[id] = e.at; });
function jstToday() { return new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10); }
function trAge(at) { return Math.round((Date.parse(jstToday()) - Date.parse(at)) / 864e5); }
function isNew(id) { const a = NEWD[id]; return !!a && trAge(a) <= NEWDAYS; }
const NWB = id => isNew(id) ? '<span class="nw" aria-label="新しく足した選択肢">NEW</span>' : '';
const TRCAT = [['comp', '構図・撮り方', ['phone', 'shot', 'cam', 'angle', 'lens', 'dof', 'pos', 'shoot', 'ptech', 'facing', 'vshot', 'vdir', 'vangle', 'vmove', 'vlens', 'vtrans', 'vcut']], ['style', '画風・仕上げ', ['style', 'tone', 'mood', 'era', 'mat', 'istyle', 'post', 'brandcol', 'access', 'aud', 'mfx', 'vfx', 'sheet', 'dtype']],
  ['fash', 'ファッション', ['wtheme', 'job', 'top', 'outer', 'bottom', 'dress', 'shoes', 'legw', 'wcol', 'wpat', 'wmat', 'fit', 'acc']], ['hair', '髪・メイク', ['hlen', 'hstyle', 'harr', 'bang', 'htex', 'hcol', 'hcol2', 'hacc', 'hmove', 'makeup', 'nail', 'skin']],
  ['pose', '表情・ポーズ・小物', ['expr', 'gaze', 'pose', 'hand', 'item', 'inten', 'icol', 'ipat', 'pcase']], ['scene', '場面', ['scene']], ['food', '料理・飲み物', ['fdish', 'fplate', 'fware', 'fstate', 'fprops']],
  ['place', '場所・季節', ['bg', 'event', 'season', 'time', 'weather', 'light', 'sky', 'ldir']], ['set', 'セット', []], ['other', 'そのほか', []]];
function trCat(e) { if (e.preset) return 'set'; const c = TRCAT.find(x => x[2].includes(e.k)); return c ? c[0] : 'other'; }
function trNewCount() { return TRL.filter(e => trAge(e.at) <= NEWDAYS).length; }
function trLink(ns) { const n = trNewCount(); if (!n) return ''; return `<div class="trlink"><span>新しく足した選択肢・セット <b>${n}</b>（この${NEWDAYS}日）</span><button class="gbtn" data-trgo="1">新着を見る →</button></div>`; }
const TRWD = '日月火水木金土';
function trDate(at) { const d = new Date(at + 'T00:00:00'); return `${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日（${TRWD[d.getDay()]}）`; }
let TRC = 'all';
function trItem(e) {
  let name, sub, btn;
  if (e.preset) {
    const p = (e.v ? D.vidpresets : D.presets).find(x => x.id === e.preset); if (!p) return '';
    name = p.name; sub = `おすすめセット（${e.v ? '動画' : '画像'}）`; btn = `<button class="btn sm" data-${e.v ? 'trvpre' : 'trpre'}="${esc(p.id)}">セットを入れる</button>`;
  } else if (e.group) {
    const g = e.v ? VG(e.k) : IG(e.k); if (!g) return '';
    const ct = (TRCAT.find(x => x[0] === trCat(e)) || [, 'そのほか'])[1];
    name = (e.grow ? '選択肢を増やした項目：' : '新しい項目：') + g.t; sub = g.opts ? `${ct}・選択肢 ${g.opts.length}個` + (e.grow ? '' : `（${g.opts.slice(0, 4).map(o => o[1]).join('・')} など）`) : `${ct}・自由に書く項目`;
    btn = `<button class="btn sm" data-truse="${e.v ? 'v' : 'i'}:${esc(e.k)}:">${e.v ? '動画' : '画像'}の項目を見る</button>`;
  } else if (e.v) {
    const g = VG(e.k), o = g && g.opts && g.opts.find(x => x[0] === e.id); if (!o) return '';
    const ct = (TRCAT.find(x => x[0] === trCat(e)) || [, 'そのほか'])[1];
    name = o[1]; sub = `${ct}・動画の${g.t.replace(/（[^）]*）/g, '')}`;
    btn = `<button class="btn sm" data-truse="v:${esc(e.k)}:${esc(e.id)}">動画で使う</button>`;
  } else {
    const g = IG(e.k), o = g && g.opts.find(x => x[0] === e.id); if (!o) return '';
    const vk = D.vidsteps.some(st => st[2].includes(e.k)), only = arr(g.fo).includes(e.id) ? '（女性）' : arr(g.mo).includes(e.id) ? '（男性）' : '';
    const ct = (TRCAT.find(x => x[0] === trCat(e)) || [, 'そのほか'])[1], gt = g.t.replace(/（[^）]*）/g, '');
    name = o[1]; sub = (ct === gt ? ct : ct + '・' + gt) + only;
    btn = `<button class="btn sm" data-truse="i:${esc(e.k)}:${esc(e.id)}">画像で使う</button>` + (vk ? `<button class="btn sm ghost" data-truse="v:${esc(e.k)}:${esc(e.id)}">動画で使う</button>` : '');
  }
  const src = arr(e.src).filter(x => x && x.u);
  return `<div class="trc"><div class="row" style="gap:6px;align-items:baseline"><b class="trn">${esc(name)}</b>${trAge(e.at) <= NEWDAYS ? '<span class="nw">NEW</span>' : ''}</div><p class="mut trs">${esc(sub)}</p><p class="note" style="margin:4px 0">${esc(e.why)}</p>${src.length ? `<p class="mut trs">出典：${src.map(x => `<a href="${esc(x.u)}" target="_blank" rel="noopener">${esc(x.n)}</a>`).join('、')}</p>` : ''}<div class="row" style="gap:6px;margin-top:6px">${btn}</div></div>`;
}
function viewNew() {
  let h = `<h2>新着の選択肢</h2><p class="lead">人気やニーズのある要素を、画像・動画のプロンプトの選択肢に足しています。毎週月曜の朝に、公開の記事やランキングで人気を確かめたものを、最大8個足します（性的な表現・実在の人・既存のキャラクターやブランドなど、ルールに合わないものは足しません）。足してから${NEWDAYS}日のあいだは、選択肢に <span class="nw">NEW</span> の印がつきます。</p><p class="mut">最終の更新：${esc(TRUPD)}</p>`;
  const cats = [['all', 'すべて', TRL.length]].concat(TRCAT.map(([k, l]) => [k, l, TRL.filter(e => trCat(e) === k).length]).filter(x => x[2]));
  if (!cats.some(x => x[0] === TRC)) TRC = 'all';
  h += `<div class="ptabs hs" role="tablist" aria-label="新着の分類">${cats.map(([k, l, n]) => `<button role="tab" data-trc="${k}" aria-selected="${k === TRC}">${esc(l)}<span class="tn">${n}</span></button>`).join('')}</div>`;
  const L = TRL.filter(e => TRC === 'all' || trCat(e) === TRC), key = 'tr:' + TRC, open = !!PREXP[key], LIM = 20, shown = open ? L : L.slice(0, LIM);
  let cur = '';
  shown.forEach(e => { if (e.at !== cur) { cur = e.at; h += `<h3 class="trd">${trDate(e.at)}に追加</h3>`; } h += trItem(e); });
  if (L.length > LIM) h += `<button class="gbtn more" data-trmore="${esc(key)}">${open ? 'たたむ' : `すべて見る（${L.length}）`}</button>`;
  if (!L.length) h += '<p class="mut">まだありません。</p>';
  return h;
}
function trUse(ns, k, id) {
  const isV = ns === 'v', g = isV ? VG(k) : IG(k), o = g && g.opts && g.opts.find(x => x[0] === id); if (!g || !g.opts || (id && !o)) return false;
  const S = isV ? VD.s : IM.s; if (isV) vPush(); else imPush();
  let kd = kindOf(S); const on = g.on;
  if (arr(g.fo).includes(id) && kd !== 'kf') kd = 'kf'; else if (arr(g.mo).includes(id) && kd !== 'km') kd = 'km';
  if (on && !on.includes(kd)) kd = on.includes('kp') ? 'kp' : on[0];
  S.kind = kd;
  if (id) { if (g.one) S[k] = id; else S[k] = Array.from(new Set(arr(S[k]).concat([id]))); }
  const st = (isV ? D.vidsteps : D.imgsteps).find(x => x[2].includes(k));
  if (isV) { if (VD.how === 'edit') VD.how = 'text'; VD.step = st ? st[0] : 'what'; KEEPSTEP.v = true; saveVD(); }
  else { if (IM.md === 'edit' || IM.md === 'up') IM.md = 'new'; IM.step = st ? st[0] : 'use'; KEEPSTEP.i = true; IMV = []; saveIM(); }
  APPLIED = id ? { ns: isV ? 'v' : 'i', name: o[1], n: 1 } : null;
  V.pt = isV ? 'video' : 'image'; V.xu = null;
  return true;
}
function trJump(ns, k, id) { setTimeout(() => { const el = document.querySelector('[data-' + (ns === 'v' ? 'vm' : 'im') + '="' + k + ':' + id + '"]') || document.querySelector('[data-g="' + k + '"]'), app = $('#app'), pv = $('#ipv') || $('#vpv'); if (!el || !app) return; const top = (pv ? pv.getBoundingClientRect().bottom : app.getBoundingClientRect().top); app.scrollTop += el.getBoundingClientRect().top - top - Math.max(60, (app.clientHeight - (top - app.getBoundingClientRect().top)) / 3); }, 30); }
/* ---------- できあがりの文から、その選択肢へ ---------- */
function linkOut(ns) {
  const V = ns === 'v', t = V ? buildVideo() : buildImage(), GG = V ? VG : IG, cand = [];
  selItems(ns).filter(x => !x.off && !x.free).forEach(x => { const g = GG(x.k), o = g && g.opts && g.opts.find(y => y[0] === x.id); if (!o) return; [o[2], o[3], o[4], o[1]].forEach(p => { p = String(p || '').replace(/[。．.]$/, ''); if (p.length >= 2) cand.push([p, x.k, x.id]); }); });
  cand.sort((a, b) => b[0].length - a[0].length);
  const used = new Uint8Array(t.length), marks = [], done = new Set();
  cand.forEach(([p, k, id]) => { if (done.has(k + ':' + id)) return; let i = t.indexOf(p); while (i >= 0) { let ok = true; for (let j = i; j < i + p.length; j++) if (used[j]) { ok = false; break; } if (ok) { used.fill(1, i, i + p.length); marks.push([i, i + p.length, k, id]); done.add(k + ':' + id); break; } i = t.indexOf(p, i + 1); } });
  marks.sort((a, b) => a[0] - b[0]);
  let h = '', pos = 0;
  marks.forEach(([a, b, k, id]) => { h += esc(t.slice(pos, a)) + `<span class="olink" role="button" tabindex="0" data-olink="${ns}:${k}:${id}">${esc(t.slice(a, b))}</span>`; pos = b; });
  return h + esc(t.slice(pos));
}
/* ---------- 最近使った選択肢 ---------- */
function recentPush(ns, k, id) { const key = ns + '|' + k + ':' + id; ST.recent = [key].concat(arr(ST.recent).filter(x => x !== key)).slice(0, 60); save(); }
function recentHTML(ns, gs) {
  const V = ns === 'v', S = V ? VD.s : IM.s, kd = kindOf(S), ks = gs.map(g => g.k), out = [];
  arr(ST.recent).forEach(x => { if (out.length >= 8 || !x.startsWith(ns + '|')) return; const [k, id] = x.slice(2).split(':'); if (!ks.includes(k)) return; const g = (V ? VG : IG)(k), o = g && g.opts && g.opts.find(y => y[0] === id); if (!o || arr(S[k]).includes(id) || optWhy(g, id, kd, S) || gWhy(g, S, V ? 'v' : 'i')) return; out.push([g, o]); });
  if (!out.length) return '';
  return `<div class="recent"><span class="mut">最近使った</span><div class="chips">${out.map(([g, o]) => `<button class="chip sm" data-${V ? 'vm' : 'im'}="${g.k}:${o[0]}" aria-pressed="false" title="${esc(g.t)}"><span class="mut">${esc(g.t.replace(/（[^）]*）/g, '').slice(0, 8))}：</span>${esc(o[1])}</button>`).join('')}</div></div>`;
}
/* ---------- 動画のカット割り ---------- */
const SBROLE = [['intro', '場所と全体を見せる', 'establishing the setting and the whole scene'], ['start', '動き出す', 'the subject starts to move'], ['detail', '手元や小物を見せる', 'showing details such as hands and small items'],
  ['face', '表情を見せる', 'showing the facial expression'], ['peak', 'いちばんの見せ場', 'the key moment of the video'], ['end', '全体を見せて終わる', 'ending on a wide view of the whole scene']];
const SBMOVE = ['vm_static', 'vm_pan', 'vm_dolly', 'vm_out', 'vm_truck', 'vm_follow', 'vm_lead', 'vm_arc', 'vm_crane', 'vm_drone', 'vm_hand'];
const SBAUTO = { 3: [['vh_wide', 'vm_dolly', 'intro'], ['vh_med', 'vm_truck', 'start'], ['vh_cu', 'vm_static', 'face']],
  4: [['vh_wide', 'vm_drone', 'intro'], ['vh_full', 'vm_follow', 'start'], ['vh_ecu', 'vm_static', 'detail'], ['vh_cu', 'vm_dolly', 'face']],
  5: [['vh_wide', 'vm_drone', 'intro'], ['vh_full', 'vm_lead', 'start'], ['vh_ecu', 'vm_static', 'detail'], ['vh_cu', 'vm_dolly', 'peak'], ['vh_wide', 'vm_out', 'end']] };
function sbInit() {
  if (!VD.sb || typeof VD.sb !== 'object') VD.sb = { on: false, n: 3, out: 'one', cuts: [] };
  const sb = VD.sb; if (![3, 4, 5].includes(sb.n)) sb.n = 3; if (!['one', 'each'].includes(sb.out)) sb.out = 'one';
  sb.cuts = arr(sb.cuts).filter(c => c && typeof c === 'object').slice(0, 5); while (sb.cuts.length < 5) sb.cuts.push({ shot: '', move: '', role: '', act: '', sec: 4 });
  return sb;
}
function sbAuto() { const sb = sbInit(), per = Math.max(2, Math.round(8 / sb.n) * 2 / 2); SBAUTO[sb.n].forEach(([shot, move, role], i) => { const c = sb.cuts[i]; c.shot = shot; c.move = move; c.role = role; c.sec = sb.n === 5 ? 2 : sb.n === 4 ? 2 : 4; }); }
function sbText() {
  const sb = sbInit(), EN = VD.mode === 'en', cuts = sb.cuts.slice(0, sb.n), G1 = VG('vshot'), G2 = VG('vmove');
  const S0 = VD.s; VD.s = Object.assign({}, S0); ['vshot', 'vmove', 'vcut', 'vlen', 'vcamspd'].forEach(k => delete VD.s[k]); let base; try { base = buildVideo(); } finally { VD.s = S0; }
  const tot = cuts.reduce((a, c) => a + (+c.sec || 0), 0);
  const line = (c, i) => {
    const sh = G1.opts.find(o => o[0] === c.shot), mv = G2.opts.find(o => o[0] === c.move), r = SBROLE.find(x => x[0] === c.role), act = (c.act || '').trim();
    if (EN) { const a1 = [sh && sh[3], r && r[2]].filter(Boolean).join(', '), m = mv ? String(mv[3]).replace(/\.+$/, '') + '.' : '', ac = act ? act.replace(/[。.]+$/, '') + '.' : ''; return `Shot ${i + 1} (about ${c.sec} s): ` + ([a1 ? a1.charAt(0).toUpperCase() + a1.slice(1) + '.' : '', m, ac].filter(Boolean).join(' ') || 'Continue the scene.'); }
    const a = [sh && sh[2], r && r[1]].filter(Boolean).join('、');
    return `カット${i + 1}（約${c.sec}秒）：${a ? a + '。' : ''}${mv ? mv[2] : ''}${act ? act + (/[。.]$/.test(act) ? '' : '。') : ''}` || `カット${i + 1}（約${c.sec}秒）：場面を続ける。`;
  };
  const keep = EN ? 'Keep the same person, outfit, art style and lighting in every shot, with natural transitions between shots.' : 'すべてのカットで、同じ人物・同じ服装・同じ画風と光を保ち、カットのつなぎを自然にする。';
  if (sb.out === 'each') return cuts.map((c, i) => (EN ? `--- Shot ${i + 1} of ${sb.n} ---\n` : `--- カット${i + 1}（全${sb.n}カット）---\n`) + base + '\n' + line(c, i) + '\n' + keep).join('\n\n');
  return base + '\n\n' + (EN ? `Shot list (${sb.n} shots, about ${tot} seconds in total):\n` : `カット割り（全${sb.n}カット・合計約${tot}秒）：\n`) + cuts.map(line).join('\n') + '\n' + keep;
}
function sbHTML() {
  if (VD.how === 'edit') return '';
  const sb = sbInit();
  let h = `<div class="box sbx"><div class="row"><b style="flex:1">カット割り（3〜5カット）</b><button class="chip sm" data-sbon="1" aria-pressed="${sb.on}">カット割りで作る</button></div><p class="note" style="margin:4px 0 0">同じ人物・同じ画風のまま、いくつかのカットに分けた動画の文を作ります。ショットとカメラの動きは、カットごとに決めたものが使われます。</p>`;
  if (!sb.on) return h + '</div>';
  const G1 = VG('vshot'), G2 = VG('vmove');
  h += `<div class="row" style="gap:6px;margin-top:8px;flex-wrap:wrap"><span class="mut">カットの数</span>${[3, 4, 5].map(n => `<button class="chip sm" data-sbn="${n}" aria-pressed="${sb.n === n}">${n}</button>`).join('')}<span style="flex:1"></span><button class="btn sm ghost" data-sbauto="1">おまかせで割る</button></div>`;
  h += `<div class="row" style="gap:6px;margin-top:6px;flex-wrap:wrap"><span class="mut">文の形</span><button class="chip sm" data-sbout="one" aria-pressed="${sb.out === 'one'}">1本の動画にまとめる</button><button class="chip sm" data-sbout="each" aria-pressed="${sb.out === 'each'}">カットごとに分ける</button></div>`;
  sb.cuts.slice(0, sb.n).forEach((c, i) => {
    const ch = (f, list) => `<div class="chips">${list.map(([v, l]) => `<button class="chip sm" data-sbset="${i}|${f}|${v}" aria-pressed="${String(c[f]) === String(v)}">${esc(l)}</button>`).join('')}</div>`;
    h += `<div class="sbc"><b>カット${i + 1}</b><p class="lab">役わり</p>${ch('role', SBROLE.map(r => [r[0], r[1]]))}<p class="lab">ショット</p>${ch('shot', G1.opts.map(o => [o[0], o[1]]))}<p class="lab">カメラの動き</p>${ch('move', SBMOVE.map(x => G2.opts.find(o => o[0] === x)).filter(Boolean).map(o => [o[0], o[1]]))}<p class="lab">長さ</p>${ch('sec', [[2, '約2秒'], [4, '約4秒'], [6, '約6秒'], [8, '約8秒']])}<input type="text" data-sbact="${i}" value="${esc(c.act || '')}" placeholder="このカットで起きること（例：改札を出て手を振る）" aria-label="カット${i + 1}で起きること"></div>`;
  });
  h += `<div class="row" style="margin-top:8px"><b style="flex:1">カット割りの文</b><button class="btn sm" data-copysb="1">コピー</button></div><div class="out" id="sbout">${esc(sbText())}</div><p class="note" style="margin:6px 0 0">${sb.out === 'each' ? '1カットずつ作る道具では、カットごとに作り、あとで編集でつなぎます。' : '長い動画を作れる道具では、1本の文として使います。合計の長さは、道具の上限に合わせます。'}2カット目からは、1カット目の最後の画面を「画像から動画」に使うと、つながりやすくなります。</p>`;
  return h + '</div>';
}
/* ---------- 用途のおすすめ ---------- */
const PUREC = D.purec || {};
function purecPend() {
  const r = PUREC[IM.s.purpose], items = [], pend = []; if (!r) return [items, pend];
  Object.entries(r).forEach(([k, v]) => { const g = IG(k); if (!g || !gVis(g)) return; arr(v).forEach(x => { const o = g.opts.find(y => y[0] === x); if (!o) return; const has = arr(IM.s[k]).includes(x), empty = !arr(IM.s[k]).length; items.push([g.t.replace(/（[^）]*）/g, ''), o[1], has]); if (!has && (empty || !g.one) && !optWhy(g, x, kindOf(), IM.s)) pend.push([k, x, g.one]); }); });
  return [items, pend];
}
function purecHTML() {
  if (IM.md !== 'new') return '';
  const [items, pend] = purecPend(); if (!items.length) return '';
  return `<div class="purec"><p class="note" style="margin:0 0 6px"><b>この用途のおすすめ</b>　${items.map(([t, l, has]) => `<span class="pri${has ? ' on' : ''}">${esc(t)}：${esc(l)}${has ? ' ✓' : ''}</span>`).join('')}</p>${pend.length ? `<button class="btn sm" data-purec="1">まだ決めていない所に入れる（${pend.length}）</button>` : '<span class="mut" style="font-size:calc(12px*var(--z))">おすすめは入っています（決めてある所は変えません）</span>'}</div>`;
}
function presetsHTML() { return presetBox(D.presets, IM.prc, 'imprc', 'impre', 'おすすめセット', 'i'); }
function optSearchHTML(ns) {
  const V = ns === 'v', q = ((V ? VD.q : IM.q) || '').trim(), S = V ? VD.s : IM.s, kd = kindOf(S);
  const groups = V ? vSteps().flatMap(st => st[2]).map(VG).filter(g => gVis(g, S)) : imUIGroups();
  let n = 0, h = '';
  groups.forEach(g => {
    if (!g.opts) return;
    const gh = hit(g.t, q), os = g.opts.filter(o => gh || hit([o[1], o[2], ALIAS[o[0]] || ''].join('／'), q));
    if (!os.length) return; n += os.length; const sel = arr(S[g.k]);
    h += `<div class="imgsel"><div class="row gh"><h4>${esc(V && g.k === 'bg' ? '場所' : g.t)}</h4></div><div class="chips">${os.map(o => optChip(g, o, sel, kd, S, V ? 'vm' : 'im')).join('')}</div></div>`;
  });
  return `<p class="note" style="margin:6px 0">「${esc(q)}」に当たる選択肢：${n}件（いまの「${esc((IG('kind').opts.find(o => o[0] === kd) || [, ''])[1])}」の項目から。うすいものは、いまの組み合わせでは使えない理由つき）。タップで選べます。</p>` + (n ? h : '<p class="mut">見つかりませんでした。ほかの言い方でさがすか、「何を作る」を変えてみてください。</p>') + `<div class="row stepnav"><button class="btn ghost sm" data-${ns}qclr="1">検索をやめる</button></div>`;
}
function groupHTML(g) {
  const sel = arr(IM.s[g.k]);
  let h = `<div class="imgsel" data-g="${g.k}"><div class="row gh"><h4>${esc(g.t)}${g.one || g.free !== undefined ? '' : '<span class="cnt">（いくつでも）</span>'}${NWB('g:' + g.k)}</h4>`;
  if (g.opts && sel.length) h += `<button class="gbtn" data-imclr="${g.k}" aria-label="${esc(g.t)}を選ばない">選ばない</button>`;
  if (g.opts && g.rnd !== false) { const lk = arr(IM.lock).includes(g.k); h += `<button class="gbtn lk" data-imlock="${g.k}" aria-pressed="${lk}" aria-label="${esc(g.t)}を、おまかせで変えない" title="おまかせのときに変えない">${lk ? '🔒 固定中' : '固定'}</button>`; }
  h += `</div>`;
  if (g.note) h += `<p class="note gnote">${esc(g.note)}</p>`;
  h += careNGNote(g, IM.s);
  if (g.k === 'purpose') h += purecHTML();
  const gw = gWhy(g, IM.s); if (gw) h += `<p class="note gnote goffn">${esc(gw.msg)}</p>`;
  if (g.free !== undefined) h += `<input type="text" data-imf="${g.k}" value="${esc(IM.f[g.k] || '')}" placeholder="${esc(g.free)}" aria-label="${esc(g.t)}">`;
  else { const kd = kindOf(), [dh, os, f] = divChips(g, g.opts, 'i', sel); h += dh + `<div class="chips">${os.map(o => (f ? '' : divLab(g, o[0], os)) + optChip(g, o, sel, kd, IM.s, 'im')).join('')}</div>`; }
  return h.replace('<div class="imgsel" ', `<div class="imgsel${gw ? ' goff' : ''}" `) + `</div>`;
}
const DIVF = {};
function divChips(g, opts, ns, sel) {
  if (!g.div || opts.length < 30) return ['', opts, ''];
  const dm = divOf(g), tg = opts.map(o => [o, dm[o[0]] || '']);
  const labs = [...new Set(tg.map(x => x[1]).filter(Boolean))];
  if (labs.length < 3) return ['', opts, ''];
  const key = ns + ':' + g.k, f = labs.includes(DIVF[key]) ? DIVF[key] : '';
  const on = l => tg.some(x => x[1] === l && sel.includes(x[0][0]));
  const h = `<div class="ptabs hs dvf" role="tablist" aria-label="${esc(g.t)}をしぼる">${[['', 'すべて', opts.length]].concat(labs.map(l => [l, l, tg.filter(x => x[1] === l).length])).map(([v, l, c]) => `<button role="tab" data-divf="${esc(key)}|${esc(v)}" aria-selected="${f === v}">${esc(l)}<span class="tn">${c}</span>${v && on(v) ? '<span class="dot" aria-label="選んでいる"></span>' : ''}</button>`).join('')}</div>`;
  return [h, f ? tg.filter(x => x[1] === f).map(x => x[0]) : opts, f];
}
const DIVM = {};
function divOf(g) {
  if (!g.div) return null; if (DIVM[g.k]) return DIVM[g.k];
  let cur = ''; const m = {}; g.opts.forEach(o => { if (g.div[o[0]]) cur = g.div[o[0]]; m[o[0]] = cur; }); return (DIVM[g.k] = m);
}
function divLab(g, id, list) {
  const m = divOf(g); if (!m || !m[id]) return '';
  const i = list ? list.findIndex(o => o[0] === id) : -1, prev = i > 0 ? m[list[i - 1][0]] : null;
  return (list ? prev !== m[id] : g.div[id]) ? `<span class="cdiv">${esc(m[id])}</span>` : '';
}
let APPLIED = null;
function appliedHTML(ns) {
  if (!APPLIED || APPLIED.ns !== ns) return ''; const V = ns === 'v';
  return `<div class="applied" role="status"><span class="apt">✓「${esc(APPLIED.name)}」を入れました（${APPLIED.n}項目）</span><span class="row" style="gap:6px;flex-wrap:nowrap"><button class="btn sm" data-${V ? 'vst' : 'ist'}="out">できあがりを見る</button><button class="btn sm ghost" data-${V ? 'vundo' : 'imundo'}="1">もどす</button></span></div>`;
}
function jumpHTML(groups, ns) {
  if (groups.length < 5) return ''; const V = ns === 'v', F = V ? VD.f : IM.f;
  return `<nav class="jump hs" aria-label="この段の項目へ移る"><span class="jl">この段の項目</span>${groups.map(g => { const c = g.free !== undefined ? ((F[g.k] || '').trim() ? 1 : 0) : (V ? vSel(g.k).length : selO(g.k).length); return `<button data-jump="${g.k}">↓ ${esc((V && g.k === 'bg' ? '場所' : g.t).replace(/（[^）]*）/g, ''))}${c ? `<b>${c}</b>` : ''}</button>`; }).join('')}</nav>`;
}
function imStepHTML() {
  if ((IM.q || '').trim()) return optSearchHTML('i');
  if (IM.step === 'out') return appliedHTML('i') + imOut();
  const st = D.imgsteps.find(x => x[0] === IM.step); let h = appliedHTML('i');
  if (IM.step === 'use' && IM.md === 'new') h += trLink('i') + presetsHTML();
  if (IM.step === 'who') h += personHTML('i');
  else if (IM.step !== 'use' && IM.md === 'new' && isPerson()) h += perBar('i');
  h += partHTML(IM.step);
  const gs = st[2].map(IG).filter(g => gVis(g));
  h += jumpHTML(gs, 'i') + recentHTML('i', gs);
  gs.forEach(g => { h += groupHTML(g); });
  const steps = imSteps(), i = steps.findIndex(x => x[0] === IM.step);
  h += `<div class="row stepnav"><button class="btn ghost sm" data-imrand="1">この段をおまかせ</button><span style="flex:1"></span>${i > 0 ? `<button class="btn ghost sm" data-ist="${steps[i - 1][0]}">← 前へ</button>` : ''}<button class="btn sm" data-ist="${i < steps.length - 1 ? steps[i + 1][0] : 'out'}">${i < steps.length - 1 ? '次へ →' : 'できあがりへ →'}</button></div>`;
  h += `<div class="box mini"><div class="row"><b style="flex:1">いまのプロンプト</b><button class="chip sm" data-ist="out">全部を見る</button></div><div class="out clamp" id="iout">${esc(buildImage())}</div></div>`;
  return h;
}
const IMFIX = [
  ['毎回ちがう画風になる', '画風と撮影の種類を、文のはじめに書く。', 'k'],
  ['思った所とちがう所が変わる', '「〇〇だけ変えて、ほかはそのまま」と書き、1回に1か所だけ直す。', 'g'],
  ['服を替えると、顔や体まで変わる', '「添付画像をもとに作る」で、顔立ち・体格を「変えないもの」にする。服の画像は別に添付し、「服だけを替え、今のポーズに自然に合わせる」と書く。', 'o'],
  ['同じ人物にならない', '「人物」の段の「同じ人物で作り続ける」で人物を固定する。1枚目ができたら「添付画像をもとに作る」で、その画像を添付して顔立ちを「変えないもの」にする。「設定画」で向きをそろえてから使うのも手。', 'g'],
  ['2人の顔や服がまざる（Midjourney）', '人物を1枚の画像にまとめてから、参照の画像にする。', 'm'],
  ['比が変わる（Midjourney の --edit）', '1枚目に添付した画像の比になる。--ar で比を書く。', 'm'],
  ['AI らしい、つるっとした見た目になる', '「AI っぽさを消す」で、肌の質感・使いこまれた跡・美化しすぎない、を選ぶ。「8K」よりも、レンズや光の言葉で写実に近づける。', 'o'],
  ['Midjourney がきれいにしすぎる', '出力の形で Raw（--raw）を選び、様式化（--stylize）を少なめにする。', 'm'],
  ['文字がくずれる・まちがう', '入れる文字は短くし、かぎかっこで正確に書く。先に文字を決めてから画像を作る。', 'g'],
  ['人数がちがう・人が増える', '人数をはっきり書き、だれがどこにいるかも書く。「入れたくないもの」で人が増えるのを避ける。', 'k'],
  ['手や指が不自然', '「手」で「手は写さない」を選ぶ。持つ物を減らす。', 'k'],
  ['余計な物が入る', '入れたくない物を並べるより、見たい物と背景を具体的に書く。', 'g'],
  ['縦横の比がちがう', 'アプリに比の設定があれば、そちらで決める。', 'g'],
];
const IMFIXN = { g: 'Gemini の資料', o: 'OpenAI の資料', m: 'Midjourney の資料', k: 'よく使われる工夫' };
function hasJa(t) { return /[\u3040-\u30ff\u4e00-\u9fff]/.test(t.replace(/（[^）]*）/g, '').replace(/〔[^〕]*〕/g, '')); }
function imOut() {
  let h = `<div class="box warn"><p class="note" style="margin:0">性的な表現や、露出・体の線を強調する選択肢は入れていません。水着や体の線が出やすい衣装を選ぶと、「成人として、上品に、性的に強調しない」文が自動で入ります（おまかせでは選びません）。実在の人（有名人・知り合い）に似せる指定、子どもの指定、作家名・作品名・キャラクター名で似せる指定は入れていません。添付する画像は、自分で撮った・作った・使ってよいものだけにし、実在の人の写真は本人の同意を得てください。各サービスの規約と、会社のルールに従ってください。</p></div>`;
  if (IM.s.shoot === 'sp_idphoto') h += `<div class="box warn"><p class="note" style="margin:0">${esc(IG('shoot').note)}</p></div>`;
  h += `<label class="f">出力の形</label><div class="chips">${D.imgmodes.map(([k, l]) => `<button class="chip sm" data-immode="${k}" aria-pressed="${IM.mode === k}">${esc(l)}</button>`).join('')}</div>`;
  if (IM.mode === 'mj' && (IM.md === 'new' || IM.md === 'ref')) h += `<p class="lab">Midjourney の設定</p><div class="chips"><button class="chip sm" data-immjraw="1" aria-pressed="${!!IM.mjo.raw}">Raw（脚色を少なく）</button>${[['', '様式化：標準'], ['50', '少なめ（50）'], ['300', '多め（300）'], ['600', 'とても多め（600）']].map(([v, l]) => `<button class="chip sm" data-immjst="${v}" aria-pressed="${(IM.mjo.st || '') === v}">${l}</button>`).join('')}</div><p class="note">--stylize は 0〜1000（標準は100）。低いほどプロンプトどおり、高いほど Midjourney らしい絵に。解像度で「高い・とても高い」を選ぶと --hd がつきます。アニメ風の絵は、アニメ向けのモデル Niji 8 を選ぶのも手です。</p>`;
  h += `<div class="sticky"><div class="row"><b style="flex:1">できあがり</b><button class="btn sm" data-copy="image">コピー</button><button class="btn sm ghost" data-savei="1">保存</button><button class="btn sm ghost" data-imreset="1">リセット</button></div></div><div class="out olk" id="iout">${linkOut('i')}</div><p class="mut olhint">下線の言葉をタップすると、その選択肢の所へ移って変えられます。</p>`;
  h += `<div id="itr">${trHTML('image')}</div>`;
  h += `<div id="ichk">${checkImage()}</div>`;
  if (IM.md === 'new' || IM.md === 'ref') {
    h += `<div class="box"><div class="row"><b style="flex:1">4つの案</b><button class="btn sm" data-imvar="1">${IMV.length ? 'もう一度作る' : '4案を作る'}</button></div><div class="chips" style="margin-top:6px"><button class="chip sm" data-imvmode="empty" aria-pressed="${IM.vmode !== 'all'}">決めていない所だけ変える</button><button class="chip sm" data-imvmode="all" aria-pressed="${IM.vmode === 'all'}">固定のほかは全部変える</button></div><p class="note" style="margin:4px 0 0">${IM.vmode === 'all' ? '「固定」にした項目だけを残します。画風と撮影の種類がちぐはぐになることがあります。' : '選んだ項目と「固定」の項目は残し、まだ決めていない項目に案を入れます。'}（いま固定：${arr(IM.lock).length ? esc(arr(IM.lock).map(k => (IG(k) || {}).t).filter(Boolean).join('・')) : 'なし'}）</p>`;
    if (IMV.length) h += IMV.map((S0, i) => { const t = imWith(S0, buildImage); return `<details class="box" style="margin:8px 0 0;padding:8px 10px"><summary><b>案 ${i + 1}</b> <span class="mut">${esc(imSummary(S0).slice(0, 80))}</span></summary><div class="out" style="max-height:200px;overflow:auto">${esc(t)}</div><div class="row" style="gap:6px"><button class="btn sm" data-imvcopy="${i}">コピー</button><button class="btn sm ghost" data-imvuse="${i}">これを使う</button></div></details>`; }).join('');
    h += `</div>`;
  }
  if (perNow()) h += `<div class="box"><b>同じ人物にそろえるこつ</b><p class="note" style="margin:4px 0 6px">文だけだと、顔は少しずつ変わります。気に入った1枚ができたら、作り方を「添付画像をもとに作る」にして、その画像を1枚目に添付します。顔立ち・髪型・髪の色・体格を「変えないもの」にしておくと、服や表情を替えても同じ人物にそろいます。添付するのは、自分で作った画像だけにします。</p><button class="btn sm" data-imper2ref="1">添付画像をもとに作る に切りかえる</button></div>`;
  if (IM.md === 'new' || IM.md === 'ref') h += mySaveHTML('i');
  h += `<details class="box"><summary><b>設定コード（ほかの端末に持っていく）</b></summary><p class="note" style="margin:6px 0">いまの選び方をコードにします。コードを別の端末で読みこむと、同じ選び方になります。</p><div class="out" id="imcode" style="font-size:calc(12px*var(--z));word-break:break-all">${esc(imCode())}</div><div class="row" style="gap:6px;flex-wrap:wrap"><button class="btn sm" data-imcodecopy="1">コードをコピー</button><button class="btn sm ghost" data-imcodeshare="1">共有</button></div><label class="f" for="imcodein">コードを読みこむ</label><div class="xbar" style="margin-top:0"><input type="text" id="imcodein" placeholder="AIP1. ではじまるコード"><button class="btn sm" data-imcodeload="1">読みこむ</button></div></details>`;
  const hist = arr(ST.imh);
  h += `<details class="box"><summary><b>履歴（コピーした最近の${hist.length}件）</b></summary>${hist.length ? hist.map((x, i) => `<div class="news"><span class="mut">${esc(x.d)}・${esc((D.imgmodes.find(m => m[0] === x.m) || [, ''])[1])}</span><div class="clamp2">${esc(x.t.slice(0, 120))}</div><div class="row" style="gap:6px;margin-top:4px"><button class="chip sm" data-imhuse="${i}">この選び方に戻す</button><button class="chip sm" data-imhcopy="${i}">コピー</button></div></div>`).join('') + `<button class="btn sm ghost" data-imhclr="1" style="margin-top:8px">履歴を消す</button>` : '<p class="mut" style="margin:6px 0 0">「コピー」を押すと、ここに残ります（この端末だけ）。</p>'}</details>`;
  h += `<details class="box"><summary><b>うまくいかない時</b></summary><ul class="srcl ks" style="margin-top:6px">${IMFIX.map(([q, a, k]) => `<li><b>${esc(q)}</b>：${esc(a)}<span class="mut">（${IMFIXN[k]}${k === 'k' ? '。効かないこともあります' : ''}）</span></li>`).join('')}</ul>${srcList(['g_img', 'o_img', 'o_img15', 'mj_edit', 'mj_param'])}</details>`;
  h += `<h3>書き方のコツ（各社の公式の資料から）</h3><ul class="srcl ks"><li>場面を文章で具体的に。材質・模様・形まで書き、画像の目的も書く（Gemini）。</li><li>カメラは写真や映画の用語で（角度・レンズ・ピント）。カメラの言葉は見た目の手がかりで、正確に再現されるとはかぎらない（Gemini・OpenAI）。</li><li>入れたくないものより、見たいものを書く（Gemini）。Stable Diffusion 系は Negative prompt で、色や物を取りのぞける（Stability AI）。</li><li>一度で完成させず、小さな直しを重ねる。直すときは「〇〇だけ変えて、ほかはそのまま」（Gemini・OpenAI）。</li><li>複数の画像を使うときは、何枚目が何の見本か（人物・服・画風・背景）を番号で書く（OpenAI）。</li><li>文字は、先に文を決めてから、正確な文・書体・配置を書く（Gemini）。</li></ul><div class="chips">${['imgprompt', 'diffusion', 'copyright', 'synthid', 'c2pa'].map(cardChip).join('')}</div>${srcList(['g_img', 'o_img', 'mj_ver', 'mj_edit', 'mj_sty', 'sai_35'])}`;
  return h;
}
function trHTML(ns) {
  const m = ns === 'v' || ns === 'video' ? VD.mode : IM.mode, t = ns === 'v' || ns === 'video' ? buildVideo() : buildImage();
  if (!['gemen', 'mj', 'sd', 'en'].includes(m) || !hasJa(t)) return '';
  return `<div class="box mini"><div class="row" style="gap:8px"><span class="mut" style="flex:1">日本語が残っています。AI に英語に直してもらう文をコピーします。</span><button class="btn sm ghost" data-imtr="${ns === 'v' || ns === 'video' ? 'v' : 'i'}">英語に直す文</button></div></div>`;
}
function trPrompt(t) { return '次のプロンプトの中の日本語を、意味を変えずに自然な英語に直して、全体を1つのプロンプトとして返してください。英語の部分と記号（-- で始まる設定・括弧・改行）は、そのまま残してください。（ ）で囲んだ日本語のメモは消してください。\n\n' + t; }
function refreshIm() {
  const app = $('#app'), y = app.scrollTop;
  const st = $('#istep'); if (st) st.innerHTML = imStepHTML();
  const c = $('#icnt'); if (c) c.textContent = imCount()[0];
  const u = document.querySelector('[data-imundo]'); if (u) u.disabled = !IMH.length;
  updTabs('i');
  app.scrollTop = y;
}
function refreshImage() {
  const o = $('#iout'); if (o) { if (o.classList.contains('olk')) o.innerHTML = linkOut('i'); else o.textContent = buildImage(); }
  const c = $('#ichk'); if (c) c.innerHTML = checkImage();
  const tr = $('#itr'); if (tr) tr.innerHTML = trHTML('image');
  const n = $('#icnt'); if (n) n.textContent = imCount()[0];
  updTabs('i');
}
function goStep(k, ns) {
  if (ns === 'v') VD.step = k; else IM.step = k;
  ns === 'v' ? saveVD() : saveIM();
  render(true);
  const app = $('#app'), t = $(ns === 'v' ? '#vstep' : '#istep'), pv = $(ns === 'v' ? '#vpv' : '#ipv');
  if (t) { const top = t.getBoundingClientRect().top - app.getBoundingClientRect().top + app.scrollTop - (pv ? pv.offsetHeight : 0) - 6; if (app.scrollTop > top) app.scrollTop = Math.max(0, top); }
  tabsCenter(ns);
}
function showApplied() {
  const a = document.querySelector('.applied'), app = $('#app'); if (!a || !app || showApplied.done === APPLIED) return; showApplied.done = APPLIED;
  const pv = $('#ipv') || $('#vpv'), top = a.getBoundingClientRect().top - app.getBoundingClientRect().top + app.scrollTop - (pv ? pv.offsetHeight : 0) - 8;
  const vis = a.getBoundingClientRect().top - (pv ? pv.getBoundingClientRect().bottom : 0);
  if (vis < 0 || a.getBoundingClientRect().bottom > innerHeight - 70) app.scrollTo({ top: Math.max(0, top), behavior: 'smooth' });
}
function tabsCenter(ns) { const t = $(ns === 'v' ? '#vsteps' : '#isteps'); if (!t) return; const a = t.querySelector('[aria-pressed="true"]'); if (a) t.scrollLeft = a.offsetLeft - (t.clientWidth - a.offsetWidth) / 2; }
function imSummary(S0) { return imWith(S0, () => { const L = []; imAllGroups().forEach(g => { if (!g.opts) return; const ls = selO(g.k).map(o => o[1]); if (ls.length) L.push(ls.join('・')); }); return L.join(' / '); }); }
function imWith(S0, fn) { const keep = IM.s; IM.s = S0; try { return fn(); } finally { IM.s = keep; } }
let IMV = [];
function imVariants() {
  IMV = [];
  const gs = IM.vmode === 'all' ? imAllGroups() : imAllGroups().filter(g => g.opts && !arr(IM.s[g.k]).length);
  if (!gs.some(g => g.opts && g.rnd !== false && !arr(IM.lock).includes(g.k))) return false;
  for (let i = 0; i < 4; i++) { const S0 = JSON.parse(JSON.stringify(IM.s)); randomStep(gs, S0, IM.lock); IMV.push(S0); }
  return true;
}
const IMCODE = 'AIP1.';
function imCode() { const o = { s: IM.s, f: IM.f, m: IM.mode, md: IM.md, ref: IM.ref, lock: arr(IM.lock) }; return IMCODE + btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
function imLoadCode(code) {
  const c = String(code || '').trim(); if (!c.startsWith(IMCODE)) return false;
  let o; try { let b = c.slice(IMCODE.length).replace(/-/g, '+').replace(/_/g, '/'); while (b.length % 4) b += '='; o = JSON.parse(decodeURIComponent(escape(atob(b)))); } catch (e) { return false; }
  if (!o || typeof o !== 'object' || typeof o.s !== 'object') return false;
  imPush(); IM.s = migS(o.s); IM.f = migF(o.f);
  if (D.imgmodes.some(m => m[0] === o.m)) IM.mode = o.m;
  IM.md = ['new', 'ref'].includes(o.md) ? o.md : (o.same ? 'ref' : 'new');
  if (o.ref && typeof o.ref === 'object') IM.ref = { imgs: arr(o.ref.imgs).filter(k => D.imgref[0].some(r => r[0] === k)), keep: arr(o.ref.keep).filter(k => D.imgref[1].some(r => r[0] === k)) };
  IM.lock = arr(o.lock).filter(k => IG(k)); saveIM(); return true;
}
function imHist(t) { if (!t || IM.md === 'edit' || IM.md === 'up') return; ST.imh = arr(ST.imh).filter(x => x.t !== t); ST.imh.unshift({ t, s: JSON.parse(JSON.stringify(IM.s)), f: Object.assign({}, IM.f), m: IM.mode, d: today() }); ST.imh = ST.imh.slice(0, 20); save(); }

/* ================= 動画 ================= */
const VGM = {}; D.vid.forEach(g => { VGM[g.k] = g; });
function VG(k) { return VGM[k] || IGM[k] || null; }
const VD = Object.assign({ s: { kind: 'kp' }, f: {}, mode: 'gem', step: 'what', how: 'text', ref: ['p'], ed: { part: '', nw: '' } }, ST.vd || {});
(function migVD() {
  VD.s = cleanS(VD.s, k => k === 'kind' ? IG('kind') : VG(k)); if (!VD.s.kind) VD.s.kind = 'kp';
  const F = {}; Object.entries(VD.f || {}).forEach(([k, v]) => { const g = VG(k); if (g && g.free !== undefined && typeof v === 'string') F[k] = v.slice(0, 400); }); VD.f = F;
  if (!D.vidhow.some(x => x[0] === VD.how)) VD.how = 'text';
  if (!D.vidmodes.some(x => x[0] === VD.mode)) VD.mode = 'gem';
  VD.ref = arr(VD.ref).filter(k => D.vidref.some(r => r[0] === k)); if (!VD.ed || typeof VD.ed !== 'object') VD.ed = { part: '', nw: '' }; VD.q = ''; VD.prq = '';
  if (VD.per && !(D.persons[1].some(x => x.id === VD.per) || arr(ST.persons).some(x => x && x.id === VD.per))) VD.per = null;
})();
const VDH = [];
function saveVD() { ST.vd = VD; save(); }
function vShown(g) { return gShown(g, VD.s, 'v'); }
function vSel(k) { const g = VG(k); if (!g || !g.opts || !vShown(g)) return []; const kd = kindOf(VD.s); return arr(VD.s[k]).map(id => g.opts.find(o => o[0] === id)).filter(o => o && optOK(g, o[0], kd, VD.s)); }
function vone(k, i) { const o = vSel(k)[0]; return o ? (o[i] || '') : ''; }
function vmany(k, i) { return vSel(k).map(o => o[i]).filter(Boolean); }
function vfr(k) { const g = VG(k); if (!g || !vShown(g)) return ''; return (VD.f[k] || '').trim(); }
function vSteps() { return D.vidsteps.filter(st => st[2].some(k => gVis(VG(k), VD.s))); }
function vCount() { let n = 0, all = 0; vSteps().forEach(([, , ks]) => ks.forEach(k => { const g = VG(k); if (!vShown(g)) return; all++; if (g.free !== undefined ? (VD.f[k] || '').trim() : arr(VD.s[k]).length) n++; })); return [n, all]; }
const MVK = ['mvp', 'mva', 'mvv', 'mvfood', 'mvobj', 'mvpl', 'mvland', 'mvarch', 'mvcr', 'mvdiag'];
function viewVideo() {
  if (LASTVIEW !== 'prompt:video' && !KEEPSTEP.v) { VD.step = 'what'; VD.q = ''; }
  KEEPSTEP.v = false;
  let h = `<h2>動画のプロンプト</h2><p class="lead">項目をタップして選ぶと、動画の生成（Gemini の動画・Gemini Omni など）に使える文になります。左の段（1 何を：用途と画風もここ）から順に選び、「次へ」で右へ進みます。選ばなかった所は AI にまかせます。</p>`;
  h += `<label class="f">作り方</label><div class="seg mode hs" role="group" aria-label="作り方">${D.vidhow.map(([k, l]) => `<button data-vhow="${k}" aria-pressed="${VD.how === k}">${esc(l)}</button>`).join('')}</div>`;
  if (VD.how === 'edit') {
    h += `<label class="f" for="ved_part">変えたい所</label><div class="chips" style="margin-bottom:6px">${D.videdit.map(k => `<button class="chip sm" data-vpart="${esc(k)}" aria-pressed="${VD.ed.part === k}">${esc(k)}</button>`).join('')}</div><input type="text" id="ved_part" value="${esc(VD.ed.part)}" placeholder="例：背景の車">`;
    h += `<label class="f" for="ved_nw">どう変えるか</label><input type="text" id="ved_nw" value="${esc(VD.ed.nw)}" placeholder="例：消す／青い自転車に替える">`;
    return h + vOut();
  }
  if (VD.how === 'i2v') h += `<p class="note">添付した画像を最初のコマにして動かします。画像に写っているものは、下の段で選ばなくてかまいません。動きとカメラを中心に選びます。</p>`;
  if (VD.how === 'fl') h += `<p class="note">1枚目を最初のコマ、2枚目を最後のコマにして、そのあいだを動画にします。あいだの動きとカメラを選びます。</p>`;
  if (VD.how === 'ref') h += `<label class="f">参照に使うもの</label><div class="chips">${D.vidref.map(r => `<button class="chip sm" data-vref="${r[0]}" aria-pressed="${arr(VD.ref).includes(r[0])}">${esc(r[1])}</button>`).join('')}</div>`;
  h += `<label class="f">何を写す</label><div class="seg mode hs" role="group" aria-label="何を写す">${IG('kind').opts.map(o => `<button data-vkind="${o[0]}" aria-pressed="${kindOf(VD.s) === o[0]}">${esc(o[1])}</button>`).join('')}</div>`;
  h += enToggle();
  const [n, all] = vCount();
  const steps = vSteps(); if (VD.step !== 'out' && !steps.some(x => x[0] === VD.step)) VD.step = steps[0][0];
  h += `<div class="ipv" id="vpv"><div class="ipvrow"><button class="btn sm" data-copy="video">コピー</button><button class="btn sm ghost" data-vundo="1" ${VDH.length ? '' : 'disabled'}>もどす</button><button class="btn sm ghost" data-vrandall="1">全部おまかせ</button><button class="btn sm ghost" data-selshow="v" aria-expanded="${!!SELOPEN.v}" id="vselb">選んだもの<b class="cntb" id="vcnt">${n}</b></button></div><div class="seg ist hs" role="group" aria-label="段" id="vsteps">${stepTabs('v')}</div></div><div id="vsel">${selHTML('v')}</div>`;
  h += `<div class="xbar osearch"><input type="search" id="vq" value="${esc(VD.q || '')}" placeholder="選択肢をさがす（例：ドローン）" aria-label="選択肢をさがす"></div>`;

  h += `<div id="vstep">${vStepHTML()}</div>`;
  setTimeout(() => { tabsCenter('v'); showApplied(); }, 0);
  return h;
}
function vGroupHTML(g) {
  const sel = arr(VD.s[g.k]);
  let h = `<div class="imgsel" data-g="${g.k}"><div class="row gh"><h4>${esc(g.k === 'bg' ? '場所' : g.t)}${g.one || g.free !== undefined ? '' : '<span class="cnt">（いくつでも）</span>'}</h4>`;
  if (g.opts && sel.length) h += `<button class="gbtn" data-vclr="${g.k}" aria-label="${esc(g.t)}を選ばない">選ばない</button>`;
  h += `</div>`;
  if (g.note) h += `<p class="note gnote">${esc(g.note)}</p>`;
  h += careNGNote(g, VD.s);
  const gw = gWhy(g, VD.s, 'v'); if (gw) h += `<p class="note gnote goffn">${esc(gw.msg)}</p>`;
  if (g.free !== undefined) h += `<input type="text" data-vf="${g.k}" value="${esc(VD.f[g.k] || '')}" placeholder="${esc(g.free)}" aria-label="${esc(g.t)}">`;
  else { const kd = kindOf(VD.s), [dh, os, f] = divChips(g, g.opts, 'v', sel); h += dh + `<div class="chips">${os.map(o => (f ? '' : divLab(g, o[0], os)) + optChip(g, o, sel, kd, VD.s, 'vm')).join('')}</div>`; }
  return h.replace('<div class="imgsel" ', `<div class="imgsel${gw ? ' goff' : ''}" `) + `</div>`;
}
function vStepHTML() {
  if ((VD.q || '').trim()) return optSearchHTML('v');
  if (VD.step === 'out') return appliedHTML('v') + vOut();
  const st = D.vidsteps.find(x => x[0] === VD.step); let h = appliedHTML('v');
  if (VD.step === 'what') h += trLink('v') + presetBox(D.vidpresets, VD.prc, 'vprc', 'vpre', 'おすすめセット', 'v') + personHTML('v') + partHTML('wear', 'v') + partHTML('hair', 'v');
  const gs = st[2].map(VG).filter(g => gVis(g, VD.s));
  h += jumpHTML(gs, 'v') + recentHTML('v', gs);
  gs.forEach(g => { h += vGroupHTML(g); });
  const steps = vSteps(), i = steps.findIndex(x => x[0] === VD.step), L = steps.length;
  h += `<div class="row stepnav"><button class="btn ghost sm" data-vrand="1">この段をおまかせ</button><span style="flex:1"></span>${i > 0 ? `<button class="btn ghost sm" data-vst="${steps[i - 1][0]}">← 前へ</button>` : ''}<button class="btn sm" data-vst="${i < L - 1 ? steps[i + 1][0] : 'out'}">${i < L - 1 ? '次へ →' : 'できあがりへ →'}</button></div>`;
  h += `<div class="box mini"><div class="row"><b style="flex:1">いまのプロンプト</b><button class="chip sm" data-vst="out">全部を見る</button></div><div class="out clamp" id="vout">${esc(buildVideo())}</div></div>`;
  return h;
}
function vOut() {
  let h = `<div class="box warn"><p class="note" style="margin:0">性的な表現や、露出・体の線を強調する選択肢は入れていません。水着や体の線が出やすい衣装には、「成人として、上品に」の文が自動で入ります。実在の人に似せる指定、子どもの指定、作家名・作品名・キャラクター名は入れていません。音や声も、実在の人に似せないでください。添付する画像と動画は、使ってよいものだけにしてください。</p></div>`;
  h += `<label class="f">出力の形</label><div class="chips">${D.vidmodes.map(([k, l]) => `<button class="chip sm" data-vmode="${k}" aria-pressed="${VD.mode === k}">${esc(l)}</button>`).join('')}</div>`;
  h += `<div class="sticky"><div class="row"><b style="flex:1">できあがり</b><button class="btn sm" data-copy="video">コピー</button><button class="btn sm ghost" data-savev="1">保存</button><button class="btn sm ghost" data-vreset="1">リセット</button></div></div><div class="out olk" id="vout">${linkOut('v')}</div><p class="mut olhint">下線の言葉をタップすると、その選択肢の所へ移って変えられます。</p><div id="vtr">${trHTML('v')}</div><div id="vchk">${checkVideo()}</div>`;
  h += sbHTML();
  if (VD.how !== 'edit') h += mySaveHTML('v');
  h += `<h3>書き方のコツ（Google の公式の資料から）</h3><ul class="srcl ks"><li>主題・動作・場面に加えて、カメラの位置と動き、構図、ピントとレンズ、雰囲気を書く。</li><li>音は別の文で書く。セリフはかぎかっこで、人物に「言う」とつける。</li><li>1つのショットにしたいときは「1つの続いたショットで、場面は切りかえない」と書く。</li><li>時間で動きを分けるときは「3秒後に」や [0-3秒] のように書く。</li><li>入れたくないものも、文の中に書く（Gemini Omni には negative prompt の設定がない）。</li><li>参照の画像は、最初のコマではなく見た目をそろえるために使う、と書き分ける。</li><li>直すときは、変える所をしぼって「ほかはそのまま」とつける。</li><li>長さ・解像度は道具でちがう。Gemini Omni 1.2 Flash は3〜15秒。1080p と 4K は、作ったあとに高画質にする。</li></ul><div class="chips">${['video', 'imgprompt', 'c2pa'].map(cardChip).join('')}</div>${srcList(['g_omni', 'g_omni12', 'g_video', 'g_veoguide', 'g_veo'])}`;
  return h;
}
function vWho(en) {
  const kd = kindOf(VD.s), w = vfr('vsubj'), sub = en ? 3 : 2;
  if (w) return w;
  if (PKS.includes(kd)) {
    if (en) { const base = kd === 'kf' ? 'woman' : kd === 'km' ? 'man' : 'person', n = VD.s.num || 'n1', rg = vone('region', 3); let s = n === 'n1' ? `${an(rg || base)} ${rg ? rg + ' ' : ''}${base}` : plural(base, n); if (vone('age', 3)) s += ' ' + vone('age', 3).replace('their', n === 'n1' ? (kd === 'kf' ? 'her' : kd === 'km' ? 'his' : 'their') : 'their'); return s; }
    return `${vone('num', 2) || '1人の'}${vone('age', 2)}${vone('region', 2)}${kd === 'kf' ? '女性' : kd === 'km' ? '男性' : '人物'}`;
  }
  const art = x => x ? `${an(x)} ${x}` : '';
  if (kd === 'ka') { const nm = vone('dogb', sub) || vone('catb', sub) || vone('ani', sub); return en ? (art(nm) || 'an animal') : (nm || '動物'); }
  if (kd === 'kv') { if (en) return art([vone('vera', 3), vone('veh', 3)].filter(Boolean).join(' ')) || 'a vehicle'; return `${vone('vera', 2)}${vone('veh', 2)}` || '乗り物'; }
  if (kd === 'kcr') return en ? (art(vone('crtype', 3)) || 'an imaginary creature') : (vone('crtype', 2) || '空想の生き物');
  const k = { kfood: 'fdish', kobj: 'otype', kpl: 'plant', kland: 'terrain', karch: 'btype', kdiag: 'dtype' }[kd];
  return vone(k, sub) || (en ? 'the subject' : KN2[kd]);
}
function vLooks(en) {
  const i = en ? 3 : 2, L = [];
  if (vone('build', i)) L.push(vone('build', i));
  const hc = vone('hcol', i), hr = [vone('hlen', i), en && hc && !/hair/.test(hc) ? hc + ' hair' : hc].filter(Boolean); if (hr.length) L.push(en ? hr.join(', ') : hr.length === 2 ? `${hr[0]}の${hr[1]}` : vone('hlen', i) ? hr[0] + 'の髪' : hr[0]);
  ['wtheme', 'job'].forEach(k => { const v = vone(k, i); if (v) L.push(v); });
  const wc = vmany('wcol', i); if (wc.length) L.push(en ? 'clothes in ' + wc.join(' and ') : wc.join('と') + 'の服');
  return L;
}
const VSUBJ = ['num', 'age', 'region', 'ani', 'dogb', 'catb', 'veh', 'vera', 'fdish', 'otype', 'plant', 'terrain', 'btype', 'crtype', 'dtype'];
function vFromImg() { return ['i2v', 'fl'].includes(VD.how) && !vfr('vsubj') && !VSUBJ.some(k => vSel(k).length); }
function vPre(en) {
  const H = VD.how;
  if (H === 'i2v') return en ? 'Animate the attached image, using it as the first frame. Keep the people, objects and background in the image as they are.' : '添付した画像を最初のコマにして、動かしてください。画像の人物・物・背景は、そのままにしてください。';
  if (H === 'fl') return en ? 'Use Image 1 as the first frame and Image 2 as the last frame, and create a video that moves naturally between them.' : '1枚目の画像を最初のコマ、2枚目の画像を最後のコマにして、そのあいだを自然につないだ動画にしてください。';
  if (H === 'ref') {
    const R = D.vidref.filter(r => arr(VD.ref).includes(r[0])); if (!R.length) return '';
    if (en) return `References: ${R.map((r, i) => `Image ${i + 1} is ${r[3]}`).join('. ')}. Keep them consistent from start to finish. Use the references for appearance only, not as the literal first frame.`;
    return `添付した参照（${R.map((r, i) => `${i + 1}つ目は${r[2]}`).join('、')}）と同じ見た目を、最初から最後まで保ってください。参照は見た目をそろえるために使い、最初のコマにはしないでください。`;
  }
  return '';
}
function buildVideo() {
  const m = VD.mode, H = VD.how;
  if (H === 'edit') {
    const part = VD.ed.part.trim() || '〔変えたい所〕', nw = VD.ed.nw.trim() || '〔新しい内容〕';
    if (m === 'en') return `In this video, change only the ${part} as follows: ${nw}. Keep everything else the same.\n（日本語の欄は英語に直すと確実です）`;
    if (m === 'head') return `次の動画を直してください。\n【変える所】${part}\n【どう変えるか】${nw}\n【注意】ほかはそのまま`;
    return `この動画の${part}を、次のように変えてください：${nw}。ほかはそのままにしてください。`;
  }
  const kd = kindOf(VD.s), P = PKS.includes(kd), noAu = arr(VD.s.vaudio).includes('vo_none');
  const mv = MVK.flatMap(k => vmany(k, m === 'en' ? 3 : 2)), act = vfr('vact'), tl = vfr('vtime'), line = vfr('vline'), narr = vfr('vnarr'), sfx = vfr('vsfx'), ext = vfr('vextra');
  const au = arr(VD.s.vaudio);
  if (m === 'en') {
    const s = [], pre = vPre(true); if (pre) s.push(pre);
    if (vone('vpurpose', 3)) s.push(`Purpose: ${vone('vpurpose', 3)}`);
    const FI = vFromImg(), who = FI ? 'the subject in the image' : vWho(true), bg = vone('bg', 3);
    if (FI) { if (vone('vstyle', 3)) s.push(`${vone('vstyle', 3)}.`); const tw = [vone('time', 3), vone('weather', 3)].filter(Boolean); if (tw.length) s.push(`Time and weather: ${tw.join(', ')}.`); } else s.push(`${vone('vstyle', 3) || 'A video'} of ${who}${bg ? bgAt(bg) : ''}${[vone('time', 3), vone('weather', 3)].filter(Boolean).map(x => ' ' + x).join('')}.`);
    const lk = vLooks(true); if (lk.length) s.push(`Appearance: ${lk.join(', ')}.`);
    if (mv.length) s.push(`Action: ${P || ['ka', 'kv', 'kcr', 'kobj'].includes(kd) ? 'the subject ' : ''}${mv.join(', then ')}.`);
    if (P && vone('expr', 3)) s.push(`Expression: ${vone('expr', 3)}.`);
    if (act) s.push(act + (/[.。]$/.test(act) ? '' : '.'));
    if (tl) s.push(`Timing: ${tl}${/[.。]$/.test(tl) ? '' : '.'}`);
    if (vone('vspeed', 3)) s.push(vone('vspeed', 3));
    const cam = [vone('vshot', 3), vone('vdir', 3), vone('vangle', 3)].filter(Boolean); if (cam.length) s.push(`Shot: ${cam.join(', ')}.`);
    ['vmove', 'vcamspd', 'vlens', 'vcut', 'vtrans'].forEach(k => { if (vone(k, 3)) s.push(vone(k, 3)); });
    if (vmany('vfx', 3).length) s.push(`Visual effects: ${vmany('vfx', 3).join('; ')}.`);
    const env = [vone('event', 3), vone('sky', 3), vone('season', 3)].filter(Boolean); if (env.length) s.push(`Setting details: ${env.join(', ')}.`);
    if (vone('light', 3)) s.push(`Lighting: ${vone('light', 3)}.`);
    const col = [vone('tone', 3), ...vmany('mood', 3)].filter(Boolean); if (col.length) s.push(`Color and mood: ${col.join(', ')}.`);
    if (vone('vpace', 3)) s.push(vone('vpace', 3));
    if (noAu) s.push('Audio: no sound.');
    else {
      const A = [];
      vmany('vamb', 3).forEach(x => A.push(x)); if (vone('vmusic', 3)) A.push(vone('vmusic', 3)); if (sfx) A.push(sfx);
      if (au.includes('vo_sfx') && !sfx) A.push('fitting sound effects'); if (au.includes('vo_amb') && !vmany('vamb', 3).length) A.push('natural ambient sound'); if (au.includes('vo_music') && !vone('vmusic', 3)) A.push('background music');
      if (A.length) s.push(`Audio: ${A.join(', ')}.`);
      if (line) s.push(`${P ? 'The person' : 'A voice'} says ${vone('vvoice', 3) ? vone('vvoice', 3) + ', ' : ''}"${line}"`);
      if (narr) s.push(`A narrator says${vone('vvoice', 3) ? ' ' + vone('vvoice', 3) : ''}: "${narr}"`);
    }
    vmany('vreal', 3).forEach(x => s.push(x)); vmany('vavoid', 3).forEach(x => s.push(x));
    if (P && isCare(VD.s)) s.push(CARE_EN);
    if (vlowMod()) s.push(LOW_EN);
    if (perNow(true)) s.push(PERV_EN);
    if (ext) s.push(ext + (/[.。]$/.test(ext) ? '' : '.'));
    s.push([vone('vratio', 3), vone('vlen', 3), vone('vres', 3)].filter(Boolean).join(', ') + (vone('vratio', 3) || vone('vlen', 3) || vone('vres', 3) ? '.' : ''));
    if (vone('vtelop', 3)) s.push(vone('vtelop', 3));
    return s.filter(Boolean).join(' ') + '\n（日本語の欄は英語に直すと確実です）';
  }
  if (m === 'head') {
    const L = [], pre = vPre(false); if (pre) L.push(`【使い方】${pre}`);
    if (vone('vpurpose', 2)) L.push(`【用途】${vone('vpurpose', 2)}`);
    L.push(`【画風】${vone('vstyle', 2) || 'おまかせ'}`, `【主題】${vWho(false)}`);
    const lk = vLooks(false); if (lk.length) L.push(`【見た目】${lk.join('、')}`);
    if (mv.length || act) L.push(`【動き】${mv.concat(act ? [act] : []).join(' → ')}`);
    if (P && vone('expr', 2)) L.push(`【表情】${vone('expr', 2)}`);
    if (tl) L.push(`【時間ごとの動き】${tl}`);
    if (vone('vspeed', 2)) L.push(`【動きの速さ】${vone('vspeed', 2)}`);
    const pl = [vone('bg', 2), vone('event', 2), vone('sky', 2), vone('season', 2), vone('time', 2), vone('weather', 2)].filter(Boolean); if (pl.length) L.push(`【場所と時間】${pl.join('、')}`);
    const cam = [[vone('vshot', 2), vone('vdir', 2), vone('vangle', 2)].filter(Boolean).join('、'), vone('vmove', 2).replace(/。$/, ''), vone('vcamspd', 2), vone('vlens', 2), vone('vcut', 2), vone('vtrans', 2)].filter(Boolean); if (cam.length) L.push(`【カメラ】${cam.join('／')}`);
    if (vmany('vfx', 2).length) L.push(`【演出】${vmany('vfx', 2).join('／')}`);
    const lc = [vone('light', 2), vone('tone', 2), ...vmany('mood', 2)].filter(Boolean); if (lc.length) L.push(`【光と雰囲気】${lc.join('、')}`);
    if (vone('vpace', 2)) L.push(`【時間の流れ】${vone('vpace', 2)}`);
    if (noAu) L.push('【音】音なし');
    else {
      const A = [...vmany('vamb', 2), vone('vmusic', 2) && '音楽：' + vone('vmusic', 2), sfx && '効果音：' + sfx].filter(Boolean);
      L.push(`【音】${A.join('、') || (au.length ? vmany('vaudio', 2).join('、') : 'おまかせ')}`);
      if (line) L.push(`【セリフ】${P ? vWho(false) : '声'}が${vone('vvoice', 2)}「${line}」と言う`);
      if (narr) L.push(`【ナレーション】${vone('vvoice', 2)}「${narr}」`);
    }
    const q = vmany('vreal', 2).concat(vmany('vavoid', 2)); if (q.length) L.push(`【仕上がり】${q.join('、')}`);
    if (P && isCare(VD.s)) L.push(`【表現】${CARE_JA.replace(/。$/, '')}`);
    if (vlowMod()) L.push(`【下からの角度】${LOW_JA.replace(/。$/, '')}`);
    if (perNow(true)) L.push(`【同じ人物】${PERV_JA.replace(/。$/, '')}`);
    if (ext) L.push(`【付け足し】${ext}`);
    const fmt = [vone('vlen', 2), vone('vratio', 2) || '横長の16:9', vone('vres', 2)].filter(Boolean); L.push(`【長さ・向き・解像度】${fmt.join('・')}`);
    if (vone('vtelop', 2)) L.push(`【画面の文字】${vone('vtelop', 2)}`);
    return '次の内容で動画を作ってください。\n' + L.join('\n');
  }
  const s = [], pre = vPre(false); if (pre) s.push(pre);
  if (vone('vpurpose', 2)) s.push(`用途：${vone('vpurpose', 2)}。`);
  const FI = vFromImg();
  if (vone('vstyle', 2) || !FI) s.push(`${vone('vstyle', 2) || '動画'}。`);
  const who = FI ? (P ? '画像の人物' : kd === 'ka' ? '画像の動物' : kd === 'kv' ? '画像の乗り物' : '') : vWho(false), bg = vone('bg', 2);
  if (FI && !who) mv.forEach((x, i) => s.push(`${i ? 'それから、' : ''}${x}。`));
  else if (P || kd === 'ka' || kd === 'kv' || kd === 'kcr') { s.push(mv.length ? `${who}が${bg ? '、' + bg + 'で' : ''}、${mv[0]}。` : `${who}が${bg ? '、' + bg + 'に' : ''}いる。`); mv.slice(1).forEach(x => s.push(`それから、${x}。`)); }
  else { s.push(`主題は${who}。${bg ? '場所は' + bg + '。' : ''}`); mv.forEach((x, i) => s.push(`${i ? 'それから、' : ''}${x}。`)); }
  const lk = vLooks(false); if (lk.length) s.push(`見た目は、${lk.join('、')}。`);
  if (P && vone('expr', 2)) s.push(`表情は、${vone('expr', 2)}。`);
  if (act) s.push(act + (/[。.]$/.test(act) ? '' : '。'));
  if (tl) s.push(`時間ごとの動き：${tl}。`);
  if (vone('vspeed', 2)) s.push(vone('vspeed', 2) + '。');
  const env = [vone('event', 2), vone('sky', 2), vone('season', 2), vone('time', 2), vone('weather', 2)].filter(Boolean); if (env.length) s.push(env.join('、') + '。');
  const cam = [vone('vshot', 2), vone('vdir', 2), vone('vangle', 2)].filter(Boolean); if (cam.length) s.push(cam.join('、') + '撮る。');
  if (vone('vmove', 2)) s.push(vone('vmove', 2));
  ['vcamspd', 'vlens', 'vcut', 'vtrans'].forEach(k => { if (vone(k, 2)) s.push(vone(k, 2) + '。'); });
  vmany('vfx', 2).forEach(x => s.push(x + '。'));
  if (vone('light', 2)) s.push(`光は、${vone('light', 2)}。`);
  const col = [vone('tone', 2), ...vmany('mood', 2)].filter(Boolean); if (col.length) s.push(col.join('、') + '。');
  if (vone('vpace', 2)) s.push(vone('vpace', 2) + '。');
  let snd = '';
  if (noAu) snd = '\n音：入れない。';
  else {
    const A = [];
    if (vmany('vamb', 2).length) A.push(`まわりの音は、${vmany('vamb', 2).join('と')}。`); else if (au.includes('vo_amb')) A.push('まわりの環境音を入れる。');
    if (vone('vmusic', 2)) A.push(`音楽は、${vone('vmusic', 2)}。`); else if (au.includes('vo_music')) A.push('背景に音楽を入れる。');
    if (sfx) A.push(`効果音は、${sfx}。`); else if (au.includes('vo_sfx')) A.push('場面に合った効果音を入れる。');
    if (line) A.push(`${P ? who : '声'}が、${vone('vvoice', 2) ? vone('vvoice', 2) + '、' : ''}「${line}」と言う。`);
    if (narr) A.push(`ナレーション${vone('vvoice', 2) ? '（' + vone('vvoice', 2).replace(/で$|と$/, '') + '）' : ''}：「${narr}」`);
    if (A.length) snd = '\n音：' + A.join('');
  }
  const q = vmany('vreal', 2).concat(vmany('vavoid', 2)).map(x => x + '。').join('') + (P && isCare(VD.s) ? CARE_JA : '') + (vlowMod() ? LOW_JA : '') + (perNow(true) ? PERV_JA : '');
  const fmt = [vone('vratio', 2), vone('vlen', 2) && vone('vlen', 2) + 'の動画', vone('vres', 2) && '解像度は' + vone('vres', 2)].filter(Boolean);
  const tlp = vone('vtelop', 2) ? vone('vtelop', 2) + '。' : '';
  const tail = '\n' + q + tlp + (ext ? ext + (/[。.]$/.test(ext) ? '' : '。') : '') + (fmt.length ? fmt.join('、') + '。' : '');
  return (s.join('') + snd + tail).replace(/。。/g, '。').replace(/、、/g, '、').replace(/\n+$/, '');
}
function checkVideo() {
  if (VD.how === 'edit') return `<p class="mut">直すときは、変える所を1つにしぼり、「ほかはそのまま」とつけると、思わぬ所が変わりにくくなります。</p>`;
  const kd = kindOf(VD.s), mv = MVK.some(k => arr(VD.s[k]).length);
  const it = [[!!(VD.f.vsubj || '').trim() || VD.how !== 'text' || ['num', 'age', 'ani', 'veh', 'fdish', 'otype', 'plant', 'terrain', 'btype', 'crtype', 'dtype'].some(k => arr(VD.s[k]).length), '主題', '何が写るか（人物・動物・料理など）を決めます。', 'v:what:vsubj'],
    [mv || !!(VD.f.vact || '').trim(), '動き', '何がどう動くかを決めると、動画らしくなります。', 'v:act:vact'], [!!VD.s.bg || ['kland', 'karch', 'kdiag', 'kobj', 'kfood'].includes(kd) || VD.how !== 'text', '場所', '場所を決めると、場面がはっきりします。', chkStep('v', 'bg')],
    [!!VD.s.vmove, 'カメラの動き', 'カメラの動き（寄る・横に動くなど）を決めると、見せ方が安定します。', chkStep('v', 'vmove')], [!!VD.s.vshot, 'ショット', '写る範囲を決めると、構図が安定します。', chkStep('v', 'vshot')],
    [arr(VD.s.vaudio).length > 0 || arr(VD.s.vamb).length > 0 || !!VD.s.vmusic || !!(VD.f.vline || '').trim(), '音', '音の入れ方（音なし・環境音・音楽など）を決めます。', chkStep('v', 'vaudio')]];
  return chkBox('v', it) + cfHTML(imConflicts(VD.s));
}
function refreshVid() {
  const app = $('#app'), y = app.scrollTop;
  const st = $('#vstep'); if (st) st.innerHTML = vStepHTML();
  const c = $('#vcnt'); if (c) c.textContent = vCount()[0];
  const u = document.querySelector('[data-vundo]'); if (u) u.disabled = !VDH.length;
  updTabs('v');
  app.scrollTop = y;
}
function refreshVideoText() {
  const o = $('#vout'); if (o) { if (o.classList.contains('olk')) o.innerHTML = linkOut('v'); else o.textContent = buildVideo(); }
  const sbo = $('#sbout'); if (sbo) sbo.textContent = sbText();
  const c = $('#vchk'); if (c) c.innerHTML = checkVideo();
  const tr = $('#vtr'); if (tr) tr.innerHTML = trHTML('v');
  const n = $('#vcnt'); if (n) n.textContent = vCount()[0];
  updTabs('v');
}
function vPush() { VDH.push(JSON.stringify({ s: VD.s, f: VD.f })); if (VDH.length > 40) VDH.shift(); }

/* ---------- 操作 ---------- */
function toggleIn(list, v) { const a = arr(list); return a.includes(v) ? a.filter(x => x !== v) : a.concat(v); }
function imgClick(d, b) {
  if (!(d.impre || d.immy || d.impset || d.vpre || d.vmy || d.vpset || d.imper || d.vper || d.impervary || d.imprc || d.vprc || d.prexp || d.selshow || d.divf || d.jump || d.ist === 'out' || d.vst === 'out')) APPLIED = null;
  if (d.purec) { const [, pend] = purecPend(); if (!pend.length) return true; imPush(); pend.forEach(([k, x, one]) => { if (one) IM.s[k] = x; else IM.s[k] = Array.from(new Set(arr(IM.s[k]).concat([x]))); }); saveIM(); refreshIm(); toast(`この用途のおすすめを ${pend.length} 個入れました（「もどす」で元にもどせます）`); return true; }
  if (d.olink) { const [ns, k, id] = d.olink.split(':'), st = (ns === 'v' ? D.vidsteps : D.imgsteps).find(x => x[2].includes(k)); if (!st) return true; if (ns === 'v') { VD.step = st[0]; saveVD(); } else { IM.step = st[0]; saveIM(); } render(true); trJump(ns, k, id); return true; }
  if (d.sbon) { const sb = sbInit(); sb.on = !sb.on; if (sb.on && !sb.cuts.slice(0, sb.n).some(c => c.shot || c.move || c.role)) sbAuto(); saveVD(); render(true); return true; }
  if (d.sbn) { const sb = sbInit(); sb.n = +d.sbn; if (!sb.cuts.slice(0, sb.n).some(c => c.shot || c.move || c.role) || confirm('おまかせのカット割りで入れなおしますか？（「キャンセル」なら、いまの内容を残します）')) sbAuto(); saveVD(); render(true); return true; }
  if (d.sbout) { sbInit().out = d.sbout; saveVD(); render(true); return true; }
  if (d.sbauto) { sbAuto(); saveVD(); render(true); toast('おまかせでカットを割りました'); return true; }
  if (d.sbset) { const [i, f, v] = d.sbset.split('|'), c = sbInit().cuts[+i]; if (!c) return true; const val = f === 'sec' ? +v : v; c[f] = String(c[f]) === String(val) && f !== 'sec' ? '' : val; saveVD(); render(true); return true; }
  if (d.copysb) { copy(sbText()); return true; }
  if (d.chkgo) { const [ns, st, k] = d.chkgo.split(':'); if (ns === 'v') { VD.step = st; saveVD(); } else { IM.step = st; saveIM(); } render(true); trJump(ns, k, ''); return true; }
  if (d.enshow) { ENSHOW = !ENSHOW; try { localStorage.setItem('ai_enshow', ENSHOW ? '1' : '0'); } catch (e) {} render(true); return true; }
  if (d.trgo) { V.pt = 'new'; V.xu = null; render(); return true; }
  if (d.trc) { TRC = d.trc; render(true); return true; }
  if (d.trmore) { PREXP[d.trmore] = !PREXP[d.trmore]; render(true); return true; }
  if (d.truse) { const [ns, k, id] = d.truse.split(':'); if (trUse(ns, k, id)) { render(); trJump(ns, k, id); } return true; }
  if (d.trvpre) { const pr = D.vidpresets.find(x => x.id === d.trvpre); if (!pr) return true; vPush(); VD.s = JSON.parse(JSON.stringify(pr.s)); VD.f = Object.assign({}, pr.f || {}); VD.how = pr.how || 'text'; VD.step = 'what'; saveVD(); KEEPSTEP.v = true; APPLIED = { ns: 'v', name: pr.name, n: setSum(pr, 'v')[0] }; V.pt = 'video'; render(); showApplied(); return true; }
  if (d.trpre) { const pr = D.presets.find(x => x.id === d.trpre); if (!pr) return true; imPush(); IM.s = JSON.parse(JSON.stringify(pr.s)); IM.f = Object.assign({}, pr.f || {}); IM.md = 'new'; IM.step = 'use'; IMV = []; saveIM(); KEEPSTEP.i = true; APPLIED = { ns: 'i', name: pr.name, n: setSum(pr, 'i')[0] }; V.pt = 'image'; render(); showApplied(); return true; }
  if (d.jump) { const el = document.querySelector('[data-g="' + d.jump + '"]'), app = $('#app'), pv = $('#ipv') || $('#vpv'); if (el && app) app.scrollTo({ top: el.getBoundingClientRect().top - app.getBoundingClientRect().top + app.scrollTop - (pv ? pv.offsetHeight : 0) - 8, behavior: 'smooth' }); return true; }
  if (d.copy === 'image') { const t = buildImage(); imHist(t); copy(t); return true; }
  if (d.copy === 'video') { copy(buildVideo()); return true; }
  if (d.savei || d.savev) {
    const t = d.savev ? buildVideo() : buildImage();
    const nm = d.savev ? '動画：' + (vWho(false) || '') : '画像：' + (IM.md === 'edit' ? '直す' : IM.md === 'up' ? '高画質に' : (one('style', 1) || KN2[kindOf()]) + (fr('what') ? '・' + fr('what') : ''));
    ST.saved.unshift({ n: nm, t, d: today() }); ST.saved = ST.saved.slice(0, 50); save(); toast('保存しました'); return true;
  }
  if (d.imtr) { copy(trPrompt(d.imtr === 'v' ? buildVideo() : buildImage())); return true; }
  if (d.immd) { if (IM.md !== d.immd) IM.step = 'use'; IM.md = d.immd; IMV = []; saveIM(); render(true); return true; }
  if (d.imkind) { if (kindOf() !== d.imkind) { imPush(); IM.s.kind = d.imkind; IM.step = 'use'; IMV = []; saveIM(); } render(true); return true; }
  if (d.im) {
    const [k, id] = d.im.split(':'); const g = IG(k); if (!g) return true;
    const was = arr(IM.s[k]).includes(id), pre = [];
    if (!was) {
      const w = optWhy(g, id, kindOf(), IM.s), gw = gWhy(g, IM.s);
      if ((w && !w.fix) || (gw && gw.block)) { toast(w && !w.fix ? w.msg : gw.msg); return true; }
      imPush(); if (gw && gw.fix) pre.push(gw.fix(IM.s)); if (w && w.fix) pre.push(w.fix(IM.s));
    } else imPush();
    if (g.one) IM.s[k] = IM.s[k] === id ? '' : id; else IM.s[k] = toggleIn(IM.s[k], id);
    if (!arr(IM.s[k]).length) delete IM.s[k];
    if (!was) recentPush('i', k, id);
    saveIM(); refreshIm();
    if (pre.length) { const o = g.opts.find(x => x[0] === id); toast(pre.join('、') + `「${o ? o[1] : ''}」を選びました（「もどす」で元にもどせます）`); }
    return true;
  }
  if (d.imclr) { imPush(); delete IM.s[d.imclr]; saveIM(); refreshIm(); return true; }
  if (d.divf) { const i = d.divf.indexOf('|'), key = d.divf.slice(0, i); DIVF[key] = d.divf.slice(i + 1); key[0] === 'v' ? refreshVid() : refreshIm(); return true; }
  if (d.impset) {
    const p = (D.partsets || []).find(x => x.id === d.impset); if (!p) return true;
    imPush(); const st = D.imgsteps.find(x => x[0] === p.step), lock = arr(IM.lock);
    st[2].forEach(k => { const g = IG(k); if (g && g.opts && !lock.includes(k)) delete IM.s[k]; });
    Object.entries(p.s).forEach(([k, v]) => { if (!lock.includes(k)) IM.s[k] = Array.isArray(v) ? v.slice() : v; });
    IMV = []; saveIM(); APPLIED = { ns: 'i', name: p.name, n: Object.keys(p.s).length }; refreshIm(); showApplied(); return true;
  }
  if (d.vpset) {
    const p = (D.partsets || []).find(x => x.id === d.vpset); if (!p) return true;
    vPush(); const keys = vPartKeys(p.step);
    keys.forEach(k => { delete VD.s[k]; });
    Object.entries(p.s).forEach(([k, v]) => { if (keys.includes(k)) VD.s[k] = Array.isArray(v) ? v.slice() : v; });
    saveVD(); APPLIED = { ns: 'v', name: p.name, n: Object.keys(p.s).filter(k => keys.includes(k)).length }; refreshVid(); showApplied(); return true;
  }
  if (d.prexp) {
    const k = d.prexp, wasOpen = !!PREXP[k]; PREXP[k] = !wasOpen;
    const part = k.startsWith('part:') || k.startsWith('per:'), ns = part ? k.split(':')[1] : k[0];
    if (part) { ns === 'v' ? refreshVid() : refreshIm(); }
    else { const el = $('#' + ns + 'prl'); if (el) el.innerHTML = presetList(ns === 'v' ? D.vidpresets : D.presets, ns, ns === 'v' ? VD.prc : IM.prc); }
    if (wasOpen) { const btn = document.querySelector('[data-prexp="' + k + '"]'), app = $('#app'), pv = $('#ipv') || $('#vpv'); const box = btn && btn.closest('.setbox'); if (box && app && box.getBoundingClientRect().top < (pv ? pv.getBoundingClientRect().bottom : 0)) app.scrollTop += box.getBoundingClientRect().top - (pv ? pv.getBoundingClientRect().bottom : 0) - 8; }
    return true;
  }
  if (d.selshow) { const ns = d.selshow; SELOPEN[ns] = !SELOPEN[ns]; b.setAttribute('aria-expanded', SELOPEN[ns]); const p = $('#' + ns + 'sel'); if (p) p.innerHTML = selHTML(ns); return true; }
  if (d.imfclr) { imPush(); delete IM.f[d.imfclr]; saveIM(); render(true); return true; }
  if (d.vfclr) { vPush(); delete VD.f[d.vfclr]; saveVD(); render(true); return true; }
  if (d.imysave || d.vmysave) {
    const V = !!d.vmysave, ns = V ? 'v' : 'i', inp = $('#' + ns + 'myname'), L = myList(ns);
    if (L.length >= 50) { toast('マイセットは50件までです。いらないものを消してください'); return true; }
    const sum = V ? (vWho(false) + (vone('wtheme', 1) ? '・' + vone('wtheme', 1) : '')) : imSummary(IM.s).split(' / ').slice(0, 3).join('・');
    const name = ((inp && inp.value) || '').trim().slice(0, 40) || (sum || (V ? '動画のセット' : '画像のセット')).slice(0, 40);
    const it = { id: 'my' + Date.now().toString(36), name, s: JSON.parse(JSON.stringify(V ? VD.s : IM.s)), f: Object.assign({}, V ? VD.f : IM.f), d: today() };
    if (V) it.how = VD.how; else it.md = IM.md === 'ref' ? 'ref' : 'new';
    if (V) ST.myvd = [it].concat(L); else ST.myim = [it].concat(L);
    save(); if (inp) inp.value = ''; toast('「' + name + '」をマイセットに保存しました'); render(true); return true;
  }
  if (d.immy || d.vmy) {
    const V = !!d.vmy, x = myList(V ? 'v' : 'i').find(y => y.id === (d.immy || d.vmy)); if (!x) return true;
    if (V) { vPush(); VD.s = cleanS(x.s, VG); VD.s.kind = x.s.kind || 'kp'; VD.f = Object.assign({}, x.f || {}); if (x.how && D.vidhow.some(h => h[0] === x.how)) VD.how = x.how; saveVD(); }
    else { imPush(); IM.s = migS(x.s); IM.f = migF(x.f || {}); IM.md = x.md === 'ref' ? 'ref' : 'new'; IMV = []; saveIM(); }
    APPLIED = { ns: V ? 'v' : 'i', name: x.name, n: setSum(x, V ? 'v' : 'i')[0] }; render(true); return true;
  }
  if (d.immydel || d.vmydel) {
    const V = !!d.vmydel, id = d.immydel || d.vmydel, x = myList(V ? 'v' : 'i').find(y => y.id === id); if (!x) return true;
    if (!confirm('マイセット「' + x.name + '」を消しますか？')) return true;
    if (V) ST.myvd = myList('v').filter(y => y.id !== id); else ST.myim = myList('i').filter(y => y.id !== id);
    save(); toast('消しました'); V ? refreshVid() : refreshIm(); return true;
  }
  if (d.imprc) { IM.prc = d.imprc; IM.prq = ''; saveIM(); refreshIm(); return true; }
  if (d.vprc) { VD.prc = d.vprc; VD.prq = ''; saveVD(); refreshVid(); return true; }
  if (d.vpre) { const pr = D.vidpresets.find(x => x.id === d.vpre); if (!pr) return true; vPush(); VD.s = JSON.parse(JSON.stringify(pr.s)); VD.f = Object.assign({}, pr.f || {}); VD.how = pr.how || 'text'; saveVD(); APPLIED = { ns: 'v', name: pr.name, n: setSum(pr, 'v')[0] }; render(true); return true; }
  if (d.impre) { const pr = D.presets.find(x => x.id === d.impre); if (!pr) return true; imPush(); IM.s = JSON.parse(JSON.stringify(pr.s)); IM.f = Object.assign({}, pr.f || {}); IM.md = 'new'; IMV = []; saveIM(); APPLIED = { ns: 'i', name: pr.name, n: setSum(pr, 'i')[0] }; render(true); return true; }
  if (d.imper || d.vper) {
    const V = !!d.vper, p = perFind(V ? d.vper : d.imper); if (!p) return true;
    perApply(p, V); V ? render(true) : render(true); showApplied(); return true;
  }
  if (d.imperoff || d.vperoff) {
    if (d.vperoff) { VD.per = null; saveVD(); render(true); toast('人物をはずしました（選んだ項目はそのまま）'); return true; }
    IM.per = null; IM.lock = arr(IM.lock).filter(k => !PERK.includes(k)); saveIM(); render(true); toast('人物をはずし、顔・髪・体の固定をとりました（選んだ項目はそのまま）'); return true;
  }
  if (d.impervary) { const w = perVary(); if (!w) toast('変えられる服装のセットがありません'); else { render(true); showApplied(); } return true; }
  if (d.impersave || d.impersave2) {
    const s0 = perSaveS(); if (Object.keys(s0).length < 3) { toast('顔・髪・体の項目を、3つ以上選んでから保存してください'); return true; }
    const L = perList();
    if (d.impersave2) { const x = L.find(y => y.id === IM.per); if (!x) return true; x.s = s0; x.kind = kindOf(IM.s); ST.persons = L; save(); toast('「' + x.name + '」を上書きしました'); render(true); return true; }
    if (L.length >= PERMAX) { toast('人物は' + PERMAX + '人までです。いらない人物を消してください'); return true; }
    const inp = $('#ipername'), name = ((inp && inp.value) || '').trim().slice(0, 30) || ('人物' + (L.length + 1));
    const x = { id: 'pr' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), name, kind: kindOf(IM.s), s: s0 };
    ST.persons = L.concat([x]); save(); IM.per = x.id;
    IM.lock = Array.from(new Set(arr(IM.lock).concat(PERK.filter(k => { const g = IG(k); return g && g.opts && g.rnd !== false; })))); saveIM();
    toast('「' + name + '」を保存し、顔・髪・体を固定しました'); render(true); return true;
  }
  if (d.perdel) {
    const L = perList(), x = L.find(y => y.id === d.perdel); if (!x) return true;
    if (!confirm('人物「' + x.name + '」を消しますか？')) return true;
    ST.persons = L.filter(y => y.id !== x.id); save();
    if (IM.per === x.id) { IM.per = null; IM.lock = arr(IM.lock).filter(k => !PERK.includes(k)); saveIM(); }
    if (VD.per === x.id) { VD.per = null; saveVD(); }
    render(true); return true;
  }
  if (d.imper2ref) { IM.md = 'ref'; IM.ref.keep = Array.from(new Set(arr(IM.ref.keep).concat(['face', 'hair', 'hcol', 'body']))); IMV = []; saveIM(); render(true); toast('「添付画像をもとに作る」にしました。1枚目にできた画像を添付します'); return true; }
  if (d.imlock) { IM.lock = toggleIn(IM.lock, d.imlock); saveIM(); refreshIm(); return true; }
  if (d.imrandall) { imPush(); randomStep(imAllGroups(), IM.s, IM.lock); randomStep(imAllGroups().filter(g => !arr(IM.s[g.k]).length && g.when), IM.s, IM.lock); saveIM(); toast(arr(IM.lock).length ? '固定した項目のほかを、おまかせにしました' : '全部おまかせにしました'); render(true); return true; }
  if (d.imrand) { imPush(); const st = D.imgsteps.find(x => x[0] === IM.step); if (st) randomStep(st[2].map(IG).filter(g => gShown(g)), IM.s, IM.lock); saveIM(); refreshIm(); return true; }
  if (d.imundo) { const last = IMH.pop(); if (!last) return true; const o = JSON.parse(last); IM.s = o.s; IM.f = o.f; saveIM(); render(true); return true; }
  if (d.imvar) { if (!imVariants()) toast(IM.vmode === 'all' ? '変えられる項目がありません（固定を外してください）' : '決めていない項目がありません。「固定のほかは全部変える」を選んでください'); else render(true); return true; }
  if (d.imvmode) { IM.vmode = d.imvmode; IMV = []; saveIM(); render(true); return true; }
  if (d.imvcopy !== undefined) { const S0 = IMV[+d.imvcopy]; if (!S0) return true; const t = imWith(S0, buildImage); imWith(S0, () => imHist(t)); copy(t); return true; }
  if (d.imvuse !== undefined) { const S0 = IMV[+d.imvuse]; if (!S0) return true; imPush(); IM.s = JSON.parse(JSON.stringify(S0)); IMV = []; saveIM(); toast('この案にしました'); render(true); return true; }
  if (d.imcodecopy) { copy(imCode()); return true; }
  if (d.imcodeshare) { share(imCode()); return true; }
  if (d.imcodeload) { const v = ($('#imcodein') || {}).value; if (imLoadCode(v)) { IMV = []; toast('読みこみました'); render(true); } else toast('コードを読めませんでした'); return true; }
  if (d.imhuse !== undefined) { const x = arr(ST.imh)[+d.imhuse]; if (!x) return true; imPush(); IM.s = migS(x.s || {}); IM.f = migF(x.f || {}); if (x.m && D.imgmodes.some(m => m[0] === x.m)) IM.mode = x.m; if (IM.md === 'edit' || IM.md === 'up') IM.md = 'new'; saveIM(); toast('戻しました'); render(true); return true; }
  if (d.imhcopy !== undefined) { const x = arr(ST.imh)[+d.imhcopy]; if (x) copy(x.t); return true; }
  if (d.imhclr) { if (!confirm('画像のプロンプトの履歴を消しますか？')) return true; ST.imh = []; save(); render(true); return true; }
  if (d.ist) { IM.q = ''; const q = $('#imq'); if (q) q.value = ''; goStep(d.ist, 'i'); return true; }
  if (d.iqclr) { IM.q = ''; const q = $('#imq'); if (q) q.value = ''; refreshIm(); return true; }
  if (d.vqclr) { VD.q = ''; const q = $('#vq'); if (q) q.value = ''; refreshVid(); return true; }
  if (d.immode) { IM.mode = d.immode; saveIM(); render(true); return true; }
  if (d.immjraw) { IM.mjo.raw = !IM.mjo.raw; saveIM(); b.setAttribute('aria-pressed', IM.mjo.raw); refreshImage(); return true; }
  if (d.immjst !== undefined) { IM.mjo.st = d.immjst; saveIM(); document.querySelectorAll('[data-immjst]').forEach(x => x.setAttribute('aria-pressed', x.dataset.immjst === IM.mjo.st)); refreshImage(); return true; }
  if (d.imkeep) { IM.ed.keep = toggleIn(IM.ed.keep, d.imkeep); saveIM(); b.setAttribute('aria-pressed', IM.ed.keep.includes(d.imkeep)); refreshImage(); return true; }
  if (d.impart) { IM.ed.part = IM.ed.part === d.impart ? '' : d.impart; saveIM(); render(true); return true; }
  if (d.imrimg) { IM.ref.imgs = toggleIn(IM.ref.imgs, d.imrimg); IMV = []; saveIM(); render(true); return true; }
  if (d.imrkeep) { IM.ref.keep = toggleIn(IM.ref.keep, d.imrkeep); IMV = []; saveIM(); render(true); return true; }
  if (d.imupf) { IM.up.fix = toggleIn(IM.up.fix, d.imupf); saveIM(); b.setAttribute('aria-pressed', IM.up.fix.includes(d.imupf)); refreshImage(); return true; }
  if (d.imupk) { IM.up.keep = toggleIn(IM.up.keep, d.imupk); saveIM(); b.setAttribute('aria-pressed', IM.up.keep.includes(d.imupk)); refreshImage(); return true; }
  if (d.imups) { IM.up.size = IM.up.size === d.imups ? '' : d.imups; saveIM(); document.querySelectorAll('[data-imups]').forEach(x => x.setAttribute('aria-pressed', x.dataset.imups === IM.up.size)); refreshImage(); return true; }
  if (d.imreset) { imPush(); IM.s = { kind: kindOf() }; IM.f = {}; IMV = []; IM.ed = { part: '', nw: '', keep: [] }; IM.step = 'use'; saveIM(); render(true); return true; }
  /* 動画 */
  if (d.vhow) { if (VD.how !== d.vhow) VD.step = 'what'; VD.how = d.vhow; saveVD(); render(true); return true; }
  if (d.vkind) { if (kindOf(VD.s) !== d.vkind) { vPush(); VD.s.kind = d.vkind; VD.step = 'what'; saveVD(); } render(true); return true; }
  if (d.vref) { VD.ref = toggleIn(VD.ref, d.vref); saveVD(); b.setAttribute('aria-pressed', VD.ref.includes(d.vref)); refreshVideoText(); return true; }
  if (d.vpart) { VD.ed.part = VD.ed.part === d.vpart ? '' : d.vpart; saveVD(); render(true); return true; }
  if (d.vm) {
    const [k, id] = d.vm.split(':'); const g = VG(k); if (!g) return true;
    const was = arr(VD.s[k]).includes(id), pre = [];
    if (!was) {
      const w = optWhy(g, id, kindOf(VD.s), VD.s), gw = gWhy(g, VD.s, 'v');
      if ((w && !w.fix) || (gw && gw.block)) { toast(w && !w.fix ? w.msg : gw.msg); return true; }
      vPush(); if (gw && gw.fix) pre.push(gw.fix(VD.s)); if (w && w.fix) pre.push(w.fix(VD.s));
      if (pre.length) { const o = g.opts.find(x => x[0] === id); setTimeout(() => toast(pre.join('、') + `「${o ? o[1] : ''}」を選びました（「もどす」で元にもどせます）`), 0); }
    } else vPush();
    if (g.one) VD.s[k] = VD.s[k] === id ? '' : id;
    else { VD.s[k] = toggleIn(VD.s[k], id); if (k === 'vaudio') VD.s[k] = id === 'vo_none' && VD.s[k].includes('vo_none') ? ['vo_none'] : VD.s[k].filter(x => x !== 'vo_none' || id === 'vo_none'); }
    if (!arr(VD.s[k]).length) delete VD.s[k];
    if (!was) recentPush('v', k, id);
    saveVD(); refreshVid(); return true;
  }
  if (d.vclr) { vPush(); delete VD.s[d.vclr]; saveVD(); refreshVid(); return true; }
  if (d.vrand) { vPush(); const st = D.vidsteps.find(x => x[0] === VD.step); if (st) randomStep(st[2].map(VG).filter(g => vShown(g)), VD.s); saveVD(); refreshVid(); return true; }
  if (d.vrandall) { vPush(); randomStep(vSteps().flatMap(st => st[2]).map(VG).filter(g => vShown(g)), VD.s); saveVD(); toast('全部おまかせにしました'); render(true); return true; }
  if (d.vundo) { const last = VDH.pop(); if (!last) return true; const o = JSON.parse(last); VD.s = o.s; VD.f = o.f; saveVD(); render(true); return true; }
  if (d.vst) { VD.q = ''; const q = $('#vq'); if (q) q.value = ''; goStep(d.vst, 'v'); return true; }
  if (d.vmode) { VD.mode = d.vmode; saveVD(); render(true); return true; }
  if (d.vreset) { vPush(); VD.s = { kind: kindOf(VD.s) }; VD.f = {}; VD.ed = { part: '', nw: '' }; VD.step = 'what'; saveVD(); render(true); return true; }
  return false;
}
function imgInput(t) {
  const id = t.id, ds = t.dataset || {};
  if (id === 'imq') { IM.q = t.value; const st = $('#istep'); if (st) st.innerHTML = imStepHTML(); return true; }
  if (id === 'vq') { VD.q = t.value; const st = $('#vstep'); if (st) st.innerHTML = vStepHTML(); return true; }
  if (ds.prq) { const V = ds.prq === 'v'; if (V) VD.prq = t.value; else IM.prq = t.value; const el = $('#' + ds.prq + 'prl'); if (el) el.innerHTML = presetList(V ? D.vidpresets : D.presets, ds.prq, V ? VD.prc : IM.prc); return true; }
  if (ds.vf) { VD.f[ds.vf] = t.value; saveVD(); refreshVideoText(); return true; }
  if (ds.sbact !== undefined) { const c = sbInit().cuts[+ds.sbact]; if (c) { c.act = t.value.slice(0, 120); saveVD(); const o = $('#sbout'); if (o) o.textContent = sbText(); } return true; }
  if (ds.imf) {
    IM.f[ds.imf] = t.value; saveIM();
    if (ds.imf === 'text') { const had = !!document.querySelector('[data-im^="font:"]'); if (had !== !!t.value.trim()) { const pos = t.selectionStart; refreshIm(); const n = document.querySelector('[data-imf="text"]'); if (n) { n.focus(); try { n.setSelectionRange(pos, pos); } catch (er) {} } return true; } }
    refreshImage(); return true;
  }
  if (id === 'ed_part') { IM.ed.part = t.value; saveIM(); refreshImage(); return true; }
  if (id === 'ed_nw') { IM.ed.nw = t.value; saveIM(); refreshImage(); return true; }
  if (id === 'ved_part') { VD.ed.part = t.value; saveVD(); refreshVideoText(); return true; }
  if (id === 'ved_nw') { VD.ed.nw = t.value; saveVD(); refreshVideoText(); return true; }
  return false;
}
document.addEventListener('keydown', e => { const t = e.target; if ((e.key === 'Enter' || e.key === ' ') && t && t.classList && t.classList.contains('olink')) { e.preventDefault(); t.click(); } });
