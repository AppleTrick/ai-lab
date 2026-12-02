# grill-me / grill-with-docs 조사 및 설치 기록

- 작성일 / 확인일: 2026-12-02
- 상태: 원본 조사 및 설치 검증 완료. 설치 당시에는 인터뷰를 실행하지 않았으며, 이후 진행한 단일 사용 사례는 [프로젝트 방향 세션 기록](2026-12-02-project-direction.md)과 [첫 원고](../experiments/2026-12-02-grill-with-docs-project-direction.md)에 별도로 정리했다.
- 원본: https://github.com/mattpocock/skills
- 설치 커밋: `fe3b143d813e0d9f0b22531e4e4c5f239745d643`
- 라이선스: MIT, Copyright (c) 2026 Matt Pocock
- 환경: Windows, Python 3.12.10, Codex skill-installer 설치 스크립트 사용
- 설치 범위: 이 프로젝트 내부
- 설치 위치: 프로젝트 루트 기준 `.agents/skills/`
- 설치 위치 정정: 최초에 사용자 공용 폴더에 설치했으나, 사용자 요청에 따라 네 스킬을 프로젝트 내부로 이동하고 공용 설치본은 제거했다. 14개 파일(원본 파일 10개와 LICENSE 4개)의 이동 전후 SHA-256 일치를 확인했다.

## 사용하는 이유

막연한 계획을 바로 구현하면 용어의 의미, 의사결정의 의존 관계, 숨은 가정을 놓칠 수 있다. 두 스킬은 AI가 질문과 추천안을 제시하고 사용자가 결정을 내리는 방식으로 계획을 구체화하도록 지시한다.

`grill-me`는 아이디어와 계획을 검토하는 입구다. `grill-with-docs`는 저장소에서 검토를 진행하며 용어와 일부 중요한 결정 이유까지 파일에 남기는 입구다. 문서 정리와 유지 비용이 추가되므로 일회성 아이디어에는 `grill-me`가 더 가볍다.

## 차이

| 항목 | grill-me | grill-with-docs |
| --- | --- | --- |
| 핵심 목적 | 질문으로 계획과 생각 구체화 | 같은 질문 과정 + 프로젝트 용어·결정 문서화 |
| 실제 위임 대상 | grilling | grilling + domain-modeling |
| 문서 기록 지침 | 진입점과 grilling에는 파일 기록 지침 없음 | 확정된 용어를 GLOSSARY.md에 기록, 조건에 맞는 결정을 docs/adr/에 기록 |
| 적합한 상황 | 아이디어, 방향, 설계에 대한 검토 | 저장소에서 용어와 중요한 결정 이유를 공유·유지해야 하는 설계 |

ADR은 Architecture Decision Record의 약자로 설계 결정과 이유를 남기는 문서다. 원본은 되돌리기 어렵고, 맥락 없이 보면 의아하며, 실제 대안을 비교한 절충일 때만 ADR 작성을 제안한다. 모든 결정과 대화를 저장하지는 않는다.

## Before / After: 기대 동작의 설명용 비교

아래는 실제 실행 결과가 아니라 원본 지침을 바탕으로 구성한 예시다. 효율·품질 개선은 아직 측정하지 않았다.

- **Before**: “AI 실험 글을 쓰자”라는 요청에서 완료 기준과 실험의 의미가 모호한 상태로 작성을 시작한다.
- **grill-me 적용 후 기대 동작**: 무엇을 실험으로 인정할지, 어떤 결과를 비교할지 등의 결정을 의존 관계에 따라 질문하고 합의한다. 추천안은 AI가 제시하지만 최종 결정은 사용자가 한다.
- **grill-with-docs 적용 후 기대 동작**: 같은 검토를 하면서 프로젝트 고유의 “실험 기록” 같은 용어가 확정되면 용어집에 반영한다. 장기적인 절충을 포함한 결정이 생기면 ADR 작성도 제안한다.

## 동작 원리

```text
grill-me ──────────→ grilling
grill-with-docs ───→ grilling + domain-modeling
```

1. 진입점은 직접 질문 절차를 구현하지 않고 다른 스킬 로드를 지시한다.
2. `grilling`은 계획을 결정 트리로 해석한다. 선행 결정이 확정되어 지금 답할 수 있는 질문들을 한 라운드에 모으고, 각 질문에 추천안을 붙인다.
3. 사용자의 답을 기다린 뒤 트리를 갱신한다. 미해결 질문의 답에 의존하는 질문은 다음 라운드로 넘긴다. 현재 원본은 질문을 반드시 한 개씩 묻는 방식이 아니다.
4. 사실 확인은 AI가 환경을 조사해 수행하고 결정은 사용자에게 맡긴다. 원본에는 사실 조사 시 별도 컨텍스트의 서브에이전트에 위임하는 지침이 있다.
5. `domain-modeling`은 기존 용어집·코드와 사용자의 설명을 대조한다. 모호한 용어와 경계 사례를 검토하고, 용어가 확정되면 즉시 용어집에 반영한다.
6. 관련 문서와 폴더는 실제로 기록할 내용이 생길 때 생성한다. 세션의 모든 합의가 파일로 남는 구조는 아니다.

두 진입점의 `agents/openai.yaml`에는 암묵적 호출을 허용하지 않는 정책이 있다. 원본 SKILL.md는 `Skill` 도구를 통한 의존 스킬 호출을 전제로 하므로, 실제 사용 시 현재 실행 환경에서 의존 스킬의 지침이 로드되었는지 확인해야 한다. 설치 검증만으로 인터뷰나 문서 작성 동작까지 검증한 것은 아니다.

## 설치와 검증

다음 네 스킬을 동일 커밋으로 설치했다.

- `grill-me`
- `grill-with-docs`
- `grilling` — 공통 질문 절차
- `domain-modeling` — 용어집과 ADR 작성 규칙

설치 명령의 형태:

```powershell
python <skill-installer 경로>/scripts/install-skill-from-github.py --repo mattpocock/skills --ref fe3b143d813e0d9f0b22531e4e4c5f239745d643 --dest .agents/skills --path skills/productivity/grill-me skills/engineering/grill-with-docs skills/productivity/grilling skills/engineering/domain-modeling
```

원본의 네 SKILL.md, 네 agents/openai.yaml, 두 문서 양식 파일을 읽어 검토했다. 설치 후 10개 파일의 바이트가 고정한 원본 커밋과 일치하는지 확인했고, 각 스킬 폴더에 원본 MIT LICENSE를 보존했다. 이 구성에는 실행 스크립트가 없다.

위 명령은 `ai-lab` 루트에서 새로 설치할 때 사용하는 재현 명령이다. 현재 설치본의 위치 정정은 재다운로드 없이 폴더를 이동하는 방식으로 수행했다. 스킬 본문과 호출 정책은 변경하지 않았다. 이후 사용 시 `ai-lab`을 작업 디렉터리로 지정한다.

## 다음 실험에서 확인할 점

동일한 계획을 일반 요청, grill-me, grill-with-docs로 각각 검토해 미해결 가정, 질문의 의존 순서, 사용자 응답 부담, 문서 생성 여부를 비교한다. 모델·입력·실행 환경을 기록하고, 초기 파일 상태가 결과에 영향을 주지 않도록 각 실행의 시작 상태를 맞춘다.

## 원본 출처

- [grill-me SKILL.md](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grill-me/SKILL.md)
- [grill-with-docs SKILL.md](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/grill-with-docs/SKILL.md)
- [grilling SKILL.md](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grilling/SKILL.md)
- [domain-modeling SKILL.md](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/domain-modeling/SKILL.md)
- [LICENSE](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)
