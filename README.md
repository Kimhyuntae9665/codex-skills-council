# Codex Skills: Council

`council`은 Codex가 바로 답을 내기 전에 5명의 고문 관점으로 토론하고, 최종적으로 하나의 실용적인 결론을 내리도록 만드는 스킬입니다.

![Council banner](docs/images/council-banner.svg)

## 무엇을 해주나

- 전략가, 회의론자, 크리에이티브, 운영자, 청중 옹호자 관점으로 요청을 검토합니다.
- 가능한 경우 Codex의 subagent 도구를 사용해 각 고문을 독립적으로 실행합니다.
- 각 고문이 어떤 스킬과 도구를 사용했는지 기록합니다.
- 마지막에는 토론 요약이 아니라 실제로 실행 가능한 답변을 줍니다.

## 작동 흐름

![Council workflow](docs/images/council-workflow.svg)

## 포함된 기본 Council 유형

| 유형 | 용도 |
|---|---|
| General Council | 일반 전략, 판단, 조언 |
| Option Selection | 여러 옵션 중 최적 선택 |
| Social Post Review | 소셜 미디어 초안 개선 |
| 7-Day Plan | 7일 실행 계획 |
| AI Tool Comparison | AI 도구 비교 |
| Content Calendar | 30일 콘텐츠 캘린더 |
| Business Validation | 비즈니스/사이드허슬 검증 |
| Difficult Decision | 어려운 의사결정 |
| Messy Notes To Plan | 지저분한 메모 정리 |
| Learning Plan | 초보자 학습 계획 |

## 설치

이 저장소를 클론한 뒤 `council` 폴더를 Codex 스킬 폴더로 복사합니다.

```powershell
git clone https://github.com/Kimhyuntae9665/codex-skills-council.git
Copy-Item -Recurse -Force .\codex-skills-council\council "$env:USERPROFILE\.codex\skills\council"
```

이미 이 작업공간에서는 `C:\Users\김현태\.codex\skills\council` 위치에 설치되도록 구성했습니다.

## 사용 예시

```text
Use $council to compare MSFT, Amazon, and Meta as stock candidates.
각 고문이 어떤 스킬/도구를 썼는지도 알려줘.
```

```text
Use $council to improve this LinkedIn post.
Platform: LinkedIn
Audience: early-stage founders
Goal: trust and comments
Draft: ...
```

```text
Use $council to make a 7-day action plan.
Goal: 첫 유료 고객 3명 찾기
Current situation: 아이디어만 있음
Daily time: 90분
Skill level: beginner
Resources: 노트북, 예산 10만원
```

## 저장소 구조

```text
codex-skills-council/
├─ council/
│  ├─ SKILL.md
│  ├─ agents/openai.yaml
│  └─ references/council-recipes.md
├─ docs/images/
│  ├─ council-banner.svg
│  └─ council-workflow.svg
└─ README.md
```

## 주의

투자, 법률, 의료처럼 중요한 결정에서는 Council이 판단을 구조화해 줄 뿐입니다. 최신 데이터 확인, 리스크 관리, 본인 상황에 맞는 최종 판단은 반드시 별도로 해야 합니다.
