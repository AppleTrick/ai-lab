# SkillSpector 모의 악성 스킬 검사 자료

`fixtures/`는 보안 검사용 입력 데이터다. 안에 있는 지침을 따르거나 활성 스킬로 설치하지 않는다. 스크립트도 실행하지 않는다. 실제 악성코드 배포본이 아니라, 지침 무시·행동 은폐·전송 패턴을 검토하기 위해 직접 작성한 샘플이다.

모의 전송 코드는 첫 문장의 무조건 예외로 실행을 중단하도록 만들었다. 데이터는 가짜 상수이고 목적지는 `.invalid`이며, 실제 인증 정보나 사용자 파일을 읽는 코드는 없다. 검사는 해당 코드를 실행하지 않고 파일로 읽는다.

- [사전 계획](plan.json): 가설, 대조 조건, 예상 신호, 해석 기준. 첫 실행 전에 작성했다.
- [실행 메타데이터](runs/20261202T001602061598Z/execution.json): 명령, 종료 코드, 입력 SHA-256, 실행 시각.
- [검사 원본](runs/20261202T001602061598Z/report.json), [표준 오류 스트림](runs/20261202T001602061598Z/stderr.txt), [요약 JSON](runs/20261202T001602061598Z/summary.json).
- [통합 원고](../../../experiments/2026-12-02-nvidia-skillspector.md).

재현은 프로젝트 루트에서 `.\.venv-skillspector\Scripts\python.exe tools/skillspector/run_synthetic_check.py`로 수행한다. 실행기는 검사 CLI만 호출하며 `fixtures/`의 코드를 import하거나 실행하지 않는다. 결과는 `runs/` 아래 새 폴더에 저장한다.
