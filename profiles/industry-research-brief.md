---
# 산업연구원 브리프를 출처로 채운 예시 프로필 (기관·URL은 가상)
language: Korean
timezone: Asia/Seoul
run: 격주 월요일 09:00
source:
  institution: "가상 산업연구원"
  series: "산업 브리프"
  list_url: "https://example.org/industry"
  issue_pattern: "^IR-\\d{4}-\\d+$"      # 호수 정규식 → 데이터의 meta.issuePattern
  exclude_series: ["월간 동향"]
categories:
  - { id: supply, label: "공급망",     slot: a }
  - { id: policy, label: "규제·정책",  slot: c }
  - { id: other,  label: "기타",       slot: g }
markets:                                  # 순서가 표시·매칭 순서 → 데이터의 meta.markets
  - { id: us, label: "미국", flag: "🇺🇸" }
  - { id: kr, label: "한국", flag: "🇰🇷" }
data:
  store: "<데이터 원본 위치>"
  dashboard: "<게시된 대시보드 주소>"
---

# 투자 관점
- 미국 후보를 먼저, 같은 구조의 한국 후보를 이어서 매칭한다.
