# 보안 정책

이 저장소는 설계 문서·프롬프트 템플릿·소형 스크립트(`scripts/`)와 샘플 대시보드 템플릿(`templates/`)입니다.

## 신고
렌더 코드의 스크립트 주입(XSS), 링크 검증 우회, 검증기 우회 같은 문제를 발견하면 공개 이슈 대신 GitHub의 **Private vulnerability reporting**(저장소 Security 탭)으로 알려 주세요. 비활성화되어 있으면 일반 이슈로 "보안 문의가 있다"고만 남기면 비공개 연락 방법을 안내합니다.

## 범위
- 대시보드 템플릿(`templates/dashboard.src.html`)의 출력 이스케이프, `https` 링크 제한
- `scripts/build_dashboard.py`의 `<script>` 탈출 방지
- 가드레일 문서(`docs/guardrails.md`)의 프롬프트 인젝션 방어 설계

## 범위 밖
- 이 구조를 적용한 개인·조직 환경의 설정(커넥터 권한, 스케줄)
- 샘플의 가상 기관·종목

## 사용자 책임
- 커넥터 권한은 필요한 최소 범위로 부여하세요(`docs/connectors.md`).
- 개인 보유 정보·계정 정보는 `.local` 설정에만 두고 커밋하지 마세요(`.gitignore`에 포함).
