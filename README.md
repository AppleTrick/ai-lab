# AI Lab

웹에서 발견한 Skills, 하네스, AI 도구를 직접 사용하고, **왜 사용하는지·사용 전후 결과가 어떻게 달라지는지·어떻게 동작하는지**를 근거와 함께 설명하는 개인 실험실입니다. AI 개념과 정보에 대한 글도 작성합니다.

목표는 직접 검증해 언제 쓰고 언제 쓰지 않을지 판단하는 것입니다. 첫 독자는 몇 달 뒤 다시 찾아볼 자신이며, 다른 사람도 이해하고 재현할 수 있는 블로그 완성 원고를 남깁니다. 효과가 없거나 기대와 다른 결과도 유효한 기록입니다.

## 글 목록

- [막연한 AI 실험실 계획을 grill-with-docs로 구체화해 봤다](experiments/2026-12-02-grill-with-docs-project-direction.md) — 대조 실행 없는 첫 사용 사례
- [NVIDIA SkillSpector로 외부 AI 스킬 검토하기: 동작 원리와 모의 악성 샘플 검증](experiments/2026-12-02-nvidia-skillspector.md)
- [pstack은 AI의 작업을 어떻게 바꿀까: 설치부터 스킬 연결과 검증 프롬프트까지](articles/2026-12-03-pstack.md)

## 문서 안내

- [작업 지침](AGENT.md): 공통 규칙과 작업별로 읽을 가이드
- [문서 목차](docs/README.md): 가이드와 날짜별 작업 이력
- [용어집](GLOSSARY.md): 프로젝트 고유 용어와 콘텐츠 정의

## 저장소 구성

```text
.agents/skills/    프로젝트 내부 스킬과 의존 스킬
articles/          AI 개념·정보·분석 글
experiments/       실제 사용·비교를 담은 실험 글
references/        원본 출처와 조사·설치 기록
assets/            스크린샷·도표·공개 가능한 실험 근거
tools/             프로젝트 전용 도구의 설치·사용 방법
docs/
├── README.md      문서 목차
├── guide/         작성·실험·스킬 관리 가이드와 참고 양식
└── history/       YYYY-MM-DD.md 형식의 날짜별 작업 이력
```

AI 작업은 `ai-lab` 폴더에서 시작하고 [AGENT.md](AGENT.md)를 읽습니다. 자세한 규칙은 작업에 맞는 가이드에서 관리합니다.
