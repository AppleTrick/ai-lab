# 프로젝트 전용 SkillSpector

NVIDIA SkillSpector는 외부 AI 스킬의 위험 패턴을 검사하는 프로그램이다. `.agents/skills/skill-inspector/`는 이 프로그램의 정적 검사 결과와 AI의 소스 검토를 함께 해석하는 작업 지침이다.

프로그램은 프로젝트의 `.venv-skillspector/`에 설치한다. 전역 PATH, 사용자 공용 스킬 폴더, MCP 설정은 변경하지 않는다.

## 설치 재현

`ai-lab` 루트에서 Python 3.12를 사용한다. `requirements.lock.txt`는 이 Windows 환경에서 설치한 의존 버전의 기록이며 다른 OS/Python 버전에서는 별도 검증이 필요하다.

```powershell
python -m venv .venv-skillspector
.\.venv-skillspector\Scripts\python.exe -m pip install -r tools/skillspector/requirements.lock.txt
.\.venv-skillspector\Scripts\python.exe -m pip check
```

가상환경은 Git에 넣지 않는다. 직접 의존성과 고정한 원본 커밋은 `requirements.in`에 기록한다. 프로그램 설치와 별도로 원본 `skills/skill-inspector/`를 프로젝트 `.agents/skills/`에 설치하고 원본 LICENSE를 보존한다.

## 사용

가상환경을 활성화하지 않아도 아래 경로로 실행할 수 있다.

```powershell
# 도움말
.\.venv-skillspector\Scripts\skillspector.exe --help

# 한 개의 스킬 정적 검사
.\.venv-skillspector\Scripts\skillspector.exe scan .agents/skills/grill-me --no-llm

# 프로젝트 스킬 모음 정적 검사
.\.venv-skillspector\Scripts\skillspector.exe scan .agents/skills --recursive --no-llm --format json
```

`--no-llm`은 별도 LLM 분석 호출을 끈다. 정적 검사도 의존성 취약점 조회 등은 네트워크를 사용할 수 있으므로 완전한 오프라인 검사와 같지는 않다. LLM 제공자와 API 키는 이번 설치에서 설정하지 않는다.

Windows에서 원본 프로그램의 `--output` 파일 저장은 지원되지 않는다. 결과를 저장하려면 표준 출력을 스캔 대상 밖의 파일에 BOM 없는 UTF-8로 기록한다. 스캐너 종료 코드는 파일 저장 성공 여부와 별도로 확인한다. 실제 확인한 결과와 한계는 [설치 기록](../../references/2026-12-02-skillspector.md)에 남긴다.

위험 점수만으로 설치 가능 여부를 단정하지 않는다. 탐지 위치의 소스를 읽고 사용 목적·권한·외부 전송·숨은 동작을 함께 확인한다.
