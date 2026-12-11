#!/usr/bin/env python3
"""Sinh bảng bấm 1-chạm (film/v1/BANG_BAM_FLOW.html) giúp copy prompt, xem đúng giây & thành phần đính kèm khi tạo clip trên Google Flow."""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from bible import FLOW_PROJECT_URL, LOOK, PEOPLE, PLACES
from build_phim import edit_prompt

FILM = os.path.join(ROOT, "film", "v1")
SHOTS = json.load(open(os.path.join(FILM, "shots.json"), encoding="utf-8"))
CLIPS_DIR = os.path.join(FILM, "clips")

FIX_HIGH = {
    "02-12": "Tiếng Anh lạc loài + sai nền bếp (tạo lại 4s)",
    "03-12": "Sai mặt trẻ lạ & tóc đuôi ngựa (tạo lại 5s)",
    "05-07": "Mất thoại hoàn toàn 'Anh rành nhỉ.' (tạo lại 5s)",
    "05-09": "Xe biến hình đảo đầu đuôi 180° giữa shot (tạo lại 5s)",
    "05-10": "Ngồi ghế lái có vô lăng → tạo ảnh Ghế phụ trước rồi tạo lại 5s",
    "05-11": "Ngồi ghế lái có vô lăng → tạo ảnh Ghế phụ trước rồi tạo lại 7s",
    "06-07": "Cụt chữ cuối 'buông' trong clip 4s gốc (tạo lại 5s)",
    "09-05": "Đang nằm trong Thùng rác Flow (khôi phục hoặc tạo lại 4s)",
    "09-06": "Đang nằm trong Thùng rác Flow (khôi phục hoặc tạo lại 5s)",
    "09-07": "Đang nằm trong Thùng rác Flow (khôi phục hoặc tạo lại 8s)",
}


def have_clip(code):
    return os.path.exists(os.path.join(CLIPS_DIR, f"TC1_{code}.mp4"))


def build_asset_cards(act_filter):
    """Liệt kê ảnh bối cảnh & bộ đồ mới cần tạo bằng Nano Banana 3 (0 tín dụng) trước khi làm Hồi đó."""
    locs_needed = []
    looks_needed = []
    seen_loc, seen_look = set(), set()
    for s in SHOTS:
        if s["act"] != act_filter:
            continue
        pl = PLACES[s["place"]]
        if not pl["on_flow"] and pl["flow_title"] not in seen_loc:
            seen_loc.add(pl["flow_title"])
            locs_needed.append((pl["flow_title"], pl["ref_prompt"]))
    for code, lk in LOOK.items():
        if lk["on_flow"]:
            continue
        used_in_act = any(
            s["act"] == act_filter and lk["flow_name"] in s["looks"]
            for s in SHOTS
        )
        if used_in_act and code not in seen_look:
            seen_look.add(code)
            base_name = LOOK[lk["base_code"]]["flow_name"] if lk["base_code"] else "Ảnh mới"
            voice = PEOPLE[lk["person"]]["voice_flow"]
            looks_needed.append((lk["flow_name"], base_name, voice, edit_prompt(code)))
    return locs_needed, looks_needed


def render_asset_section(locs, looks):
    if not locs and not looks:
        return '<div class="ok-banner">Tài sản bối cảnh &amp; bộ đồ của đợt này đã có đủ 100% trên Google Flow — bấm tạo video ngay!</div>'
    parts = ['<div class="asset-box"><h3>Tài sản mới cần tạo trước bằng Nano Banana 3 (0 tín dụng)</h3>']
    if locs:
        parts.append("<h4>1. Ảnh bối cảnh 16:9 (tab Hình ảnh → Nano Banana 3 → 16:9)</h4>")
        for title, pr in locs:
            parts.append(
                f'<div class="asset-row"><div><strong>📍 {html.escape(title)}</strong><div class="mini-prompt">{html.escape(pr)}</div></div>'
                f'<button class="copy-btn" data-copy="{html.escape(pr, quote=True)}">Copy prompt ảnh</button></div>'
            )
    if looks:
        parts.append("<h4>2. Bộ đồ nhân vật (tab Nhân vật → đính ảnh gốc ★ + dán prompt → khóa đúng giọng Flow)</h4>")
        for fname, base, voice, pr in looks:
            parts.append(
                f'<div class="asset-row"><div><strong>👤 {html.escape(fname)}</strong> '
                f'<span class="tag">Gốc ★: {html.escape(base)}</span> <span class="tag">Giọng: {html.escape(voice)}</span>'
                f'<div class="mini-prompt">{html.escape(pr)}</div></div>'
                f'<button class="copy-btn" data-copy="{html.escape(pr, quote=True)}">Copy prompt đồ</button></div>'
            )
    parts.append("</div>")
    return "\n".join(parts)


