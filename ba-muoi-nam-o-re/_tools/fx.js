// Bộ chạy quay clip trên Google Flow (dán vào trang dự án). window.fx.D = từ điển cảnh; fx.run(job) quay một clip.
window.fx = window.fx || {};
(() => {
  const fx = window.fx;
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const vis = (e) => !!(e && e.offsetParent !== null);
  async function until(fn, ms = 8000, step = 150) {
    const t = Date.now();
    while (Date.now() - t < ms) { const v = fn(); if (v) return v; await sleep(step); }
    return null;
  }
  fx.build = (j) => {
    const D = fx.D;
    const h = `One continuous ${j.d}-second shot, 16:9, one camera setup, no cuts. ${D.look}` + (j.m ? ' ' + D.mem : '');
    const bl = 'BLOCKING: ' + D.B[j.b] + '.' + (j.x ? ' ' + j.x : '');
    return [h, D.S[j.s], j.p, bl, 'CAMERA: ' + j.c, 'ACTION: ' + j.a, j.g, D.N[j.n],
      'END: everyone holds pose and expression, mouths closed, for the final half second.', 'AVOID: ' + D.avoid].join('\n\n');
  };
  const addBtn = () => $$('button').find((b) => b.getAttribute('aria-label') === 'Thêm thành phần vào ô nhập câu lệnh' && vis(b));
  const promptBox = () => $$('[contenteditable=true]').find((e) => vis(e) && (e.getAttribute('aria-label') || '').includes('Bạn muốn tạo'))
    || $$('[contenteditable=true]').find(vis);
  const submitBtn = () => $$('button').find((b) => b.getAttribute('aria-label') === 'Bắt đầu tạo' && vis(b));
  const setNative = (el, v) => {
    const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v);
    el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true }));
  };
  fx.chips = () => {
    const box = promptBox(); if (!box) return [];
    let root = box; for (let i = 0; i < 6 && root; i++) root = root.parentElement;
    return root ? $$('img', root).map((i) => i.alt || i.src.slice(-20)) : [];
  };
  fx.attach = async (name) => {
    const b = addBtn(); if (!b) throw new Error('không thấy nút thêm thành phần');
    b.click();
    const search = await until(() => $$('input').find((i) => vis(i) && (i.getAttribute('aria-label') === 'Tìm kiếm thành phần' || i.placeholder === 'Tìm kiếm') && i.closest('[role=dialog], .cdk-overlay-pane, body')), 5000);
    if (!search) throw new Error('không mở được ô tìm');
    search.focus(); setNative(search, name);
    const row = await until(() => {
      const cand = $$('*').filter((e) => vis(e) && e.childElementCount === 0 && (e.textContent || '').trim() === name);
      return cand.length ? cand[cand.length - 1] : null;
    }, 6000);
    if (!row) throw new Error('không thấy thành phần ' + name);
    (row.closest('[role=option], [role=button], button, li') || row).click();
    await sleep(900);
    return true;
  };
  fx.setDur = async (sec) => {
    let r = $$('input[type=range]').find(vis);
    if (!r) {
      const sb = $$('button').find((b) => b.getAttribute('aria-label') === 'Điều kiện kích hoạt cài đặt' && vis(b));
      if (!sb) throw new Error('không thấy nút cài đặt');
      sb.click(); r = await until(() => $$('input[type=range]').find(vis), 4000);
    }
    if (!r) throw new Error('không thấy thanh thời lượng');
    setNative(r, String(sec - 3)); await sleep(400);
    const ok = (document.body.innerText.match(/(\d+) giây/) || [])[1];
    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
    await sleep(300);
    return ok;
  };
  fx.setPrompt = async (text) => {
    const box = promptBox(); if (!box) throw new Error('không thấy ô lệnh');
    box.focus();
    document.execCommand('selectAll', false, null);
    document.execCommand('insertText', false, text);
    await sleep(300);
    return (box.innerText || '').length;
  };
  fx.run = async (j, go = true) => {
    const text = fx.build(j);
    for (const n of j.r) await fx.attach(n);
    const dur = await fx.setDur(j.d);
    const len = await fx.setPrompt(text);
    const s = submitBtn();
    const res = { id: j.id, dur, want: j.d, len, plen: text.length, chips: fx.chips().length, refs: j.r.length };
    if (go && s && !s.disabled) { s.click(); res.sent = true; await sleep(2500); }
    return res;
  };
})();
'fx ready'
