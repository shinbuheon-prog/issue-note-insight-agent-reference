# 데이터 계약

스킬·에이전트 사이를 오가는 형태입니다. 정식 스키마는 `schemas/dataset.schema.json`이고, `scripts/validate_dataset.py`가 검증합니다.

## Dataset (데이터 원본)
```json
{
  "meta": {"lastUpdated": "2099-01-05", "lastChecked": "2099-01-12", "cadence": "주 1회 자동 갱신",
           "issuePattern": "^\\d{4}-\\d+$",
           "markets": [{"id": "kr", "label": "국내", "flag": "🇰🇷"}, {"id": "us", "label": "미국", "flag": "🇺🇸"}]},
  "categories": {"macro": {"label": "거시·대외", "slot": "a"}},
  "notes": [ /* Note[] */ ]
}
```
- `lastUpdated`: 항목이 실제로 바뀐 날. `lastChecked`: 마지막으로 확인한 날(신규 0건이어도 갱신).
- `issuePattern`(선택): 호수 형식 정규식, 기본 `^\d{4}-\d+$`. `markets`(선택): 시장 목록이며 **순서가 표시·매칭 순서**, 기본 kr·us·jp. `watchlist`의 키는 `markets`의 id와 정확히 같아야 한다. 재사용 방법은 `docs/reuse-guide.md`.
- KPI·분포·정렬은 **저장하지 않는다**. 렌더 시 계산한다.

## Note
```json
{
  "id": "출처 내 고유 ID(문자열)",
  "issueNo": "2099-1",
  "title": "원문 제목",
  "dateLabel": "2099년 1월",
  "category": "macro",
  "summary": "2~4문장. 숫자는 원문 표기 그대로",
  "implication": {
    "direction": "positive | neutral | caution",
    "horizon": "단기 | 중장기 | 단기·중장기",
    "thesis": "발견 → 경로 → 수혜·피해",
    "risk": "반대 시나리오 한 줄"
  },
  "watchlist": {
    "kr": [{"name": "…", "reason": "…"}],
    "us": [],
    "jp": []
  },
  "sourceUrl": "https://…"
}
```

## ScoutResult
```json
{
  "candidates": [{"issueNo": "2099-2", "title": "…", "dateLabel": "…", "sourceUrl": "https://…", "id": "…"}],
  "excluded": [{"issueNo": "2099-3", "reason": "다른 시리즈(워킹페이퍼)"}],
  "unreadable": [{"issueNo": "2099-4", "reason": "상세 페이지 본문 없음"}],
  "coverage_note": "검색 색인 지연으로 최근 1주 발행분이 빠졌을 수 있음"
}
```

## VerifyReport
```json
{"schema_ok": true, "fixed": [{"issueNo": "2099-2", "was": "…", "now": "…", "why": "원문 표기"}], "dropped": [], "unverified": [], "render_ok": true}
```

## 불변식 (검증 대상)
- `notes[].id`·`issueNo` 유일
- `category`는 `categories`의 키 또는 `other`
- `implication.risk`·`thesis` 비어 있지 않음
- `watchlist` 키 = `meta.markets` id, 모든 항목에 `name`·`reason`
- `sourceUrl`은 `https://`
