#!/usr/bin/env python3
"""데이터 JSON을 대시보드 템플릿에 주입해 단일 HTML을 만든다. 표준 라이브러리만 사용한다.

사용: python scripts/build_dashboard.py <dataset.json> <out.html> [template.html]

- 먼저 scripts/validate_dataset.py와 같은 검증을 통과해야 만든다.
- JSON을 <script> 안에 넣을 때 '<'를 \\u003c 로 바꿔 '</script>' 로 빠져나오는 일을 막는다.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from validate_dataset import validate  # noqa: E402

MARKER = "__DATA__"
DEFAULT_TEMPLATE = os.path.join(HERE, "..", "templates", "dashboard.src.html")


def build(data, template_text):
    if template_text.count(MARKER) != 1:
        raise ValueError(f"템플릿에 {MARKER} 표식이 정확히 하나여야 함")
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    # <script> 탈출 방지: '<' 와 U+2028/2029 이스케이프 (JSON 의미는 그대로)
    payload = payload.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return template_text.replace(MARKER, payload)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    src, out = argv[1], argv[2]
    tpl = argv[3] if len(argv) > 3 else DEFAULT_TEMPLATE
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    errors = validate(data)
    if errors:
        print("[검증 실패] 대시보드를 만들지 않음")
        for e in errors:
            print(f"  - {e}")
        return 1
    with open(tpl, encoding="utf-8") as f:
        html = build(data, f.read())
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[완료] {out} (notes {len(data['notes'])}건)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
