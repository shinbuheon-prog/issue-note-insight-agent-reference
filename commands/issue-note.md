---
description: 이슈노트 인사이트 대시보드를 갱신한다. 모드 — refresh(기본) | backfill <연도> | add <URL>
argument-hint: "[refresh | backfill 2026 | add https://…]"
---

`issue-note-orchestrator` 에이전트 순서를 따라 대시보드를 갱신한다.

1. `.claude/issue-note.local.md`(없으면 `config/issue-note.example.md`)를 읽어 출처·카테고리·시장 순서·언어·데이터 원본 위치를 확정한다.
2. `$ARGUMENTS`가 비어 있거나 `refresh`면 마지막 반영 이후 신규 발행분만 처리한다. `backfill <연도>`면 해당 연도 전 호수를 점검한다. `add <URL>`이면 그 문서 하나만 처리한다.
3. 탐색은 `note-scout`, 분석은 `note-analyst`, 종목 매칭은 `watchlist-matcher`, 검증은 `insight-verifier`, 게시는 `dashboard-renderer`가 맡는다.
4. 결과는 한 문장으로 요약한다: 신규 N건, 제외 N건, 읽지 못한 출처.
