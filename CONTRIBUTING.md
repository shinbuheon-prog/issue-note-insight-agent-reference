# 기여 안내

레퍼런스 설계라서 큰 기능 추가보다 **정확성·안전성·재사용성 개선**을 환영합니다.

## 환영하는 기여
- 가드레일·검증 규칙 보강(원문 대조 패턴, 시제·단위 오류 사례)
- 다른 출처용 프로필 예시(`profiles/`) — **실제 기관의 내부 정보나 개인 보유 정보 없이**
- 렌더 템플릿의 접근성·반응형·다크 모드 개선
- 테스트 추가

## 시작 전
```bash
python -m unittest discover -s tests -p "test_*.py"
python scripts/validate_dataset.py examples/*.json
python tests/render_check.py     # playwright 필요(선택)
```
변경이 데이터 계약을 건드리면 `docs/data-contracts.md`, `schemas/dataset.schema.json`, `scripts/validate_dataset.py`를 함께 고치세요.

## 지켜 주세요
- 이슈·PR에 회사·고객 정보, 개인 보유 종목, 시트·파일 ID를 올리지 않습니다.
- 매수·매도·목표가 같은 자문 표현을 넣지 않습니다.
- 샘플 수치는 가상으로 두고, 실제 수치를 넣는다면 출처 URL을 함께 적습니다.