def render_shot_card(s, note=""):
    code = s["shot"]
    ptxt = open(os.path.join(ROOT, s["prompt_file"]), encoding="utf-8").read().strip()
    lines_str = " / ".join(f"{l['text']}" for l in s["lines"]) or "(im lặng)"
    badges = [f'<span class="badge loc">📍 {html.escape(s["location_image"])}</span>']
    for lk in s["looks"]:
        badges.append(f'<span class="badge char">👤 {html.escape(lk)}</span>')
    for pr in s["props"]:
        badges.append(f'<span class="badge prop">🎒 {html.escape(pr)}</span>')
    note_html = f'<div class="fix-note">⚠️ {html.escape(note)}</div>' if note else ""
    extra_note = ""
    if code == "10-10":
        extra_note = '<div class="info-note">🎙️ Lưu ý: Clip gốc im lặng; hậu kỳ sẽ chèn giọng Trâm qua loa điện thoại.</div>'
    return f"""
    <div class="shot-card" data-shot="{code}">
      <div class="shot-head">
        <label class="chk-wrap"><input type="checkbox" class="shot-chk" data-shot="{code}"> <strong>{code}</strong> · {html.escape(s["name"])}</label>
        <div class="shot-meta">
          <span class="dur-pill">{s["duration_s"]} giây · 720p · x1</span>
          <button class="copy-btn primary" data-copy="{html.escape(ptxt, quote=True)}">Copy Prompt</button>
        </div>
      </div>
      {note_html}{extra_note}
      <div class="badges">{' '.join(badges)}</div>
      <div class="dlg">💬 {html.escape(lines_str)}</div>
      <details><summary>Xem đầy đủ prompt</summary><pre>{html.escape(ptxt)}</pre></details>
    </div>
    """


def group_by_scene(shot_list):
    out = []
    cur = None
    for s in shot_list:
        if s["scene"] != cur:
            cur = s["scene"]
            out.append(f'<h3 class="sc-title">Cảnh {cur}</h3>')
        out.append(render_shot_card(s))
    return "\n".join(out)


def main():
    rem_h2 = [s for s in SHOTS if s["act"] == 2 and not have_clip(s["shot"]) and s["scene"] != "09"]
    rem_h3 = [s for s in SHOTS if s["act"] == 3 and not have_clip(s["shot"])]
    rem_h4 = [s for s in SHOTS if s["act"] == 4 and not have_clip(s["shot"])]
    fix_shots = [s for s in SHOTS if s["shot"] in FIX_HIGH]

    h2_locs, h2_looks = build_asset_cards(2)
    h3_locs, h3_looks = build_asset_cards(3)
    h4_locs, h4_looks = build_asset_cards(4)
    # Thêm ảnh ghế phụ cho tab Fix
    fix_locs = [(PLACES["TRONG_XE_GARA"]["flow_title"], PLACES["TRONG_XE_GARA"]["ref_prompt"])]

    fix_html = render_asset_section(fix_locs, []) + "\n".join(
        render_shot_card(s, FIX_HIGH[s["shot"]]) for s in fix_shots
    )

    page = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Bảng bấm 1-chạm Google Flow — Trả Chồng Về Nơi Sản Xuất</title>
