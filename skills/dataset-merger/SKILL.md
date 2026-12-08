---
name: dataset-merger
description: 신규 항목을 데이터 원본(JSON)에 병합한다. "데이터 병합", "원본 갱신" 요청 시 사용. 중복·정렬·불변식을 지키고 읽기 실패 시 빈 데이터로 덮어쓰지 않는다.
---

# 입력 → 출력
기존 데이터 원본 + 신규 `Note[]` → 갱신된 데이터 원본(+ 변경 요약)

# 절차
1. 데이터 원본을 읽는다. **읽지 못하면 중단**한다(빈 객체로 시작 금지). 중단 사유를 보고한다.
2. 병합: `id`가 같으면 건너뛴다. 교체는 호출자가 `--replace`를 명시했을 때만.
3. 메타:
   - `lastChecked` = 오늘(매 실행)
   - `lastUpdated` = 오늘 — **항목이 실제로 추가·수정된 때만**
4. 파생값(KPI·분포·정렬)은 저장하지 않는다. 렌더 시 계산한다.
5. `python scripts/validate_dataset.py <파일>` 실행. 실패하면 **쓰기 전에** 중단한다.
6. 변경 요약: 추가 N건 / 건너뜀 N건 / 교체 N건.

# 불변식
`id`·`issueNo` 유일 · `issueNo`는 `meta.issuePattern`(기본 `^\d{4}-\d+$`)과 일치 · `watchlist` 키는 `meta.markets`(기본 kr·us·jp)와 일치 · `category`는 사전 키 또는 `other` · `risk`·`thesis` 비어 있지 않음 · 모든 watchlist 항목에 `reason` · `sourceUrl`은 `https://`

# 예시
- 신규 0건 → `lastChecked`만 오늘로, `lastUpdated`는 그대로. 파일 diff는 한 줄.
- 같은 `issueNo`가 다른 `id`로 들어옴 → 중복 오류로 중단하고 두 항목을 보고(자동 선택 금지).

# 실패 시
| 상황 | 동작 |
|---|---|
| 원본 읽기 실패 | 중단, 쓰지 않음 |
| 검증 실패 | 쓰지 않음, 오류 목록 보고 |
| 쓰기 실패 | 재시도 1회, 그래도 실패면 병합 결과를 보고에 첨부하고 중단 |

# 쓰기 범위
이 스킬은 데이터 원본 한 곳에만 쓴다. 게시는 `dashboard-renderer`의 일이다.
