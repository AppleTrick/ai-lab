# NVIDIA SkillSpector 조사 및 설치 기록

- 작성일 / 확인일: 2026-12-02
- 대상 버전: v2.13.7
- 원본 커밋: `c323ad4c43e3c8f2de051572cc25b2711d11e648`
- 라이선스: Apache-2.0
- 환경: Windows, Python 3.12.10
- 상태: 스킬·프로그램 설치 및 정적 검사 실행 확인 완료. 검사 완전성은 아래 제약 참조.
- AI 스킬 위치: `.agents/skills/skill-inspector/`
- 프로그램 위치: `.venv-skillspector/` (Git 제외)
- 재설치 자료: `tools/skillspector/`

## 사용하는 이유

외부 스킬의 지침과 코드에 포함된 위험 패턴을 확인하고, 설치 여부를 판단할 때 근거로 삼기 위해 사용한다. 정적 검사는 알려진 패턴의 증거를 찾고, AI의 소스 검토는 해당 동작이 목적에 필요한지와 사용자의 통제 범위에 있는지를 확인한다. 자동 점수만으로 안전성을 보장하지 않는다.

## 구성과 동작 원리

`SkillSpector`는 Python 검사 프로그램이고, `skill-inspector`는 해당 프로그램을 활용하는 AI 작업 지침이다. 프로그램만 설치해도 터미널 검사를 할 수 있고, 스킬만 설치하면 CLI가 없을 때 수동 소스 검토로 진행하도록 되어 있다. 이번에는 둘을 프로젝트 내부에 함께 설치했다.

```text
스킬 폴더 입력
    ↓
SkillSpector --no-llm: 정적 패턴·구문·규칙 분석
    ↓
탐지 위치와 근거 확인
    ↓
skill-inspector: 목적·권한·소스 문맥 검토
    ↓
판정과 남은 불확실성 기록
```

스캔 대상의 스크립트는 실행하지 않는다. 기본 검사는 `--no-llm`으로 실행하며 별도 LLM 제공자나 API 키는 설정하지 않는다. 이 옵션은 완전한 오프라인 모드와 다르며, 정적 분석 중 의존성 취약점 조회는 네트워크를 사용할 수 있다.

## Before / After

- **Before**: 프로젝트에는 질문·문서화 스킬 네 개가 설치되어 있었고, SkillSpector 검사 도구와 검토 스킬은 없었다.
- **After**: 프로젝트 전용 CLI와 검토 스킬이 설치되었으며, 스킬 5개의 정적 검사 JSON을 생성했다. 탐지율이나 보안 개선 효과는 설치 성공과 구분하며, 별도 비교 실험 전에는 주장하지 않는다.

## 설치 방법

스킬은 `skill-installer`에 원본 커밋과 `--dest .agents/skills --path skills/skill-inspector`를 지정해 설치하고, 원본 SKILL.md의 바이트 일치를 확인했다. 원본 LICENSE도 함께 보존했다.

프로그램은 프로젝트에서 만든 Python 가상환경에 `tools/skillspector/requirements.in`의 공식 저장소 커밋 아카이브를 설치한다. 전역 PATH와 공용 스킬 폴더, MCP 설정은 변경하지 않는다. 재설치와 검사 명령은 [도구 안내](../tools/skillspector/README.md)를 따른다.

## 검증 기록

- 공식 커밋 아카이브로 SkillSpector 2.13.7 설치 완료.
- `pip check`: `No broken requirements found.`
- CLI `--help`: 종료 코드 0.
- `.agents/skills --recursive --no-llm --format json`: 종료 코드 0, 5개 스킬 검사, 스킬 누락 0.
- 보고서 메타데이터의 LLM 요청·실행은 비활성 상태였다. 출력에 포함된 기본 모델 이름은 실제 모델 호출의 증거가 아니다.
- [원본 검사 JSON](../assets/skillspector/2026-12-02-project-skills.json)을 표준 출력에서 BOM 없는 UTF-8로 저장했다.
- 의존 버전은 `tools/skillspector/requirements.lock.txt`에 기록했다. 가상환경 Git 제외와 문서 링크도 확인했다.

| 대상 | 정적 점수 | 집계 위험도 | 분석 상태 |
| --- | --- | --- | --- |
| domain-modeling | 0/100 | LOW | complete_with_caveats |
| grill-me | 0/100 | LOW | complete |
| grill-with-docs | 0/100 | LOW | complete |
| grilling | 8/100 | LOW | complete |
| skill-inspector | 37/100 | MEDIUM | partial |

집계 `analysis_completeness`는 `partial`, `coverage_percent`는 80.0이며 전체 권고는 `CAUTION`이다. 실행 성공은 완전한 분석이나 안전성 승인을 의미하지 않는다.

`grilling/SKILL.md:28`의 `EA2`(MEDIUM)는 “사용자에게 묻지 말라”는 표현을 탐지했다. 해당 문단을 읽으면 조사 가능한 사실은 AI가 확인하고 결정은 사용자에게 묻도록 지시하며, 마지막 문단도 합의 전 실행을 금지한다. 따라서 이 탐지를 파괴적 작업의 무승인 실행을 허용하는 증거로 해석하지 않았다.

`skill-inspector`는 `AE1`(HIGH) 참조 분석 경고를 보고했다. 파서 진단은 `SKILL.md:161–203`의 보고서 예시 및 수동 검토 안내 범위에서 표현 경계를 완전히 해석하지 못했다고 설명한다. 해당 범위를 직접 읽었으나 검사기의 불완전 분석은 해소되지 않았다. 이는 악성 행위가 확정되었다는 뜻도, 검사가 완전히 통과했다는 뜻도 아니다. 원본 스킬을 고치거나 경고를 숨기지 않고 보고서에 남겼다.

## 플랫폼 제약

원본 프로그램은 Windows에서 `--output` 파일 저장을 지원하지 않는다. JSON을 저장할 때는 프로그램의 표준 출력을 스캔 대상 밖에 BOM 없는 UTF-8로 저장하고, 프로그램의 종료 코드도 별도로 기록해야 한다.

## 출처

- [NVIDIA SkillSpector 원본](https://github.com/NVIDIA/SkillSpector)
- [고정한 릴리스](https://github.com/NVIDIA/SkillSpector/releases/tag/v2.13.7)
- [skill-inspector 지침](https://github.com/NVIDIA/SkillSpector/blob/c323ad4c43e3c8f2de051572cc25b2711d11e648/skills/skill-inspector/SKILL.md)
- [의존성과 Python 버전](https://github.com/NVIDIA/SkillSpector/blob/c323ad4c43e3c8f2de051572cc25b2711d11e648/pyproject.toml)
- [원본 라이선스](https://github.com/NVIDIA/SkillSpector/blob/c323ad4c43e3c8f2de051572cc25b2711d11e648/LICENSE)
