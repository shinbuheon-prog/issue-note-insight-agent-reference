"""헤드리스 Chrome 렌더 검사(선택). playwright가 있을 때만 의미가 있다.
실행: python tests/render_check.py   → 종료 코드 0 = 통과
확인: 적대적 데이터에서도 스크립트 주입이 없고, 알 수 없는 카테고리·빈 데이터에서 렌더가 멈추지 않는다."""
import copy
import json
import os
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_dashboard import build  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

SAMPLE = json.load(open(os.path.join(ROOT, "examples", "sample-dataset.json"), encoding="utf-8"))
TPL = open(os.path.join(ROOT, "templates", "dashboard.src.html"), encoding="utf-8").read()


def adversarial():
    d = copy.deepcopy(SAMPLE)
    n = d["notes"][0]
    n["title"] = "</script><img src=x onerror=\"window.__pwned=1\">제목"
    n["summary"] = "<b id=injected>굵게</b> & \"따옴표\""
    n["sourceUrl"] = "javascript:window.__pwned=2"          # 검증기를 우회해 렌더러 방어만 확인
    n["category"] = "brand-new-category"                       # categories에 없음
    n["watchlist"]["kr"][0]["name"] = "<svg onload=window.__pwned=3>"
    return d


def check(name, data, expect):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(build(data, TPL))
        path = f.name
    errors, dialogs = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 1000, "height": 900})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))
        pg.goto("file://" + path)
        res = pg.evaluate(expect)
        out = os.path.join(tempfile.gettempdir(), f"render_{name}.png")
        pg.screenshot(path=out, full_page=True)
        b.close()
    ok = not errors and not dialogs and res is True
    print(f"[{'통과' if ok else '실패'}] {name} errors={errors} dialogs={dialogs} check={res} shot={out}")
    return ok


ok = True
ok &= check("sample", SAMPLE, "document.querySelectorAll('.note-card').length === 3")
ok &= check("adversarial", adversarial(),
            "!window.__pwned && !document.getElementById('injected') && !document.querySelector('img[src=x]') "
            "&& !document.querySelector('svg[onload]') "
            "&& document.querySelectorAll('a.source-link').length === 2 "          # 나쁜 URL의 링크만 생성되지 않음
            "&& ![...document.querySelectorAll('a[href]')].some(a => /^javascript:/i.test(a.getAttribute('href'))) "
            "&& [...document.querySelectorAll('.topic-tag')].some(t => t.textContent === 'brand-new-category') "
            "&& document.querySelectorAll('.note-card').length === 3")
industry = json.load(open(os.path.join(ROOT, "examples", "sample-dataset-industry.json"), encoding="utf-8"))
ok &= check("industry", industry,
            "document.querySelectorAll('.note-card').length === 2 "
            "&& [...document.querySelectorAll('.note-card')[0].querySelectorAll('.country-cell')].map(e => e.textContent.trim()).join('|') === '🇺🇸 미국|🇰🇷 한국' "
            "&& document.body.textContent.includes('미국 → 한국')")
empty = copy.deepcopy(SAMPLE); empty["notes"] = []
ok &= check("empty", empty, "!!document.querySelector('.empty-state')")
sys.exit(0 if ok else 1)
