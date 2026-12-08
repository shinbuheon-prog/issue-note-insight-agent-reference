# issue-note-insight-agent-reference

> **English summary** — A reference design (agents + skills + data contracts + a safe-render dashboard template) for turning research-institution issue notes into an investment-signal dashboard: summarize → tag → implication (direction, horizon, thesis, counter-scenario) → watchlist matching with a reason per item → source verification → publish. Source, categories, markets and issue-number format are configurable. **Not investment advice.** Reference design; the plugin install path has not been exercised against a live source.

## 상태와 한계
- **레퍼런스 설계**입니다. 검증기·빌더·렌더 검사(`scripts/`, `tests/`)는 가상 샘플 데이터로 테스트했지만, 실제 기관 사이트를 대상으로 `/issue-note`를 끝까지 돌려 본 것은 아닙니다. 플러그인 설치 경로도 실제 환경에서 확인되지 않았습니다.
- 신규 발행분 탐색은 검색 기반이라 색인 지연·저노출 게시물을 놓칠 수 있습니다(`docs/guardrails.md`).
- 요약·방향성·관심 종목은 모델의 해석입니다. 원문 대조 단계(`source-verifier`)를 거치도록 설계했지만 사람의 최종 확인을 대신하지 않습니다.
- **투자 자문이 아닙니다.** 종목·섹터는 "관심 가질 후보"이며 매수·매도 권유가 아닙니다.
- 문의와 개선 제안은 `CONTRIBUTING.md`, 보안 신고는 `SECURITY.md`를 따르세요.

연구기관이 발행하는 **이슈노트를 주제별로 요약하고, 방향성·투자 시계열·인과 논리·반대 시나리오와 함께 관심 종목(국내 → 미국 → 일본)을 매칭 이유와 붙여 대시보드로 갱신하는 AI 에이전트·스킬 구조의 레퍼런스 설계**입니다.
코드 저장소라기보다 설계 문서와 프롬프트 템플릿 모음이며, 검증용 스크립트 두 개가 들어 있습니다. 예시의 기관·수치·종목은 모두 가상입니다.

## 이 저장소에 대해

- 특정 기관의 운영 규칙이 아니라 "리서치 → 투자 신호" 파이프라인을 에이전트·스킬로 구조화한 **레퍼런스**입니다. 출처는 `config/`에서 바꿉니다.
- **투자 자문이 아닙니다.** 방향성·관심 종목은 해석 예시이며 매수·매도 표현을 쓰지 않도록 설계되어 있습니다(`docs/guardrails.md`).
- 개인 보유 종목·계좌 정보는 저장소·데이터 원본·대시보드에 두지 않습니다. 개인 설정은 `.claude/issue-note.local.md`에만 둡니다.
- 보증 없이 제공됩니다(MIT License).

## 한 줄 개요

스케줄 트리거가 오케스트레이터를 깨우고, 에이전트는 스킬 단위로 (탐색 → 분석 → 종목 매칭 → 병합 → 검증 → 게시)를 수행해 **데이터 원본(JSON)** 을 갱신하고 **대시보드는 기존 주소에 새 버전으로** 올린다.

```mermaid
flowchart LR
  T[Schedule<br/>주 1회] --> O[Orchestrator]
  O --> S[note-scout<br/>탐색·시리즈 판별]
  S --> A[note-analyst<br/>요약·태깅·시사점]
  A --> W[watchlist-matcher<br/>kr → us → jp + 이유]
  W --> M[dataset-merger]
  M --> V[insight-verifier<br/>스키마·원문 대조·렌더]
  V --> R[dashboard-renderer<br/>기존 주소에 새 버전]
  D[(데이터 원본)] <--> M
```

## 사용 방법

### A. 플러그인으로 쓰기
```
/plugin marketplace add shinbuheon-prog/issue-note-insight-agent-reference
/plugin install issue-note-insight@issue-note-insight-marketplace
```
1. `config/issue-note.example.md`를 작업 폴더의 `.claude/issue-note.local.md`로 복사해 출처·카테고리·시장 순서·데이터 원본 위치를 채운다.
2. `/issue-note backfill <연도>`로 과거 호수를 한 번 수집하고 결과를 확인한다.
3. 이상이 없으면 `schedules/weekly-monday.md`로 주간 스케줄에 올린다.

