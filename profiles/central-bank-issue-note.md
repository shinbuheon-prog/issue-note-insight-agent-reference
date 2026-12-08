---
# 중앙은행 조사국 이슈노트를 출처로 채워 넣은 예시 (기관·URL은 가상)
language: Korean
timezone: Asia/Seoul
run: 매주 월요일 09:00
source:
  institution: "가상 중앙은행 조사국"
  series: "이슈노트"
  list_url: "https://example.org/issue-notes"
  issue_pattern: "^\\d{4}-\\d+$"
  exclude_series: ["영문 워킹페이퍼"]     # 같은 번호 체계를 쓰지만 이슈노트가 아닌 시리즈
categories:
  - { id: fx,         label: "환율·대외",        slot: a }
  - { id: ai,         label: "AI·생산성",         slot: b }
  - { id: wealth,     label: "자산·소비여건",     slot: c }
  - { id: digital,    label: "디지털자산",        slot: d }
  - { id: semi,       label: "반도체·수출",       slot: e }
  - { id: labor,      label: "고용·노동시장",     slot: f }
  - { id: industry,   label: "산업·신성장동력",   slot: g }
  - { id: demography, label: "인구구조·지역격차", slot: h }
markets:
  - { id: kr, label: "국내", flag: "🇰🇷" }
  - { id: us, label: "미국", flag: "🇺🇸" }
  - { id: jp, label: "일본", flag: "🇯🇵" }
data:
  store: "<데이터 원본 위치>"
  dashboard: "<게시된 대시보드 주소>"
---

# 투자 관점
- 국내 기업을 먼저, 같은 수혜 구조의 미국·일본 기업을 이어서 매칭한다.

# 미확정 사실 (단정 금지)
- 제도 개정 시행일이 확정되지 않은 항목은 "예정"으로만 쓴다.
