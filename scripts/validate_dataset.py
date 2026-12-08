#!/usr/bin/env python3
"""데이터 원본(JSON) 검증. 표준 라이브러리만 사용한다.

사용: python scripts/validate_dataset.py <dataset.json> [...]
종료 코드: 0 = 통과, 1 = 하나라도 실패, 2 = 사용법/읽기 오류
"""
import json
import re
import sys

DIRECTIONS = {"positive", "neutral", "caution"}
HORIZONS = {"단기", "중장기", "단기·중장기"}
SLOTS = set("abcdefgh")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DEFAULT_ISSUE = r"^\d{4}-\d+$"
DEFAULT_MARKETS = ["kr", "us", "jp"]


def _nonempty(v):
    return isinstance(v, str) and v.strip() != ""


def validate(data):
    errors = []

    def err(msg):
        errors.append(msg)

    if not isinstance(data, dict):
        return ["최상위가 객체가 아님"]

    meta = data.get("meta")
    if not isinstance(meta, dict):
        err("meta 누락")
    else:
        for k in ("lastUpdated", "lastChecked"):
            if not (isinstance(meta.get(k), str) and DATE.match(meta[k])):
                err(f"meta.{k}는 YYYY-MM-DD 형식이어야 함")
        if not _nonempty(meta.get("cadence")):
            err("meta.cadence 누락")

    # 재사용 설정: meta.issuePattern(호수 형식 정규식), meta.markets(시장 목록, 순서 = 표시 순서)
    issue_re = DEFAULT_ISSUE
    markets = DEFAULT_MARKETS
    if isinstance(meta, dict):
        ip = meta.get("issuePattern")
        if ip is not None:
            try:
                re.compile(ip)
                issue_re = ip
            except (re.error, TypeError):
                err("meta.issuePattern이 유효한 정규식이 아님")
        ms = meta.get("markets")
        if ms is not None:
            if (isinstance(ms, list) and ms and all(
                    isinstance(m, dict) and re.match(r"^[a-z]{2,8}$", str(m.get("id", ""))) and _nonempty(m.get("label"))
                    for m in ms)):
                markets = [m["id"] for m in ms]
                if len(set(markets)) != len(markets):
                    err("meta.markets의 id가 중복됨")
            else:
                err("meta.markets는 {id(소문자 2~8자), label} 객체의 비어 있지 않은 배열이어야 함")

    cats = data.get("categories")
    if not isinstance(cats, dict):
        err("categories 누락")
        cats = {}
    for cid, c in cats.items():
        if not isinstance(c, dict) or not _nonempty(c.get("label")) or c.get("slot") not in SLOTS:
            err(f"categories.{cid}: label 또는 slot(a~h) 오류")

    notes = data.get("notes")
    if not isinstance(notes, list):
        err("notes는 배열이어야 함")
        return errors

    seen_id, seen_no = set(), set()
    for i, n in enumerate(notes):
        tag = f"notes[{i}]"
        if not isinstance(n, dict):
            err(f"{tag}: 객체가 아님")
            continue
        tag = f"notes[{i}]({n.get('issueNo', '?')})"

        for k in ("id", "issueNo", "title", "dateLabel", "category", "summary", "sourceUrl"):
            if not _nonempty(n.get(k)):
                err(f"{tag}: {k} 누락")
        if _nonempty(n.get("issueNo")) and not re.match(issue_re, n["issueNo"]):
            err(f"{tag}: issueNo 형식 오류(패턴 {issue_re})")
        if n.get("id") in seen_id:
            err(f"{tag}: id 중복 {n.get('id')}")
        seen_id.add(n.get("id"))
        if n.get("issueNo") in seen_no:
            err(f"{tag}: issueNo 중복")
        seen_no.add(n.get("issueNo"))

        cat = n.get("category")
        if cat != "other" and cat not in cats:
            err(f"{tag}: category '{cat}'가 categories에 없음")

        url = n.get("sourceUrl")
        if _nonempty(url) and not url.startswith("https://"):
            err(f"{tag}: sourceUrl은 https://로 시작해야 함")

        imp = n.get("implication")
        if not isinstance(imp, dict):
            err(f"{tag}: implication 누락")
        else:
            if imp.get("direction") not in DIRECTIONS:
                err(f"{tag}: implication.direction 오류")
            if imp.get("horizon") not in HORIZONS:
                err(f"{tag}: implication.horizon 오류")
            for k in ("thesis", "risk"):
                if not _nonempty(imp.get(k)):
                    err(f"{tag}: implication.{k} 비어 있음")

        wl = n.get("watchlist")
        if not isinstance(wl, dict):
            err(f"{tag}: watchlist 누락")
        else:
            extra = set(wl) - set(markets)
            if extra:
                err(f"{tag}: watchlist에 meta.markets에 없는 키 {sorted(extra)}")
            for m in markets:
                items = wl.get(m)
                if not isinstance(items, list):
                    err(f"{tag}: watchlist.{m}는 배열이어야 함")
                    continue
                for j, it in enumerate(items):
                    if not (isinstance(it, dict) and _nonempty(it.get("name")) and _nonempty(it.get("reason"))):
                        err(f"{tag}: watchlist.{m}[{j}] name/reason 누락")

    return errors


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    failed = False
    for path in argv[1:]:
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"[읽기 실패] {path}: {e}")
            return 2
        errors = validate(data)
        if errors:
            failed = True
            print(f"[실패] {path}")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"[통과] {path} (notes {len(data['notes'])}건)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