<style>
  :root {{ --bg:#0f1115; --card:#171a21; --border:#2a303c; --text:#e8edf5; --muted:#9aa4b5; --acc:#4f8cff; --ok:#22c55e; --warn:#f59e0b; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:var(--bg); color:var(--text); line-height:1.5; }}
  header {{ position:sticky; top:0; z-index:10; background:#12151c; border-bottom:1px solid var(--border); padding:14px 20px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; }}
  header h1 {{ margin:0; font-size:18px; }}
  .sub {{ color:var(--muted); font-size:13px; }}
  .flow-link {{ background:var(--acc); color:#fff; text-decoration:none; padding:8px 14px; border-radius:8px; font-weight:600; font-size:13px; }}
  .tabs {{ display:flex; gap:8px; padding:12px 20px; background:#141820; border-bottom:1px solid var(--border); flex-wrap:wrap; }}
  .tab {{ background:#1f2430; color:var(--text); border:1px solid var(--border); padding:8px 14px; border-radius:8px; cursor:pointer; font-weight:600; font-size:13px; }}
  .tab.active {{ background:var(--acc); border-color:var(--acc); color:#fff; }}
  main {{ max-width:1040px; margin:0 auto; padding:18px 20px 60px; }}
  .panel {{ display:none; }}
  .panel.active {{ display:block; }}
  .ok-banner {{ background:rgba(34,197,94,0.12); border:1px solid rgba(34,197,94,0.4); color:#86efac; padding:12px 14px; border-radius:10px; margin-bottom:16px; font-size:14px; }}
  .asset-box {{ background:#1a1e29; border:1px solid #334155; border-radius:12px; padding:14px 16px; margin-bottom:18px; }}
  .asset-box h3 {{ margin:0 0 8px; font-size:15px; color:#93c5fd; }}
  .asset-box h4 {{ margin:12px 0 6px; font-size:13px; color:var(--muted); }}
  .asset-row {{ display:flex; justify-content:space-between; align-items:flex-start; gap:12px; padding:10px; border-radius:8px; background:#11141b; border:1px solid var(--border); margin-bottom:8px; }}
  .mini-prompt {{ font-size:12px; color:var(--muted); margin-top:4px; }}
  .tag {{ display:inline-block; background:#263042; color:#cbd5e1; padding:2px 7px; border-radius:6px; font-size:12px; margin-left:4px; }}
  .sc-title {{ margin:22px 0 10px; padding-bottom:6px; border-bottom:1px solid var(--border); color:#93c5fd; font-size:16px; }}
  .shot-card {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:12px 14px; margin-bottom:10px; transition:opacity .15s; }}
  .shot-card.done {{ opacity:0.48; border-color:#1f3b2b; }}
  .shot-head {{ display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; }}
  .chk-wrap {{ display:flex; align-items:center; gap:8px; cursor:pointer; font-size:15px; }}
  .shot-chk {{ width:18px; height:18px; accent-color:var(--ok); cursor:pointer; }}
  .shot-meta {{ display:flex; align-items:center; gap:8px; }}
  .dur-pill {{ background:#242b38; color:#fde68a; padding:4px 9px; border-radius:999px; font-size:12px; font-weight:700; }}
  .copy-btn {{ background:#283142; color:#fff; border:1px solid #3c485e; padding:6px 12px; border-radius:7px; cursor:pointer; font-size:13px; font-weight:600; white-space:nowrap; }}
  .copy-btn.primary {{ background:var(--acc); border-color:var(--acc); }}
  .copy-btn.copied {{ background:var(--ok) !important; border-color:var(--ok) !important; }}
  .badges {{ display:flex; flex-wrap:wrap; gap:6px; margin:8px 0; }}
  .badge {{ font-size:12px; padding:3px 8px; border-radius:6px; }}
  .badge.loc {{ background:#1e293b; color:#7dd3fc; border:1px solid #334155; }}
  .badge.char {{ background:#2e1f3d; color:#d8b4fe; border:1px solid #4c2d6b; }}
  .badge.prop {{ background:#2d2618; color:#fcd34d; border:1px solid #574523; }}
  .dlg {{ font-size:13px; color:#d1d9e6; margin-bottom:6px; }}
  .fix-note {{ font-size:13px; color:#fbbf24; margin-top:6px; }}
  .info-note {{ font-size:12px; color:#93c5fd; margin-top:6px; }}
  details summary {{ cursor:pointer; font-size:12px; color:var(--muted); }}
  pre {{ white-space:pre-wrap; font-size:12px; background:#0d1016; padding:10px; border-radius:8px; border:1px solid var(--border); color:#cbd5e1; margin:8px 0 0; }}
  #progress {{ font-size:13px; color:#86efac; font-weight:600; }}
</style>
</head>
<body>
<header>
  <div>
    <h1>Bảng bấm 1-chạm Google Flow · Trả Chồng Về Nơi Sản Xuất</h1>
    <div class="sub">Thiết lập cố định: <strong>Video → Thành phần (Ingredients) → Gemini Omni 1.2 Flash · 16:9 · 720p · x1</strong> · <span id="progress"></span></div>
  </div>
  <a class="flow-link" href="{FLOW_PROJECT_URL}" target="_blank">Mở dự án Google Flow ↗</a>
</header>

<div class="tabs">
  <button class="tab active" data-tab="h2">1. Hồi 2 tiếp theo: Cảnh 10–15 ({len(rem_h2)} shot)</button>
  <button class="tab" data-tab="h3">2. Hồi 3: Cảnh 16–23 ({len(rem_h3)} shot)</button>
  <button class="tab" data-tab="h4">3. Hồi 4: Cảnh 24–30 ({len(rem_h4)} shot)</button>
  <button class="tab" data-tab="fix">4. Đợt Fix High ({len(fix_shots)} shot)</button>
</div>

<main>
  <section id="tab-h2" class="panel active">
    {render_asset_section(h2_locs, h2_looks)}
    {group_by_scene(rem_h2)}
  </section>
  <section id="tab-h3" class="panel">
    {render_asset_section(h3_locs, h3_looks)}
    {group_by_scene(rem_h3)}
  </section>
  <section id="tab-h4" class="panel">
    {render_asset_section(h4_locs, h4_looks)}
    {group_by_scene(rem_h4)}
  </section>
  <section id="tab-fix" class="panel">
    {fix_html}
  </section>
</main>

<script>
const KEY = 'tcvnsx_flow_done_v3';
const done = new Set(JSON.parse(localStorage.getItem(KEY) || '[]'));

function refreshProgress() {{
  const all = document.querySelectorAll('.shot-chk');
  let n = 0;
  all.forEach(c => {{
    const isDone = done.has(c.dataset.shot);
    c.checked = isDone;
    c.closest('.shot-card').classList.toggle('done', isDone);
    if (isDone) n++;
  }});
  document.getElementById('progress').textContent = `Đã đánh dấu xong ${{n}} / ${{all.length}} mục trong bảng`;
}}

document.querySelectorAll('.tab').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  }});
}});

document.querySelectorAll('.shot-chk').forEach(chk => {{
  chk.addEventListener('change', () => {{
    if (chk.checked) done.add(chk.dataset.shot);
    else done.delete(chk.dataset.shot);
    localStorage.setItem(KEY, JSON.stringify([...done]));
    refreshProgress();
  }});
}});

document.querySelectorAll('.copy-btn').forEach(btn => {{
  btn.addEventListener('click', async () => {{
    await navigator.clipboard.writeText(btn.dataset.copy);
    const old = btn.textContent;
    btn.textContent = '✓ Đã copy!';
    btn.classList.add('copied');
    setTimeout(() => {{ btn.textContent = old; btn.classList.remove('copied'); }}, 1200);
  }});
}});

refreshProgress();
</script>
</body>
</html>
"""
    dst = os.path.join(FILM, "BANG_BAM_FLOW.html")
    open(dst, "w", encoding="utf-8").write(page)
    print(f"Wrote {dst} (H2={len(rem_h2)}, H3={len(rem_h3)}, H4={len(rem_h4)}, FIX={len(fix_shots)})")


if __name__ == "__main__":
    main()
