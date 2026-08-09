# Codex Skills: Council

[![Validate](https://github.com/Kimhyuntae9665/codex-skills-council/actions/workflows/validate.yml/badge.svg)](https://github.com/Kimhyuntae9665/codex-skills-council/actions/workflows/validate.yml)

`council`은 **5개의 독립적인 GPT-5.6 Luna 자문을 먼저 실행하고, GPT-5.6 Sol이 근거를 재검증해 하나의 결론으로 종합**하는 Codex Skill입니다.

![Council banner](docs/images/council-banner.svg)

## 핵심 구조

```text
사용자 요청·목표·제약·기준일 고정
                 │
       5 × Luna / max / fast
       서로의 답을 보지 않는 독립 자문
                 │
       5/5 완료·역할·스키마 검증
                 │
            Sol / max
     사실 확인·충돌 해소·최종 종합
                 │
      결론·근거·리스크·다음 단계
```

![Five Luna advisors to Sol synthesis](docs/images/council-workflow.svg)

| 단계 | 수량 | 런타임 | 담당 |
|---|---:|---|---|
| 독립 자문 | 5 | `gpt-5.6-luna` · `max` · `fast` | 서로 다른 관점에서 분석하고 근거·가정·위험을 제출 |
| 완료 게이트 | 1 | 오케스트레이터 | 5개 고유 역할, 결과 스키마, terminal status 확인 |
| 최종 종합 | 1 | `gpt-5.6-sol` · `max` | 사실 재검증, 충돌 해소, 최종 권고와 무효화 조건 제시 |

`fast`는 별도 모델이 아니라 처리 속도를 높이는 service tier입니다. `full access`는 추론 품질 옵션이 아니라 도구 권한이므로 이 Skill이 강제로 확대하지 않습니다.

## 다섯 자문 역할

| 역할 | 핵심 질문 |
|---|---|
| Strategist | 장기 목표와 전략에 맞는가? 다른 선택을 포기하는 비용은 무엇인가? |
| Skeptic | 어떤 가정이 틀릴 수 있으며 최악의 실패 경로는 무엇인가? |
| Creative | 같은 제약 안에서 더 나은 대안이나 프레임은 없는가? |
| Operator | 무엇을 어떤 순서로 실행하고 어떻게 검증·롤백할 것인가? |
| Audience Advocate | 실제 사용자·고객·독자는 무엇을 이해하고 신뢰하거나 거부할까? |

각 Luna는 같은 원본 요청을 받지만 다른 Luna의 결론은 보지 않습니다. 여기서 “독립”은 서로 다른 모델이라는 뜻이 아니라 **별도 thread/context와 peer-output 비공개**를 뜻합니다. 같은 모델의 상관 오류를 줄이기 위해 Sol은 다수결 대신 출처, 목표 적합성, 반례와 하방 위험을 평가합니다.

## 설치

### 권장: `$skill-installer`

Codex에서 다음과 같이 요청합니다.

```text
$skill-installer Install the skill from https://github.com/Kimhyuntae9665/codex-skills-council/tree/main/council
```

설치 후 새 Codex 세션을 시작합니다.

### PowerShell로 직접 설치

```powershell
git clone https://github.com/Kimhyuntae9665/codex-skills-council.git
$councilSkillSource = Resolve-Path '.\codex-skills-council\council'
$councilSkillTarget = Join-Path $env:USERPROFILE '.codex\skills\council'
New-Item -ItemType Directory -Force -Path $councilSkillTarget | Out-Null
Copy-Item -Recurse -Force (Join-Path $councilSkillSource '*') $councilSkillTarget
```

## Luna/Sol 런타임 설정

Skill 설치만으로 계정의 모델 접근 권한이나 Codex 전역 설정이 바뀌지는 않습니다. `~/.codex/config.toml`의 기존 내용을 보존하면서 다음 값을 병합합니다. 이미 `[features]` 또는 `[agents]`가 있다면 같은 테이블을 중복 생성하지 말고 키만 추가하세요.

```toml
model = "gpt-5.6-sol"
model_reasoning_effort = "max"
service_tier = "fast"

[features]
fast_mode = true

[agents]
enabled = true
default_subagent_model = "gpt-5.6-luna"
default_subagent_reasoning_effort = "max"
```

이 저장소에는 `luna_worker` 예제도 포함되어 있습니다. 설치된 경로의 `assets/luna-worker.toml`을 `~/.codex/agents/luna-worker.toml`로 복사할 수 있습니다.

```powershell
$councilAgentSource = Join-Path $env:USERPROFILE '.codex\skills\council\assets\luna-worker.toml'
$councilAgentDirectory = Join-Path $env:USERPROFILE '.codex\agents'
$councilAgentTarget = Join-Path $councilAgentDirectory 'luna-worker.toml'
New-Item -ItemType Directory -Force -Path $councilAgentDirectory | Out-Null

if (Test-Path -LiteralPath $councilAgentTarget) {
    Write-Host "Existing agent found: $councilAgentTarget"
    Write-Host 'Compare and merge it manually; do not create a duplicate name = "luna_worker" role.'
} else {
    Copy-Item -LiteralPath $councilAgentSource -Destination $councilAgentTarget
}
```

Codex는 custom agent의 `name`을 기준으로 역할을 식별합니다. 서로 다른 파일에 `name = "luna_worker"`가 중복되지 않게 하세요.

## 사용법

설치와 런타임 설정이 끝나면 추가로 “subagent를 사용해 달라”고 적을 필요가 없습니다.

```text
$council
결정: 사내 검색 시스템을 직접 만들지 외부 서비스를 도입할지
목표: 3개월 안에 안정적으로 출시
제약: 개발자 2명, 월 예산 200만원, 개인정보 외부 전송 최소화
```

```text
$council META와 GOOGL 중 장기 보유 후보를 비교해 줘.
기준일과 사용한 출처를 표시하고, 틀릴 수 있는 가정과 무효화 조건도 포함해 줘.
```

```text
$council 이 제품 출시 계획을 검토하고 7일 실행 계획으로 바꿔 줘.
```

지원하는 기본 recipe는 일반 자문, 옵션 선택, 소셜 글 개선, 7일 계획, AI 도구 비교, 콘텐츠 캘린더, 사업 검증, 어려운 결정, 메모 정리, 초보자 학습 계획입니다.

## 성공·실패 판정

다음 조건을 모두 만족해야 `Full Council`입니다.

- 다섯 역할이 각각 별도 Luna thread에서 정확히 한 번 완료됨
- 모든 Luna가 `gpt-5.6-luna / max / fast`로 실행됨
- 모든 결과가 정해진 영문 필드 라벨을 정확히 한 번씩 사용하고, 값에는 역할, 결론, 근거, 위험, 가정, 사실/추론 구분, 출처, 신뢰도와 데이터 한계를 포함함
- 한 Luna의 결과가 다른 Luna의 사전 입력으로 사용되지 않음
- 5/5 완료 뒤 `gpt-5.6-sol / max` 검증·종합이 완료됨

한 자문이 실패하면 동일 프로필로 한 번 재시도합니다. 그래도 실패하거나 모델·service tier가 제공되지 않으면 `Failed Council`로 알리고, 다른 모델이나 한 스레드의 모의 토론으로 조용히 대체하지 않습니다. 동시 실행 한도가 5보다 작으면 `3+2`처럼 여러 wave로 실행할 수 있지만, Sol은 반드시 5/5 완료 뒤 시작합니다.

## 출력 형식

최종 답변은 다음을 포함합니다.

1. 결론
2. 다섯 Advisor Notes와 사용 근거
3. 실제 불일치와 원인이 된 가정
4. Sol이 재검증한 사실과 미확인 주장
5. 최종 권고와 무효화 조건
6. 다음 행동
7. Luna 5개와 Sol 실행 상태를 보여주는 Runtime Ledger

## 비용·속도·권한

- 이 구조는 Luna 5회와 Sol 1회, 필요한 도구 호출을 사용하므로 단일 응답보다 사용량과 지연이 커질 수 있습니다.
- `max`는 복잡한 추론에 더 많은 계산을 사용합니다. 더 긴 답변이나 정확성을 자동 보장하지는 않습니다.
- Fast mode는 지원 모델의 처리 속도를 높이는 대신 더 많은 크레딧을 사용할 수 있습니다. 최신 조건은 [OpenAI Speed 문서](https://learn.chatgpt.com/docs/agent-configuration/speed)를 확인하세요.
- Subagent는 부모 세션의 sandbox, approval, network, MCP와 Skill 권한을 상속합니다. 자세한 내용은 [OpenAI Subagents 문서](https://learn.chatgpt.com/docs/agent-configuration/subagents)를 참고하세요.
- Council 자문은 기본적으로 읽기·분석 중심입니다. 의견 품질을 이유로 `danger-full-access`를 요구하지 않습니다.

## 실제 보장 범위

이 저장소는 Codex가 따라야 할 **오케스트레이션 계약과 설정 예제**를 제공합니다. 모델 접근 권한, 계정별 rate limit, 런타임 동시성, 외부 도구 가용성까지 설치만으로 생성하지는 않습니다. 그래서 요구 프로필을 확인할 수 없을 때 완성된 Council인 것처럼 답하지 않고 실패 상태를 드러냅니다.

동일 Luna 모델을 다섯 번 사용하므로 공통 편향이나 상관된 오류가 남을 수 있습니다. Sol의 재검증도 절대적인 사실 보증은 아닙니다. 금융·법률·의료·안전·최신 제품 정보는 기준일과 1차 출처를 확인하고 사용자가 최종 판단해야 합니다.

## 검증

저장소 루트에서 실행합니다.

```powershell
python -m unittest discover -s tests -v
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\council
git diff --check
codex doctor --summary --ascii --no-color
```

설정 파일과 모델 목록만으로 전체 실행 성공을 주장해서는 안 됩니다. 실제 검증에서는 고유한 Luna 결과 5개, 각각의 terminal status, 5/5 이후의 Sol 종합까지 확인해야 합니다.

## 저장소 구조

```text
codex-skills-council/
├─ .github/workflows/validate.yml
├─ council/
│  ├─ SKILL.md
│  ├─ agents/openai.yaml
│  ├─ assets/luna-worker.toml
│  └─ references/council-recipes.md
├─ docs/images/
│  ├─ council-banner.svg
│  └─ council-workflow.svg
├─ tests/test_council_contract.py
├─ LICENSE
└─ README.md
```

MIT License
