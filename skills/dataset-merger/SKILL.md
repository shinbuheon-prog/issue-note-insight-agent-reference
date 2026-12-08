---
name: dataset-merger
description: 신규 항목을 데이터 원본(JSON)에 병합하고 메타를 갱신한다. 중복·정렬·불변식을 지키며 빈 데이터로 덮어쓰지 않는다.
---

# 절차
1. 데이터 원본을 읽는다. **읽지 못하면 중단**한다(빈 객체로 시작하지 않는다).
2. 신규 `notes[]`를 `id` 기준으로 병합한다. 같은 `id`가 있으면 건너뛴다(수정은 `--replace` 지시가 있을 때만).
3. `meta.lastChecked`는 매 실행마다 오늘 날짜로, `meta.lastUpdated`는 **항목이 실제로 추가·수정된 때만** 갱신한다.
4. 정렬은 저장하지 않는다(렌더러가 호수 기준 내림차순). 저장 순서는 추가 순서 그대로.
5. KPI·분포는 저장하지 않고 렌더 시 계산한다(원본에 파생값을 두지 않는다).
6. `scripts/validate_dataset.py`로 검증한 뒤에만 다음 단계로 넘긴다.

# 불변식
- `notes[].id`는 유일, `issueNo`도 유일.
- `category`는 `categories`의 키 또는 `other`.
- `implication.risk`는 비어 있지 않다.
- `watchlist`의 모든 항목에 `reason`이 있다.
- `sourceUrl`은 `https://`로 시작한다.

# 쓰기 범위
이 스킬은 데이터 원본 한 곳에만 쓴다. 대시보드 게시는 `dashboard-renderer`의 일이다.