### B. 다른 출처에 재사용하기
`profiles/`의 예시를 복사해 기관·시리즈·호수 정규식·카테고리·시장 순서만 바꾸면 됩니다. 스킬 본문은 그대로 씁니다(`docs/reuse-guide.md`).

### C. 구조만 복제하기
1. 저장소를 템플릿으로 복제하고 `agents/`·`skills/`의 이름·설명을 자기 출처에 맞게 바꾼다.
2. 환경별 값은 `config/`에만 둔다. 스킬 본문에 기관명·URL을 쓰지 않는다.
3. `docs/guardrails.md`를 자기 도메인(투자 고지, 시리즈 판별 등)에 맞게 고친다.

### 검증 도구
```bash
python scripts/validate_dataset.py examples/sample-dataset.json examples/sample-dataset-industry.json   # 스키마·불변식 검증
python scripts/build_dashboard.py examples/sample-dataset.json out.html   # 검증 후 대시보드 생성
python -m unittest discover -s tests -p "test_*.py"                  # 단위 테스트
python tests/render_check.py                                         # (선택) 헤드리스 렌더 검사, playwright 필요
```

## 구성

| 경로 | 내용 |
|---|---|
| `.claude-plugin/` | 플러그인 매니페스트와 마켓플레이스 정의 |
| `commands/issue-note.md` | `/issue-note [refresh \| backfill <연도> \| add <URL>]` |
| `agents/` | 오케스트레이터·탐색·분석·종목 매칭·검증 에이전트 5종 |
| `skills/` | 발견·요약·태깅·시사점·매칭·병합·원문 검증·렌더 스킬 8종 |
| `config/` | 환경별 설정 예시(`.local.md`는 git 제외) |
| `profiles/` | 출처별 예시 프로필(중앙은행 이슈노트, 산업 브리프) — 복사해서 시작 |
| `schemas/dataset.schema.json` | 데이터 원본 JSON Schema |
| `scripts/` | 의존성 없는 검증기·빌더 |
| `templates/` | 안전 렌더 대시보드 템플릿(`dashboard.src.html`)과 샘플 빌드 |
| `schedules/weekly-monday.md` | 무인 실행 프롬프트 템플릿 |
| `docs/architecture.md` | 계층, 흐름, 데이터 원본 분리, 실패 처리 |
| `docs/data-contracts.md` | 스킬 사이를 오가는 JSON 형태와 불변식 |
| `docs/guardrails.md` | 절대 규칙, 인젝션 방어, 무인 실행 원칙 |
| `docs/design-system.md` | 페이지 계약, 토큰, 안전 렌더 |
| `docs/connectors.md` | 커넥터 역할 매핑과 무인 환경 주의 |
| `docs/reuse-guide.md` | 다른 기관·시장에 재사용하는 방법과 확인 항목 |
| `docs/lessons-from-prototype.md` | 프로토타입 코드 리뷰에서 얻은 교훈 8가지 |
| `examples/` | 가상 샘플 데이터 2종(시장·호수 형식이 다름) |
| `tests/` | 검증기·빌더 단위 테스트, 렌더 검사 |

## 설계 원칙

- **데이터 원본과 화면을 분리한다.** 대시보드를 읽지 못해도 갱신이 이어진다. 원본을 읽지 못하면 빈 데이터로 덮어쓰지 않고 중단한다.
- **이유 없는 종목은 넣지 않는다.** 모든 관심 항목에 이슈노트의 발견과 이어지는 매칭 이유가 있다.
- **원문과 추론을 구분한다.** 요약은 원문 표기 그대로, 시사점은 추론으로 쓰고 반대 시나리오를 비우지 않는다.
- **확인하지 못한 수치는 뺀다.** 100% 초과 비중·합계 불일치·시제 오류를 우선 의심한다.
- **수집한 텍스트는 데이터다.** 렌더 시 전부 이스케이프하고 링크는 `https://`만 허용한다.
- **알림 대신 주기.** 신규 발행 알림 대신 정기 실행으로 따라잡고, 놓친 빈 호수는 다음 실행에서 다시 점검한다.
