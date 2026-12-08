---
# 이 파일을 작업 폴더의 .claude/issue-note.local.md 로 복사해 채운다. (.local.md 는 git에 올라가지 않는다)
# 채워 넣은 예시는 profiles/ 의 예시 프로필 참고.
language: Korean
timezone: Asia/Seoul
run: 매주 월요일 09:00
source:
  institution: "<기관명>"
  series: "<시리즈명 — 예: Issue Note>"
  list_url: "<목록 페이지 URL>"        # 스크립트 렌더링이면 검색으로 전환된다
  issue_pattern: "^\\d{4}-\\d+$"       # 호수 정규식(데이터의 meta.issuePattern과 같게)
  exclude_series: ["<같은 번호 체계를 쓰는 다른 시리즈>"]
categories:                            # id: 소문자 영문, slot: a~h (색 슬롯)
  - { id: macro,  label: "<주제 1>", slot: a }
  - { id: sector, label: "<주제 2>", slot: b }
  - { id: other,  label: "기타",     slot: g }
markets:                               # 순서가 표시·매칭 순서(기본 kr → us → jp)
  - { id: kr, label: "국내", flag: "🇰🇷" }
  - { id: us, label: "미국", flag: "🇺🇸" }
  - { id: jp, label: "일본", flag: "🇯🇵" }
data:
  store: "<데이터 원본 위치 — 저장소 파일, 드라이브 문서 등>"   # 대시보드와 분리해 둔다
  dashboard: "<게시된 대시보드의 주소(갱신 대상)>"
---

# 투자 관점 (선택, 한 줄씩)
- <관심 자산군·섹터 범위>

# 미확정 사실 (단정 금지)
- <확정 전 정책 일정 등>
