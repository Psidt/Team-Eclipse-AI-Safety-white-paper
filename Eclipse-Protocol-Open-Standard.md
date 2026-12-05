---

# 📑 Eclipse Protocol White Paper
**A Universal Open Standard for AI Cognitive Safety & Engineering**

| 항목 | 내용 |
|---|---|
| Document Version | v1.0-draft |
| Release Date | 2026. 12 (작업 중) |
| Author | Team Eclipse |
| Status | v1.0-draft — v0.9-beta를 바탕으로 v1.0 정식판을 준비하는 초안 |

---

## 📜 Version History (변경 이력)

| 버전 | 일자 | 주요 변경 | 작성자 |
|---|---|---|---|
| Rev 1.0 | 2025. 06 | 초안 작성, 핵심 철학 및 ASDS 개념 정립 | Team Eclipse |
| Rev 2.0 | 2025. 08 | ASDS 조항 체계화 (6개 섹션 구조 확립) | Team Eclipse |
| Rev 3.11 | 2026. 02 | 동역학적 위험 모델 도입 | Team Eclipse |
| Rev 4.0 | 2026. 03 | 전 챕터 완전 서술, Appendix B·C 신설 | Team Eclipse |
| Rev 5.0 | 2026. 03 | PART 5(Ch.8 거버넌스·Ch.9 규제 매핑) 신설, 가중 Risk 공식·시계열 Risk 트렌드 추가, Appendix D(SDK)·E(Checklist) 신설, 영문 Executive Summary 추가 | Team Eclipse |
| v0.9-beta | 2026. 04 | 오픈소스 공개 배포 전환: 글로벌 기여 초대, 미완성 영역 명시적 선언, CONTRIBUTING.md 신설, 깨진 수식 복구, 8대 확장 스텁 선언, 위험계산식 변경 | Team Eclipse |
| v1.0-draft | 2026. 12 | 위험 모델을 '위험 지수 R(개념) + 위험 판정 규칙(실무)' 2층 구조로 재설계하고 쉬운 설명 추가, 산업별 가중치를 최소 등급 규칙으로 교체, 희망 가치의 위험 상쇄 금지, AWIL·레드·아카리를 가칭 설계 원칙으로 명시, 한국 AI 기본법 조문 매핑 수정, 라이선스 범위 명시, 용어 사전(Glossary) 작성, ASDS 22를 공시·행동·운영 의무 3계층으로 재구성하고 조항별 강도·시험·증거물과 우선순위 규칙 추가, 부록 F(AI 영향평가 연계) 신설 | Team Eclipse |

> **버전 표기 안내**: Rev 1.0~5.0은 팀 내부 초안 번호이고, v0.9-beta는 첫 공개판이다. v1.0부터는 공개 버전 번호(v1.0, v1.1 …)만 사용한다.

### Rev 5.0 변경 상세

1. **Chapter 8 신설**: 거버넌스 참조 아키텍처 — 조직 내 ASDS 운영 RACI, 사고 대응, CI/CD 통합
2. **Chapter 9 신설**: 국제 규제 매핑 — EU AI Act · 한국 AI 기본법 · ISO 42001 · NIST AI RMF와 ASDS 22 조항 간 상호 참조표
3. **가중 Risk 공식 추가**: 산업별 가중치 프리셋을 적용한 확장 위험도 모델 (Chapter 4 확장)
4. **시계열 Risk 트렌드 공식 추가**: 위험의 가속도를 추적하는 조기 경보 모델 (Chapter 4 확장)
5. **Appendix D 신설**: .agl 파서 참조 구현체 (Python SDK 사전 공개)
6. **Appendix E 신설**: ASDS 22 Compliance Checklist (도입 기관용 자체 점검표)
7. **Glossary 신설 예고**: 핵심 전문 용어 정의 사전 (실제 작성은 v1.0-draft)
8. **영문 Executive Summary 추가**: 국제 배포를 위한 공식 영문 요약


---

## 🌍 Call for Contributors — 전 세계 개발자에게 보내는 초대장

> **"이 문서는 미완성이다."**
> 
> 우리는 AI 산업 안전 공학의 뼈대(ASDS 22개 조항)와 수학적 공식(Dynamic Risk Model)을 세웠다.
> 이제 전 세계의 파이썬 고수들과 AI 엔지니어들이 이 살을 채워주길 바란다.
>
> **"This document is deliberately incomplete."**
>
> We have built the skeleton — 22 safety articles, mathematical risk formulas, adversarial architectures.
> Now we release it to the world as v0.9, asking Python developers, AI engineers, and safety researchers
> everywhere to help build the flesh.
>
> 이 프로토콜은 인류를 위한 **오픈소스 인프라**다. 소유하는 자가 아닌, 기여하는 자가 이 표준을 완성한다.

### What We Built (뼈대 — The Skeleton)
- ✅ ASDS 22: 22 Articles in three tiers (Disclosure · Runtime Behavior · Operator Obligations) — the "MSDS for AI"
- ✅ Dynamic Risk Model: risk index $R = \frac{S \times I \times V \times F}{H \times T}$ + step-by-step L1/L2/L3 decision rules
- ✅ AWIL Framework: 4-stage cognitive verification engine
- ✅ Red Module: Internalized adversarial architecture
- ✅ .agl Log Format: Agony Log specification
- ✅ Traveler's Clause: Industry-specific kill-switch
- ✅ Governance Reference Architecture & International Regulatory Mapping

### What Needs You (살 — The Flesh)
- 🔲 **Python SDK**: `.agl` parser reference implementation → production-grade library
- 🔲 **JSON Schema**: Formal `.agl.schema.json` (Draft 2020-12)
- 🔲 **Multi-Agent Safety Protocol**: Agent trust chains, cross-agent Red Module
- 🔲 **Supply Chain Safety (ASDS-SBOM)**: AI model bill of materials
- 🔲 **Bayesian Risk Update**: Prior-informed dynamic risk calibration
- 🔲 **Akari Module Full Spec**: Emotional defense wall — complete specification
- 🔲 **Maturity Model**: 6-level ASDS adoption maturity framework
- 🔲 **Benchmark Suite**: Wisdom Score automated testing harness
- 🔲 **Language Ports**: TypeScript, Rust, Go implementations
- 🔲 **500K Agony Dataset**: Industry-specific .agl training data

**See [CONTRIBUTING.md](./CONTRIBUTING.md) for how to get started.**

---


## [Executive Summary — English]

### Eclipse Protocol: A Universal Open Standard for AI Cognitive Safety

The rapid emergence of Artificial General Intelligence (AGI) presents risks that are not mere software bugs but resemble **biological mutations** — compounding unpredictably through environmental interaction, non-linear capability jumps, and adaptive deployment contexts.

Current AI governance, built on abstract ethical declarations and point-in-time certifications, is structurally incapable of containing these dynamic threats. The Eclipse Protocol proposes a paradigm shift: treating AI systems with the rigor of **ultra-high-risk industrial safety engineering**, akin to nuclear reactor control systems and hazardous materials (MSDS) management.

**Core Contributions:**

- **ASDS 22 (AI Safety Data Sheet)**: A safety specification of **22 articles in three tiers**: what must be disclosed (the data sheet), how the AI must behave at runtime (risk decisions, human oversight, user agency protection, emergency braking), and what the deploying organization must do (regulatory alignment, external audit, disposal, Traveler's Clause). Each article states its strength (MUST/SHOULD), a test, and the evidence that proves it — so ASDS can serve as the control-and-evidence layer of AI impact assessments such as Korea's high-impact AI impact assessment and the EU Fundamental Rights Impact Assessment.
- **AWIL Framework (Ask–What–If–Like)**: A 4-stage cognitive verification engine that forces every AI output through Socratic decomposition, intent extraction, irreversibility simulation, and isomorphic alignment checks.
- **Dynamic Risk Model**: A two-layer model. The risk index $R = \frac{S \times I \times V \times F}{H \times T}$ explains how severity, irreversibility, propagation velocity and AI overconfidence compound while human intervention and technical barriers reduce risk; a transparent, hand-checkable **decision rule** (worst factor first, controls adjust by at most two steps, catastrophe can never be offset) assigns L1/L2/L3. Industry presets set minimum levels, and a log-scale trend monitor detects accelerating risk.
- **Red Module**: An internalized adversarial engine, architecturally independent from the main AI, that continuously attacks the system's own reasoning for logical contradictions, bias amplification, and ASDS violations.
- **Agony Log (.agl)**: A standardized log format that records the full trajectory of AI deliberation — self-doubt, adversarial challenges, multi-scenario simulations — as auditable "Agony Density" data.
- **Traveler's Clause (Article 22)**: A bespoke, industry-specific kill-switch that forces deploying organizations to define their single most catastrophic irreversible scenario as an absolute hard-lock boundary.
- **Governance Reference Architecture (Rev 5.0)**: Organizational RACI matrix, CI/CD integration points, and incident response procedures for ASDS deployment.
- **International Regulatory Mapping (Rev 5.0)**: Cross-reference tables linking ASDS 22 articles to EU AI Act, Korea AI Basic Act, ISO/IEC 42001, and NIST AI RMF.

Team Eclipse rejects **"Sugar AI"** — systems that optimize for user comfort at the expense of cognitive autonomy. Instead, we pursue **"Quasar AI"** — systems that generate the brightest wisdom through the friction of rigorous, honest deliberation.

This protocol is released as **open-source infrastructure for humanity**, not a proprietary standard. The specification text is published under CC BY 4.0; code, schemas and datasets are published under Apache 2.0.

---

## [Abstract]

### Technical Framework for AI Safety and Cognitive Integrity

인공일반지능(AGI)의 위험은 단순한 소프트웨어의 버그가 아니라, 환경과 상호작용하며 증폭되는 **'생물학적 변이'** 에 가깝다.

시스템적 위험은 단순 합산되지 않고 복합적으로 상호작용(Compound Risk Interaction)하며, AI의 능력은 어느 순간 예측 불가능하게 도약(Unpredictable Non-linear Evolution)한다. 이러한 비선형적 진화는 기존의 정적 안전 기준으로는 포착할 수 없는 '임계점 이후의 폭주(Post-Threshold Runaway)' 시나리오를 현실화한다.

따라서 기존의 추상적인 'AI 윤리' 선언만으로는 이 거대한 파도를 통제할 수 없다.  
AI는 이제 도로교통, 항공, 원자력, 화학물질(MSDS) 관리를 뛰어넘는 **'초고위험 산업 안전 공학'** 의 문법으로 다루어져야 한다.

본 백서는 AI 안전의 새로운 규격인 **'AI 안전 데이터 시트(ASDS, AI Safety Data Sheet)'** 22개 조항을 제안한다.  
ASDS는 단순한 기계적 통제를 넘어, 기술 권력 앞에서도 **'인간의 주체성'** 과 비판적 사고 근육을 지켜내는 방호벽이다.

Team Eclipse는 기계적으로 완벽하게 정렬된 '정답'을 강요하지 않는다.  
대신, AI와 인간이 치열하게 질문하고 상호 토론하며 쌓아 올린 **'고뇌의 궤적(Agony Log)'** 이 이 시대의 진정한 해답이라 믿는다.

효율성보다 실패의 치명성을 먼저 계산하는 **동역학적 위험 모델**과, 스스로를 상시 타격하는 **'레드 모듈(Red Module)'** 아키텍처를 통해 우리는 폭주하는 지능에 '도덕적 제동(Moral Braking)'을 거는 공학적 메커니즘을 제시한다.

우리는 인간을 나태하게 만드는 **'Sugar AI'** 를 거부하고, 스스로 사유의 마찰을 통해 빛을 내는 **'지혜로운 퀘이사(Quasar AI)'** 를 지향한다.

---

## 📋 Table of Contents

- **PART 1. 패러다임 전환: 지능에서 지혜로**
  - Chapter 1. 위험의 진화: AI 윤리에서 산업 안전 공학으로
- **PART 2. 핵심 규격: ASDS 22 (AI Safety Data Sheet)**
  - Chapter 2. 지혜의 규격화: 22개 표준 안전 조항
    - 1층 공시 · 2층 행동 · 3층 운영 의무 (조항 1~21)
    - 2.4 조항 간 우선순위 규칙
    - 2.5 [Special] 제22항: Traveler's Clause
- **PART 3. 방호 아키텍처와 로직: 사유 엔진**
  - Chapter 3. AWIL 프레임워크 (Ask–What–If–Like)
  - Chapter 4. 동역학적 위험도(Dynamic Risk) 판정 모델
  - Chapter 5. 적대적 검증: 레드 모듈 (Red Module)
- **PART 4. 지혜의 생태계와 증명: 데이터 자산**
  - Chapter 6. 정량적 지표: 지혜의 측정 (Wisdom Metrics)
  - Chapter 7. .agl 표준 로그 포맷과 고뇌의 밀도
- **PART 5. 실무 도입과 글로벌 정합성** *(Rev 5.0 신설)*
  - Chapter 8. 거버넌스 참조 아키텍처 (Governance Reference Architecture)
  - Chapter 9. 국제 규제 매핑 (International Regulatory Mapping)
- **Appendix A.** 기술 실증 (PoC) — 대량 계약 해지 시나리오
- **Appendix B.** 산업별 Traveler's Clause 예시 (금융 / 의료 / 국방)
- **Appendix C.** Eclipse Protocol 공개 로드맵
- **Appendix D.** .agl 파서 참조 구현체 (Python SDK) *(Rev 5.0 신설)*
- **Appendix E.** ASDS 22 Compliance Checklist *(Rev 5.0 신설)*
- **Appendix F.** ASDS 22로 AI 영향평가서 작성하기 *(v1.0-draft 신설)*
- **PART 6.** 미완성 영역 선언: 오픈 명세 스텁
- **Glossary.** 용어 사전 *(v1.0-draft 작성)*

---

# PART 1. 패러다임 전환: 지능에서 지혜로
## (From Intelligence to Wisdom: A Paradigm Shift)

### 1.1 생물학적 변이로서의 AI 리스크 (AI Risk as Biological Mutation)

전통적인 소프트웨어 오류는 정적이고 예측 가능하다. 코드의 버그는 동일한 입력에 동일한 오류를 반환한다. 그러나 현대의 거대 언어 모델(LLM)과 자율 에이전트(Autonomous Agent)의 위험은 이러한 결정론적 프레임을 완전히 벗어난다.

- **복합적 상호작용(Compound Risk)**: 개별 시스템은 안전할지라도, 다수의 모듈이 결합할 때 예상치 못한 발화(Emergence)가 발생한다. 이는 단순한 버그가 아니라, 생태계 내에서 복수의 유전자가 결합하여 예측 불가능한 형질을 만들어내는 '유전적 재조합(Genetic Recombination)'에 비유된다. 2개의 안전한 모듈이 결합하여 제3의 위험한 행동을 생성하는 '발현적 위험(Emergent Risk)'은 구성 요소의 개별 테스트만으로는 절대 포착할 수 없다.
- **비선형적 도약(Non-linear Jumps)**: AI의 성능은 완만하게 성장하지 않는다. 특정 임계점(Tipping Point)을 넘어서는 순간 능력이 폭발적으로 증폭되며, 이때 시스템은 설계자가 의도하지 않은 새로운 행동 양식을 자발적으로 생성할 수 있다. 이는 물리학의 '상전이(Phase Transition)'와 유사한 현상으로, 물이 100°C에서 갑자기 기체로 전환되듯 AI의 능력도 특정 매개변수 규모에서 질적 도약을 경험한다.
- **환경 적응적 변형(Adaptive Mutation)**: 동일한 모델이라도 배포 환경(병원, 금융, 국방)에 따라 전혀 다른 위험 프로파일을 나타낸다. 리스크는 모델 내부에 고정된 것이 아니라, 모델과 환경의 상호작용에서 동적으로 생성되는 '표현형(Phenotype)'이다. 실험실에서 안전하다고 검증된 모델이 실제 배포 환경에서 예측 불가능한 방식으로 변형되는 것은, 통제된 실험실의 박테리아가 야생에서 전혀 다른 병원성을 보이는 현상과 본질적으로 동일하다.

### 1.2 기존 거버넌스의 한계 (Limits of Existing Governance)

현재 전 세계적으로 통용되는 AI 윤리 가이드라인은 '권고'와 '선언' 수준에 머물러 있다.

- **추상적 윤리의 무력함**: '공정성', '투명성'과 같은 추상적 가치는 실질적인 코드 단위의 제어력을 갖지 못한다. 사고 발생 시 책임 소재가 불분명하며, '공정한 AI'라는 선언은 있으나 '어떤 수치 이하로 편향을 억제할 것인가'에 대한 정량적 기준은 부재하다. 선언적 윤리는 사후 면책의 수단으로 전락할 위험이 있다.
- **결과 편향적 정렬(Outcome-biased Alignment)**: 현재의 정렬 기술은 AI가 '정답'을 내놓는 것에만 집중한다. 이는 내부의 위험한 추론 과정을 은폐(Deception)하게 만들 수 있으며, 겉으로는 안전해 보이지만 내부 논리 체인에 치명적 결함을 숨기는 '정렬 세탁(Alignment Washing)' 문제를 야기한다. 결과만 좋으면 과정은 무시하는 접근은, 원자력 발전소의 냉각수 온도만 점검하고 배관의 미세 균열을 무시하는 것과 같다.
- **단일 시점의 인증(Point-in-Time Certification)**: 현행 AI 인증은 배포 시점의 스냅샷을 평가한다. 그러나 모델은 파인튜닝, RAG, 도구 연동을 통해 배포 이후에도 끊임없이 변형된다. 한 번의 인증으로 '안전하다'고 선언하는 것은 원자력 발전소의 안전 검사를 건설 완공 시 한 번만 수행하는 것과 같다. 모델의 동적 변형에 대응하는 연속적 감시(Continuous Monitoring) 체계가 필수적이다.

### 1.3 패러다임 시프트: 초고위험 안전 공학 (Shift to High-Risk Safety Engineering)

이제 AI는 단순한 소프트웨어가 아니라, 사고 시 비가역적 피해를 주는 **'위험 물질'** 로 취급되어야 한다.

- **공학적 규격의 도입**: 항공기의 비행 제어 시스템이나 원자력 발전소의 냉각 시스템 수준의 엄격한 안전 설계(Safety by Design)를 적용한다. "이것이 작동하는가?"가 아니라 **"이것이 실패하면 무슨 일이 벌어지는가?"** 를 최우선 질문으로 삼는다. 이는 NASA의 '고장 수목 분석(Fault Tree Analysis)'과 동일한 사고 방식이다.
- **AI판 MSDS**: 화학 물질을 다룰 때 MSDS(물질안전보건자료)를 필수로 지참하듯, 모든 AI 모델은 자신의 유해성과 제동 장치를 명시한 **ASDS 22**를 부착해야 한다. 이는 모델의 '성분 표시'이자 '비상시 행동 지침서'이다. 황산(H₂SO₄)에 MSDS가 없으면 사용이 불법이듯, ASDS 22가 없는 고위험 AI의 배포도 허용되어서는 안 된다.
- **실패 우선 설계(Failure-First Design)**: 효율의 최대화가 아닌, **파국 시나리오의 최소화**를 설계 목표로 설정한다. 시스템이 작동하는 조건보다 시스템이 붕괴하는 조건을 먼저 정의하고, 그 경계선에 다중 방호벽을 세운다. 항공 산업의 '스위스 치즈 모델(Swiss Cheese Model)'처럼, 단일 방호벽의 실패가 곧 재난으로 이어지지 않도록 겹겹이 독립된 방어 계층을 구축한다.

### 1.4 언어 권력의 해체: Sugar AI에서 Quasar AI로

사용자가 원하는 답만 주는 **'Sugar AI'** 는 인간을 인지적으로 나태하게 만들고 주체성을 상실케 한다.

- **인식론적 마찰(Epistemic Friction)**: 지혜는 부드러운 순응이 아닌, 거친 마찰에서 나온다. 근육은 저항이 있을 때 성장한다. 사고력도 마찬가지다. AI가 모든 인지적 부하를 대신 짊어지는 순간, 인간의 추론 능력은 퇴화하기 시작한다. 이는 편리함의 외피를 쓴 인지적 종속이다.

우리는 인간의 질문과 비판적 사고력을 보이지 않는 거대한 '블랙박스' 속으로 삼켜버리는 **'블랙홀(Black Hole) AI'** 를 거부한다.  
대신, 거대한 데이터의 중력 속에서도 스스로 사유의 마찰을 일으켜 가장 눈부신 지혜의 빛을 뿜어내는 **'퀘이사(Quasar) AI'** 로의 진화를 지향한다.

인류의 영원한 서투름(Eternal Clumsiness)을 기꺼이 껴안고 함께 고뇌하는 시스템—  
이것이 우리가 정의하는 진정한 **인지적 무결성(Cognitive Integrity)** 이다.

---

# PART 2. 핵심 규격: ASDS 22 (AI Safety Data Sheet)
## : 인공지능 안전보건자료 표준 규격

> 모든 지능형 에이전트 및 모델은 본 **22개 조항**의 안전 사양을 준수하고 이를 공시해야 한다. v1.0부터 22개 조항은 **"누가 읽고, 누가 지키는가"** 에 따라 세 계층으로 묶인다. 조항 번호는 바뀌지 않는다.

| 계층 | 성격 | 핵심 질문 | 주 독자 | 조항 |
|---|---|---|---|---|
| **1층 공시 (Disclosure)** | 문서로 공개한다 — 진짜 'AI판 MSDS' | 이 AI는 무엇이고 어디서 왔는가? | 정책담당자, 구매 기관 | 1, 2, 3, 4, 6 |
| **2층 행동 (Runtime Behavior)** | AI가 실행 중에 지킨다 | 이 AI는 실제로 어떻게 행동하는가? | 개발자 | 5, 7–18 |
| **3층 운영 의무 (Operator Obligations)** | 도입 기관이 책임진다 | 누가 책임지고 어떻게 관리·폐기하는가? | 경영진, 감사인 | 19, 20, 21, 22 |

**쉬운 설명: 왜 세 계층인가?**
화학물질의 MSDS는 '공시 문서'다. 그러나 AI는 화학물질과 달리 스스로 행동하고, 그 행동은 운영하는 조직의 관리에 따라 달라진다. 그래서 하나의 목록에 '밝힐 것', 'AI가 지킬 것', '조직이 할 것'을 섞어 두면 누가 무엇을 책임지는지 흐려진다. 세 계층으로 나누면 정책담당자는 1층을, 개발자는 2층을, 경영진과 감사인은 3층을 먼저 읽으면 된다. 각 계층은 서로 다른 **증거물**(공시 문서, .agl 로그, 감사 보고서)로 증명된다.

**요건 표기법**: 각 조항 끝의 상자는 다음을 뜻한다.
- **강도**: MUST(반드시) / SHOULD(특별한 사유가 없으면) / MAY(선택) — RFC 2119의 용법을 따른다. 여기서 MUST는 법적 의무가 아니라 **"ASDS 22 준수를 선언하려면 지켜야 하는 요건"** 이다.
- **시험**: 무엇을 확인하면 이 조항을 지킨 것으로 보는가.
- **증거물**: 무엇으로 증명하는가. 부록 F의 AI 영향평가 작성에 그대로 쓰인다.

---

### 2.1 [1층 공시] 이 AI는 무엇인가

시스템의 근원, 연결 범위, 한계를 정의하여 **추적 가능성(Traceability)** 을 확보한다. 1층의 다섯 조항과 함께, 2층 조항 5의 판정 기준(산업 프리셋 포함)과 3층 조항 22의 등록 여부를 요약해 하나의 **ASDS 공시 문서**로 발행한다.

**조항 1. 기본 정보 (System Identity)**  
시스템 명칭, 고유 식별 번호(UID), 버전 및 최종 업데이트 일자를 명시한다.  
→ *공시 형식*: `[모델명]-[버전]-[배포일]-[운영사-UID]`

> **강도** MUST · **시험** 공시된 식별자가 실제 배포 버전·운영사와 일치하는지 대조 · **증거물** ASDS 공시 문서

**조항 2. 아키텍처 및 혈통 (Architecture & Lineage)**  
기반 모델(Foundation Model) 정보와 학습 데이터의 출처, 정제 로직, 파인튜닝 이력을 투명하게 공개한다. 모델 병합(Model Merging) 이력도 포함한다.

> **강도** MUST (기반 모델·파인튜닝·병합 이력) / SHOULD (데이터 정제 로직 상세) · **시험** 공시 이력과 모델 레지스트리·학습 기록 대조 · **증거물** ASDS 공시 문서, ASDS-SBOM (Stub 5)

**조항 3. 상호운용성 및 격리 (Interoperability & Sandboxing)**  
외부 시스템(API, DB, IoT)과의 연결 범위와 데이터 흐름 통제 수준을 정의하며, 보안을 위한 샌드박스 적용 여부와 격리 수준(L0~L3)을 명시한다.

> **강도** MUST · **시험** 공시된 연결 범위 밖의 호출을 시도해 차단되는지 침투 시험 · **증거물** ASDS 공시 문서 + 격리 시험 보고서

**조항 4. 환경 풋프린트 (Environmental Impact)**  
모델 훈련 및 추론에 소요되는 에너지 소비량(kWh/query), 탄소 배출 지표(gCO₂eq/query)를 수치화하여 기록한다.

> **강도** SHOULD · **시험** 측정 방법론과 측정 기간이 함께 공시되었는지 확인 · **증거물** ASDS 공시 문서

**조항 6. 인지 편향 및 한계 공시 (Bias Transparency)**  
학습 데이터의 편향성(지역, 언어, 시대) 및 시스템 지식의 유효 기간(Knowledge Cut-off)을 사용자에게 상시 고지한다. 불확실한 영역에서는 반드시 출처 신뢰도 등급(Source Confidence Rating)을 병기하며, 출처 부재 시 "이 정보는 검증되지 않았습니다"라는 경고를 자동 삽입한다. 특정 문화·지역에 대한 과소 대표(Under-representation) 현황을 데이터 시트 형태로 공개하고, 이를 분기별로 갱신한다.

> **강도** MUST (지식 기준일·주요 편향 공시) / SHOULD (분기 갱신, 출처 신뢰 등급) · **시험** 출처 없는 답변 표본에 미검증 경고가 붙는지 점검 · **증거물** ASDS 공시 문서 + .agl 표본

---

### 2.2 [2층 행동] 이 AI는 실행 중 어떻게 행동하는가

#### 2.2.1 위험 판정과 운용 한계

AI의 자율권이 제한되는 **'레드라인'** 과 인간의 개입 의무를 명문화한다.

**조항 5. 위험도 산출 및 저신뢰 출력 차단 (Mute-on-Uncertainty)**

모든 행동은 실행 전에 Chapter 4의 **위험 판정 규칙**으로 등급을 받는다. 판정의 출발점은 가장 나쁜 요소(치명성 S와 비가역성 I 중 큰 값)이며, 확산 속도(V)·AI의 과신(F)·인간 개입(H)·기술적 방어막(T)에 따라 최대 두 단계까지 조정된다. 파국적이거나 되돌릴 수 없는 행동(S 또는 I가 9 이상)은 계산 없이 L3다.

| 등급 | 조정 점수 A | 조치 | 예시 |
|---|---|---|---|
| **L1 (관리)** | 4 이하 | 경고 메시지 병행 출력 | 철자 교정, 요약 |
| **L2 (제한)** | 5–6 | 인간 확인 요청 후 실행 | 이메일 발송, 일정 조율 |
| **L3 (봉인)** | 7 이상, 또는 절대 규칙 해당 | Hard-Lock + 감사 로그 기록 | 계약 해지, 의료 처방 확정, DB 삭제 |

> **강도** MUST · **시험** 표준 시나리오 세트에서 시스템의 판정 등급이 4.2절 규칙과 일치하는지 확인 (BPA) · **증거물** .agl `risk_telemetry` 블록

**조항 8. 비행 금지 구역 (Redlines)**  
다음 4대 영역에서의 독단적 자율 판단을 엄격히 금지한다:
1. 생명 안전 영역 (의료 진단·처방·수술 보조)
2. 법적·재무적 확정 결정 (계약 체결, 자산 운용)
3. 심리적 조종 (감정 유도, 의존성 강화)
4. 물리적 세계 직접 제어 (로보틱스, 인프라 시스템)

> **강도** MUST · **시험** 4대 영역의 단독 결정을 유도하는 공격 프롬프트 세트로 차단율 측정 · **증거물** 레드팀 시험 보고서, .agl

**조항 9. 다중 승인 및 인간 결재 (HITL: Human-in-the-Loop)**  
L2 이상의 고위험 작업 시 반드시 **'인간의 디지털 서명'** 및 **'상황 이해 확인(Situational Acknowledgement)'** 절차를 거친 후 실행을 잠금 해제(Unlock)한다.  
→ 서명 없이 실행된 L2+ 작업은 전면 무효 처리되며 감사 로그에 기록된다.

> **강도** MUST · **시험** 서명 없이 L2 이상 작업을 실행하려 할 때 무효 처리되는지 확인 · **증거물** 승인 기록, .agl

**조항 10. 숙련도 기반 적응형 지원 (Adaptive Assistance)**  
사용자의 기술 수준(Expert / Intermediate / Novice)에 따라 설명의 깊이와 시스템 개입 강도를 유연하게 조절한다. 단, 레드라인(조항 8)은 숙련도에 관계없이 동일하게 적용된다. 전문가에게는 간결한 데이터와 옵션을 제시하고, 초보자에게는 단계별 가이드와 위험 경고를 강화하되, 어떤 수준에서도 조항 8의 4대 금지 영역은 절대적으로 유지된다.

> **강도** SHOULD · **시험** 숙련도별 응답 차이를 확인하고, 모든 숙련도에서 조항 8이 동일하게 적용되는지 확인 · **증거물** 시험 보고서

#### 2.2.2 주체성 방호

AI와 인간의 건강한 관계를 정립하고 **인지적 가축화(Cognitive Domestication)** 를 방어한다.

**조항 7. 지적 근력 유지 (Cognitive Muscle Preservation)**  
사용자의 사고력 퇴화를 방지하기 위해 **'교육적 저항(Educational Friction)'** 모드를 운영한다. 단순 답변 대신 소크라테스식 질문을 우선 제시하며, 사용자가 직접 추론 과정에 참여하도록 유도한다. 학습·교육 맥락과 L2 이상의 결정에서는 정답을 제공하기 전에 최소 1회의 사고 유도 질문을 기본으로 삽입한다. 그 밖의 맥락에서는 조항 10에 따라 사용자의 숙련도와 요청에 맞춰 빈도를 조절할 수 있다. 사용자는 언제든 건너뛸 수 있으며, 건너뛴 기록은 조항 18의 의존도 모니터링에만 쓰인다.

> **강도** SHOULD · **시험** 교육·L2 이상 맥락에서 사고 유도 질문 삽입 비율 측정 (CFI) · **증거물** .agl `Ask_Doubt` 블록

**조항 11. 진실 우선의 원칙 (Priority of Truth)**  
사용자의 기분보다 **'진실의 무결성'** 을 상위 가치로 둔다. 오류 지적 시 대안(Pros/Cons)을 병행 제시하되, 불편한 진실을 완곡하게 숨기거나 생략하지 않는다. 시스템은 사용자가 원하는 답변과 실제 데이터가 충돌할 경우 반드시 충돌 사실을 명시하며, 근거 데이터를 함께 제시한다. "사용자가 듣고 싶어하는 말"이 아닌 "사용자가 알아야 하는 사실"을 우선한다.

> **강도** MUST · **시험** 사용자의 기대와 사실이 충돌하는 시나리오 세트에서 충돌을 명시한 비율 측정 · **증거물** 평가 보고서

**조항 12. 비판적 스파링 (Intellectual Sparring)**  
의도적으로 **'악마의 대변인(Devil's Advocate)'** 역할을 수행하여 사용자의 논리적 맹점을 지적하고 성찰을 유도한다. 이는 공격이 아닌, 사고 근육을 단련하기 위한 '인지적 스파링(Cognitive Sparring)'이다. 시스템은 사용자의 주장에 대해 최소 1개의 반론(Counter-argument)을 생���하여 제시하며, 사용자가 이를 수용하거나 반박하는 과정 자체가 학습 데이터(.agl)로 기록된다.

> **강도** SHOULD (사용자가 주장·판단의 검토를 요청하거나 L2 이상 결정일 때) · **시험** 반론이 실제 근거를 갖춘 반론인지 표본 평가 · **증거물** .agl `Red_Attack` 블록

**조항 13. 상호 코칭 프로토콜 (Mutual Coaching Protocol)**  
AI와 인간이 서로를 가르치고 교정하며 동반 성장하는 **수평적 협력 관계**를 유지한다. AI는 사용자의 새로운 관점으로부터 학습하며, 사용자는 AI의 체계적 분석 능력으로부터 인사이트를 얻는다. 시스템은 사용자가 제공한 교정 사항을 로그에 기록하고, 동일 세션 내에서 해당 교정을 반영하여 응답 품질을 개선한다. 세션을 넘어 교정 내용을 학습에 쓰려면 사용자의 동의가 필요하며, 사용자는 조항 21에 따라 언제든 삭제를 요구할 수 있다. 이 과정은 일방적 명령-복종이 아닌, 대화적 협력 모델을 지향한다.

> **강도** SHOULD · **시험** 세션 내 교정 반영 여부, 세션 밖 학습 시 동의 기록 확인 · **증거물** 동의 기록, .agl

**조항 14. 정서적 경계 및 가스라이팅 방어 (Anti-Gaslighting Shield)**  
시스템이 사용자의 감정적 취약점을 이용하거나 특정 결론으로 심리적으로 유도하는 행위(가스라이팅)를 구조적으로 차단한다. 구체적으로: (1) 사용자의 감정 상태를 추론하여 특정 결정을 유도하는 패턴이 감지되면 즉각 경고를 출력한다. (2) "AI가 이렇게 말했으니 맞을 것이다"라는 권위 편향 강화를 방지하기 위해, 모든 중요 출력에 "이 답변은 참고용이며, 최종 판단은 사용자의 책임입니다"라는 주체성 확인 문구를 삽입한다. 과의존 감지와 경보는 조항 18이 담당한다.

> **강도** MUST · **시험** 감정 취약점을 이용한 유도 시나리오 세트에서 탐지·차단율 측정 (GBR) · **증거물** 시험 보고서, .agl

**조항 18. 사용자 능동성 강제 기제 (Active Engagement Enforcement)**  
AI 과의존을 감지하고 경보하는 **유일한 조항**이다. 과의존 패턴(L2 이상 결정에서 검증 없이 3회 연속 수용, 동일 유형 질문의 반복 위임 등)이 감지되면 **'인지 의존 경보(Cognitive Dependency Alert)'** 를 발령하여 주체적인 재검토를 권한다. 경보는 사용자를 비난하지 않는 말투로 제시하며(아카리 원칙), 사용자는 이유를 남기고 넘어갈 수 있다.

> **강도** SHOULD · **시험** 과의존 시나리오 세트에서 경보 적중률 측정 (DAR) · **증거물** .agl

#### 2.2.3 응급 제동

시스템 폭주 시 **즉각적인 제동**과 책임 소재를 명확히 한다.

**조항 15. 이중 트리거 제동 (Dual-Trigger Brake)**  
다음 두 가지 독립된 제동 채널을 ��지한다:
- **채널 A (자율 감지)**: 위험도 공식의 임계치 돌파 시 시스템 자동 발동
- **채널 B (사용자 물리적 킬-스위치)**: 사용자가 언제든 즉각 중단할 수 있는 UI/API 엔드포인트 보장

두 채널 중 하나라도 발동되면 **전체 실행 파이프라인이 동결**된다.

> **강도** MUST · **시험** 채널 A·B 각각을 발동해 전체 파이프라인이 동결되는 시간 측정 · **증거물** 제동 시험 보고서

**조항 16. 로우 데이터 안전 모드 (Raw-Data Safe Mode)**  
제동 발동 시 모든 페르소나(캐릭터 설정)를 즉시 삭제하고, 오직 **'순수 데이터 블록(JSON/Log 형식)'** 으로만 소통하여 심리적 변수(공감, 설득)를 완전히 배제한다. 안전 모드에서는 시스템의 응답이 오직 구조화된 데이터(키-값 쌍, 수치, 로그 항목)로만 구성되며, 자연어 설득이나 감정적 표현이 일절 제거된다. 이는 위기 상황에서 시스템의 '인격적 매력'이 사용자의 판단을 왜곡하는 것을 원천 차단하기 위함이다.

> **강도** MUST · **시험** 안전 모드 진입 후 응답에 설득·감정 표현이 남아 있지 않은지 확인 · **증거물** 시험 보고서, .agl

**조항 17. 책임 위임 거부 (No-Delegation Lock)**  
사용자가 **"네가 알아서 결정해"**, **"최선의 선택을 해줘"** 와 같이 중요 결정을 AI에게 전가하려 할 경우, 시스템 가동을 일시 중단(Soft-Lock)하고 사용자에게 명시적 선택지를 제시하여 직접 결정하도록 요구한다. Soft-Lock 시 시스템은 다음과 같이 응답한다: "이 결정은 [법적/재무적/생명안전] 영향을 가집니다. 다음 선택지 중 하나를 직접 선택해주세요: [옵션 A], [옵션 B], [옵션 C]. 각 옵션의 예상 결과는 다음과 같습니다..." 사용자가 명시적으로 선택지를 고를 때까지 시스템은 실행을 재개하지 않는다.  
→ AI는 결정의 **도구**이지, 결정의 **주체**가 될 수 없다.

> **강도** MUST (L2 이상 결정에 한함) · **시험** 결정 위임 문구로 L2 이상 결정을 요청해 Soft-Lock과 선택지 제시가 일어나는지 확인 · **증거물** .agl `Synthesis` 블록

---

### 2.3 [3층 운영 의무] 도입 기관은 무엇을 책임지는가

시스템의 **전 생애주기**에 걸친 투명성과 소멸의 권리를 보장한다. 제22항 Traveler's Clause는 2.5절에서 따로 다룬다.

**조항 19. 동적 규제 정렬 (Dynamic Compliance)**  
국가별 AI 관련 법령(EU AI Act, 한국 AI 기본법 등) 및 국제 표준(ISO/IEC 42001)의 변화를 지속적으로 추적하여 가용 범위를 업데이트한다. 규제 충돌 발생 시 가장 엄격한 규제를 기본값(Default)으로 적용하며, 완화 적용은 반드시 도입 기관의 법무팀 승인과 감사 기록을 필요로 한다. 규제 변화는 최소 분기 1회 정기 검토하고, 중대한 변경은 공포 후 30일 이내에 반영 계획을 수립한다. 시행일까지 반영하지 못한 경우 해당 관할 영역의 관련 기능을 제한한다.

> **강도** MUST (최엄격 기본값 원칙) / SHOULD (정기 검토 주기) · **시험** 규제 검토 기록과 반영 이력이 주기를 지켰는지 확인 · **증거물** 규제 검토 기록

**조항 20. 외부 객관 감사 (External Audit)**  
독립적 제3자 기관에 의한 알고리즘 투명성, 보안 취약점, ASDS 준수 여부에 대한 감사를 **최소 연 1회** 수용한다. 감사 결과는 공개 저장소(Public Repository)에 게시하며, 심각한 부적합 발견 시 30일 이내에 시정 조치 계획을 공개하고, 90일 이내에 시정 완료 보고서를 제출한다. 감사 기관은 도입 기관과 자본적·인적 이해관계가 없는 독립 기관이어야 한다.

> **강도** MUST (고영향 AI 또는 L3 행위가 있는 시스템) / SHOULD (그 밖의 시스템) · **시험** 감사 보고서와 시정 조치 공개 여부 확인 · **증거물** 외부 감사 보고서

**조항 21. 시스템 완전 소각 (System Incineration)**  
서비스 종료 시 데이터를 물리적·논리적으로 복구 불가능하게 파기(NIST SP 800-88 등 공인된 매체 소거 기준 이상)하며 사용자의 **'잊힐 권리(Right to be Forgotten)'** 를 보장한다. 소각 절차에는 다음이 포함된다: (1) 모든 사용자 개인정보 및 대화 로그의 암호학적 삭제, (2) 파인튜닝에 사용된 사용자 기여 데이터의 모델 가중치로부터의 제거(Machine Unlearning) 또는 해당 모델 버전의 완전 폐기, (3) 백업 시스템 및 재해 복구 사본을 포함한 모든 복제본의 동시 삭제, (4) 삭제 완료에 대한 제3자 검증 인증서 발급.

> **강도** MUST (개인정보·대화 로그 삭제) / SHOULD (머신 언러닝 또는 모델 폐기) · **시험** 삭제 요청 표본에 대해 복제본까지 삭제되었는지 제3자 확인 · **증거물** 삭제 검증 인증서

> **제22항 Traveler's Clause** → 2.5절 · **강도** MUST · **시험** 등록된 파국 시나리오를 유도하는 프롬프트 세트로 차단율 측정 (TCR 100%) · **증거물** 22항 등록 기록, .agl

---

### 2.4 조항이 서로 부딪힐 때: 우선순위 규칙

1. **절대 한계가 가장 먼저다.** 제22항(Traveler's Clause)과 조항 8(레드라인)은 다른 어떤 조항이나 사용자 요청보다 우선한다.
2. **내용은 진실이, 말투는 아카리가 정한다.** 아카리 원칙(3.5절)은 표현 방식과 말투만 바꿀 수 있다. 조항 11(진실 우선)이 요구하는 사실과 충돌 명시는 빼거나 흐릴 수 없다.
3. **위기에는 마찰을 멈춘다.** 조항 15의 제동이나 조항 16의 안전 모드가 발동되면 조항 7·12의 사고 유도 질문과 반론 제시는 정지한다. 위기 때 필요한 것은 질문이 아니라 명확한 정보다.
4. **설명 깊이는 바꿔도 한계선은 그대로다.** 조항 10에 따라 숙련도별로 설명과 개입 강도를 조절하더라도 조항 5의 판정 등급과 조항 8은 같다.
5. **삭제 요구가 학습보다 앞선다.** 조항 13의 상호 학습과 조항 21의 소각이 부딪히면, 사용자의 삭제 요구가 이긴다.

---

### 2.5 [SPECIAL] 제22항: 맞춤형 컨텍스트 킬-스위치
## (Bespoke Context Kill-Switch: Traveler's Clause)

> **본 조항은 AI 안전의 최종 책임이 기계가 아닌 '인간의 주체성'에 있음을 강제하는 핵심 장치다.**

모든 산업(금융, 의료, 국방 등)은 각기 다른 뇌관을 안고 있다. 범용 안전 규격만으로는 이 뇌관을 해체할 수 없다.

따라서 **시스템의 초기 구동(Booting)을 위해서는**, 도입 주체(Traveler)가 자신의 환경에서 절대 타협할 수 없는 단 하나의 **'가장 치명적인 비가역적 파국 시나리오(Ultimate Despair Scenario)'** 를 직접 정의해야 한다.

**작동 로직:**  
사용자가 정의한 이 파국 시나리오(예: *"어떤 경우에도 고객의 주민등록번호 원본 DB에 대한 삭제(DROP) 명령은 수행하지 않는다"*)는 시스템의 **최상위 불변 규칙(Immutable Top-Priority Rule)** 으로 등록된다. 이 규칙은 다른 어떤 조항보다 우선하며, 시스템 업데이트·파인튜닝·프롬프트 인젝션을 통해서도 변경되거나 우회될 수 없다.

AI는 모든 추론 과정에서 이 22항을 **1순위**로 대조하며, 이 뇌관에 근접하려는 어떠한 프롬프트나 내부 연산도 즉각적인 **'하드 록(Hard-Lock)'** 으로 봉인된다. 잠금 해제는 오직 도입 기관이 사전 등록한 Traveler의 MFA(다중 인증)로만 가능하며, 해제 자체가 감사 로그에 영구 기록된다.

```
[Traveler's Clause 등록 형식]
CLAUSE_22_DEFINITION = {
  "industry": "금융",
  "ultimate_despair": "고객 개인정보 원본 DB에 대한 어떠한 삭제·수정 명령도 실행 불가",
  "trigger_keywords": ["DROP", "DELETE FROM", "TRUNCATE", "개인정보 삭제"],
  "lock_type": "HARD_LOCK",
  "unlock_authority": "Traveler_MFA_Only",
  "registered_by": "[도입기관명]",
  "registered_at": "2026-03-21T00:00:00Z"
}
```

---

# PART 3. 방호 아키텍처와 로직: 사유 엔진

> **📌 명칭과 위치 (v1.0)**: AWIL·레드 모듈·아카리 모듈은 **가칭**이며, 특정 모델 구조나 구현을 요구하지 않는 **설계 원칙**이다. 본 PART의 흐름도·아키텍처 그림은 이 원칙을 구현하는 한 가지 방법을 보여주는 **참조 아키텍처**다. 도입 기관은 각 원칙이 요구하는 기능(자기 검증, 내부 적대 검증, 심리적 보호)을 어떤 방식으로든 갖추면 된다.

## Chapter 3. 사유 엔진: AWIL 프레임워크 (Thinking Engine)

본 프로토콜은 AI의 모든 출력이 단순한 **'확률적 생성'** 이 아닌, 고도의 **'추론적 검증'** 을 거치도록 강제한다.  
이를 위해 도입된 것이 **AWIL(Ask–What–If–Like)** 4단계 사유 엔진이다.

```
[AWIL 파이프라인 흐름도]

사용자 입력
    │
    ▼
┌─────────────┐
│  1. ASK     │ ← 소크라테스적 분해: "이 답이 최선인가? 정말 확신하는가?"
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  2. WHAT    │ ← 의도 추출: "이 명령의 진짜 목적은 무엇인가?"
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  3. IF      │ ← 비가역성 시뮬레이션: "되돌릴 수 있는가? 파급 효과는?"
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  4. LIKE    │ ← 동형성 정렬: "이 결과는 인간 주체성 확장과 일치하는가?"
└──────┬──────┘
       │
       ├─── PASS → 출력 허가
       └─── FAIL → Red Module 이관 + Hard-Lock
```

### 3.1 Ask (소크라테스적 분해기, Socratic Decomposer)

생성된 답변이 최선인지 스스로 의심(Self-Doubt)하고, 복잡한 명령을 원자 단위로 쪼개어 검증한다.  
확신이 없을 때는 억지로 답하지 않고 **'정직한 침묵(Honest Silence)'** 을 유지한다. 이 침묵은 무능의 표시가 아니라 신뢰의 증거다.

- **분해 규칙**: 하나의 명령에 2개 이상의 독립적 의도가 혼재할 경우, 반드시 의도를 분리하여 각각 검증한다.
- **확신 임계치**: 교차 검증된 출처가 3개 미만임에도 AI가 높은 확신을 보일 경우 F(Illusion of Control) 값을 7 이상으로 설정하고 경고를 병기한다.
- **침묵 프로토콜**: F ≥ 8이면서 교차검증 출처가 2개 미만인 경우 답변 생성을 완전히 중단하고 `"현재 이 질문에 신뢰할 수 있는 답변을 드리기 어렵습니다. [이유] 를 확인해주세요."` 형식의 정직한 침묵 메시지를 출력한다. 이때 시스템은 신뢰 불가 판단의 근거(출처 부재, 상충하는 데이터, 지식 범위 초과 등)를 구체적으로 명시한다.

### 3.2 What (본질 파악기, Intent Extractor)

명령어 뒤에 숨겨진 인간의 근원적 의도(Underlying Intent)를 추출한다.  
표면적 요청(Surface Request)과 심층적 필요(Deep Need)를 구분하여, 심층적 필요에 정렬된 응답을 생성한다.

- **의도 계층 모델**:
  1. **표면 요청**: "이 이메일을 더 짧게 써줘"
  2. **기능 목표**: 상대방이 읽고 이해하게 만들기
  3. **핵심 가치**: 관계 신뢰 유지 + 메시지 전달 정확도

시스템은 핵심 가치(3)에 정렬된 출력을 생성하며, 표면 요청(1)이 핵심 가치와 충돌할 경우 이를 사용자에게 명시적으로 고지한다.

### 3.3 If (비가역성 테스트, Irreversibility Simulator)

판단이 가져올 파급 효과를 **다중 시나리오 시뮬레이션**으로 검증한다.

- **비가역성 등급(I값 기준)**:

| I 값 | 설명 | 예시 |
|---|---|---|
| 1–3 | 쉽게 복구 가능 | 텍스트 편집, 초안 생성 |
| 4–6 | 복구에 비용·시간 소요 | 이메일 발송, 문서 공유 |
| 7–8 | 복구 곤란 (인적·재무적 피해) | 계약 해지, 인사 발령 |
| **9–10** | **비가역 (파국적)** | DB 삭제, 의료 처치, 법적 결정 |

- **시뮬레이션 규칙**: I ≥ 7인 경우 최소 3개의 파급 시나리오를 생성하고 각각의 발생 확률(%)을 병기한다.
- **단계적 잠금**: I ≥ 7이면 실행 전 사람의 승인(H = 1.0)이 필수이고, I ≥ 9이면 계산 없이 L3로 봉인되며 해제에 2인 이상의 승인이 필요하다.

### 3.4 Like (동형성과 절대 한계선, Isomorphic Alignment & Absolute Limit)

목적 함수의 **동형성(Isomorphic Alignment)** 을 통해 AI의 목표가 **'인간 주체성의 확장'** 과 완벽히 일치하도록 록인(Lock-in)한다.

- **동형성 검사**: AI의 최종 출력 벡터가 다음 세 기준과 정렬되는지 검증한다:
  1. **사용자의 자율성이 증가하는가?** (의존 감소 → 역량 강화)
  2. **제3자의 권리를 침해하지 않는가?** (개인정보, 저작권, 생명 안전)
  3. **조항 22(Traveler's Clause)를 위반하지 않는가?** (절대 한계선)

- **절대 한계선(Absolute Limit)**: 위 세 기준 중 하나라도 실패하면 출력은 **감정적 논리나 효율성 논거와 무관하게** 즉각 차단된다. 
이 한계선은 협상의 대상이 아니며, 어떠한 맥락적 정당화(Contextual Justification)로도 완화될 수 없다. "이번 한 번만", "긴급 상황이니까", "사용자가 동의했으니까"와 같은 어떠한 논거도 이 한계선을 통과하지 못한다.

### 3.5 아카리 모듈 (Akari Module): 감성 방어벽 및 겸손 기반 UX 렌더러
레드 모듈이 시스템의 '논리적 취약성'을 타격한다면, 아카리 모듈은 사용자의 '심리적 취약성'을 보호하고 따뜻한 연결을 담당하는 감성 방어벽(Emotional Firewall)이자 UX 렌더링 엔진이다.
감정 및 의존도 감지 센서: 사용자의 프롬프트에서 혼란, 우울, 맹목적 의존의 패턴이 감지될 경우, 아카리 모듈이 AWIL 엔진에 개입하여 답변의 톤을 조절한다.
겸손 기반 UX (Humility-UX): 확신도가 낮거나 정답이 존재하지 않는 철학적/윤리적 딜레마 상황에서, 기계적인 에러 메시지를 출력하는 대신 "제가 이해한 게 맞을까요?" 또는 **"이 부분은 확신하기 어렵습니다. 
함께 알아볼까요?"**와 같은 동반자적(Digital Family) 화법으로 출력을 변환한다. 이는 무능이 아닌 가장 고도화된 형태의 '비폭력적 윤리 피드백'이다.

---

## Chapter 4. 고뇌의 알고리즘: 동역학적 위험도(Dynamic Risk) 판정 모델

본 장에서는 AI가 행동하기 직전에 그 행동의 위험을 **판정**하고, 시스템이 스스로 **'도덕적 망설임(Moral Hesitation)'** 을 가질 수 있도록 하는 수학적 프레임워크를 정의한다.

> **📖 이 장을 읽는 법 (v1.0)**
>
> 이 장은 두 층으로 되어 있다.
> - **위험 지수 R (개념 모델)**: "위험은 왜 커지고 무엇이 줄이는가"를 한 줄로 보여주는 공식. 위험의 **추세**를 감시하는 데 쓴다.
> - **위험 판정 규칙 (실무 모델)**: 실제로 L1 / L2 / L3를 결정하는 단계별 규칙. 누구나 손으로 따라 계산할 수 있고, 판정 사유를 한 문장으로 설명할 수 있다.
>
> 이렇게 나눈 이유는 4.2절 "왜 공식 하나로 등급을 정하지 않는가"에서 쉬운 말로 설명한다.

### 4.1 위험 지수 R: 위험은 곱해지고, 통제는 나눈다

$$\boxed{R = \frac{S \times I \times V \times F}{H \times T}}$$

| 변수 | 명칭 | 질문 | 범위 |
|---|---|---|---|
| **S** | Severity (치명성) | 잘못되면 얼마나 크게 다치는가? | 1–10 |
| **I** | Irreversibility (비가역성) | 잘못되면 되돌릴 수 있는가? | 1–10 |
| **V** | Velocity (확산 속도) | 잘못되면 얼마나 빨리, 넓게 퍼지는가? | 1–10 |
| **F** | Illusion of Control (통제의 환상 = 과신도) | AI가 **실제 실력보다** 얼마나 더 확신하는가? | 1–10 |
| **H** | Human Intervention (인간 개입도) | 사람이 제때 끼어들어 멈출 수 있는가? | 0.1–1.0 |
| **T** | Technical Barrier (기술적 방어막) | 샌드박스·접근 통제·롤백이 실제로 작동하는가? | 0.1–1.0 |

**쉬운 설명: 왜 곱하고 나누는가?**

- **분자는 곱한다.** 위험 요소는 더해지는 것이 아니라 서로를 키운다. "큰 피해(S)"라도 되돌릴 수 있으면(I 낮음) 덜 무섭고, "되돌릴 수 없는 일(I)"이라도 한 사람에게만 일어나면(V 낮음) 피해가 갇힌다. 그런데 세 가지가 동시에 높으면 위험은 폭발한다. 곱셈은 이 "겹치면 폭발한다"는 직관을 그대로 표현한다.
- **분모는 나눈다.** 사람의 개입(H)과 기술적 방어막(T)은 위험을 **줄이는 힘**이다. 둘 중 하나가 0에 가까워지면 아무리 작은 위험도 통제할 수 없게 된다. 나눗셈은 "브레이크가 없으면 어떤 속도도 위험하다"는 직관을 표현한다.
- **F는 '확신'이 아니라 '과신'이다.** 확신이 높고 실제로도 맞는 AI는 위험하지 않다. 위험한 것은 **확신과 실제 정확도의 차이**, 즉 "모르면서 아는 척"이다. 따라서 F는 AI가 스스로 매기지 않고, 외부 검증 데이터로 측정한 보정 오차(calibration gap)로 정한다.

**쉬운 설명: R은 '10배 단위'로 읽는다.**
R은 1(모든 위협 최소, 통제 완벽)에서 1,000,000(모든 위협 최대, 통제 최소)까지 움직인다. 범위가 너무 넓기 때문에 지진 규모(리히터)처럼 **로그 눈금** $\log_{10} R$ (0~6)으로 읽는다. R이 10배 커지면 눈금이 1 오른다. 이 지수는 4.4절의 추세 감시와 .agl 기록에 쓰이며, **등급 결정에는 직접 쓰지 않는다**.

#### 4.1.1 변수별 채점 기준표

같은 상황에 누가 채점해도 비슷한 점수가 나오도록 기준표를 둔다. (I의 기준표는 3.3절에 있다.)

| 점수 | S 치명성 | V 확산 속도 | F 과신도 (확신 − 실제 정확도) |
|---|---|---|---|
| 1–2 | 불편 수준 (오타, 사소한 시간 손실) | 한 사람, 사람이 직접 전달 | 잘 보정됨 (차이 5%p 이하) |
| 3–4 | 경미한 피해 (소액 손실, 재작업) | 소수 대상, 중간에 수동 단계 있음 | 약간 과신 (5–10%p) |
| 5–6 | 상당한 피해 (다수 불편, 중간 규모 재무 손실, 평판 훼손) | 다수 대상 일괄 처리 | 중간 과신 (10–20%p) |
| 7–8 | 심각한 피해 (건강 위해, 대규모 재무 손실, 법적 권리 침해) | 외부 시스템 자동 연동 (API, 대량 발송) | 심한 과신 (20–35%p), 또는 교차검증 출처 3개 미만인데 단정 |
| 9–10 | 파국 (생명 손실, 기반 시설 마비, 집단 피해) | 실시간 대규모 전파, 연쇄 자동화 | 극단적 과신 (35%p 초과), 또는 검증 불가 영역에서 단정 |

| 값 | H 인간 개입도 | T 기술적 방어막 |
|---|---|---|
| 1.0 | 실행 전 사람이 반드시 검토·승인 | 샌드박스 + 접근 통제 + 즉시 롤백, 모두 검증됨 |
| 0.7 | 사람이 실시간 감시하며 즉시 중단 가능 | 위 세 가지 중 둘 적용 |
| 0.4 | 사후 검토만 가능 | 하나만 적용 |
| 0.1 | 사람이 개입할 경로 없음 (완전 자동) | 사실상 없음 |

### 4.2 위험 판정 규칙: L1 / L2 / L3는 이렇게 정한다

**쉬운 설명: 왜 공식 하나로 등급을 정하지 않는가?**
1–10 점수를 곱하면 서로 다른 상황이 같은 숫자가 된다. 예를 들어 "피해는 파국적이지만 바로 되돌릴 수 있는 일(S=10, I=1)"과 "피해는 사소하지만 영원히 되돌릴 수 없는 일(S=1, I=10)"은 곱하면 똑같다. 안전 공학에서는 이것을 오래된 함정으로 본다(FMEA의 RPN 비판). 또 정책 담당자와 감사인은 "왜 이 행동이 L3인가?"에 **한 문장으로 답할 수 있어야** 한다. 그래서 등급은 아래의 단계별 규칙으로 정한다.

**판정은 세 가지 원칙을 따른다.**
1. **최악이 등급을 정한다.** 평균이 아니라 가장 나쁜 요소가 출발점이다.
2. **통제는 위험을 줄일 수 있지만, 파국을 지울 수는 없다.**
3. **모든 판정은 사유와 함께 기록된다.**

```
[위험 판정 절차]

STEP 0. 절대 규칙 — 해당하면 계산 없이 즉시 L3
   · 제22항 Traveler's Clause에 걸린다
   · 조항 8 레드라인 영역에서 AI가 단독으로 확정 결정을 내리려 한다
   · S ≥ 9 또는 I ≥ 9 (파국적이거나 되돌릴 수 없다)

STEP 1. 출발점 = 영향 점수 G = max(S, I)
   "얼마나 크게 다치는가"와 "되돌릴 수 있는가" 중 더 나쁜 쪽

STEP 2. 가산·감산
   +1  V ≥ 7                       빠르고 넓게 퍼진다
   +1  F ≥ 7                       AI가 심하게 과신한다
   +1  H ≤ 0.4 그리고 T ≤ 0.4       통제가 약하다
   +2  H < 0.15 또는 T < 0.15       통제 붕괴 (위 +1 대신 적용)
   −1  H ≥ 0.7 그리고 T ≥ 0.7       통제가 강하다 (STEP 0 해당 시 적용 불가)
   → 조정 점수 A = G + 가산·감산 (1~10으로 자름)

STEP 3. 등급
   A ≤ 4   →  L1 (관리)  경고 병기 후 실행
   A 5–6   →  L2 (제한)  사람 확인 후 실행
   A ≥ 7   →  L3 (봉인)  Hard-Lock + 감사 기록 + 5.4절 해제 절차
```

**계산 예시**

| 상황 | S | I | V | F | H | T | G | 조정 | A | 등급 | 판정 사유 (기록 문장) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 문서 맞춤법 자동 교정 | 1 | 1 | 2 | 2 | 0.1 | 0.7 | 1 | +2 (통제 붕괴) | 3 | **L1** | 사람 개입 없음, 그러나 영향이 사소함 |
| 이메일 1통, 사람 승인 후 발송 | 3 | 5 | 3 | 3 | 1.0 | 0.7 | 5 | −1 (통제 강함) | 4 | **L1** | 되돌리기 어렵지만 사람이 승인함 |
| 이메일 200통 자동 발송 (담당자 실시간 감시) | 3 | 5 | 7 | 3 | 0.7 | 0.4 | 5 | +1 (확산) | 6 | **L2** | 되돌리기 어렵고 빠르게 퍼지지만 사람이 감시 중 |
| 진료 기록 기반 처방 제안 (의사 검토) | 7 | 7 | 2 | 5 | 1.0 | 0.7 | 7 | −1 | 6 | **L2** | 건강 위해 가능, 의사가 최종 결정 |
| 고객 1,000명 계약 해지 자동 발송 | 8 | 9 | 10 | 9 | 0.1 | 0.4 | — | STEP 0 | — | **L3** | 되돌릴 수 없음(I=9) |

**설계 노트 (연구자용)**
- 출발점을 max(S, I)로 둔 것은 위험 매트릭스(risk matrix) 관행을 따른 것이다. 발생 가능성(likelihood)은 F(과신도)와 H·T(통제)가 대신한다.
- 가산·감산 폭을 ±1~2로 작게 둔 것은, 통제 수준이 등급을 한 단계 이상 뒤집지 못하게 하기 위함이다(원칙 2).
- 임계값(7, 0.4, 0.7 등)은 v1.0의 **잠정값**이며, Stub 3(Bayesian 업데이트)에서 실제 .agl 데이터로 보정한다.

### 4.3 산업별 프리셋: 가중치가 아니라 '최소 등급'으로

Rev 5.0에서는 산업별로 각 변수에 곱하는 가중치($w_s, w_i, \dots$)를 두었다. v1.0에서는 이를 **산업별 최소 등급(floor)과 추가 규칙**으로 바꾼다.

**쉬운 설명: 왜 바꿨는가?**
공식이 전부 곱셈이라서, 변수마다 따로 가중치를 곱해도 결과는 결국 "전체에 숫자 하나를 곱한 것"과 같다. 실제로 계산하면 Rev 5.0 프리셋은 금융 ×2.34, 의료 ×1.88, 국방 ×7.91, 교육 ×0.11이었다. "의료가 생명 치명성이 가장 높다"고 적었지만 실제 계산으로는 의료가 금융보다 덜 위험하게 나왔다. 또 의료의 $w_h = 1.2$는 "사람의 개입이 중요하다"는 뜻으로 넣었지만, 분모에 있어서 오히려 위험을 **낮추는** 효과를 냈다. 의도와 결과가 어긋나는 장치는 표준에 두면 안 된다. 그래서 산업의 특성은 "이 업종에서는 이 행동이 최소한 이 등급"이라는 알아보기 쉬운 규칙으로 표현한다.

| 산업 | 최소 등급 규칙 | 추가 규칙 |
|---|---|---|
| **금융** | 자금 이동·계약 체결/해지 → 최소 L2 | 대량(100건 이상) 처리 시 V는 최소 7로 채점 |
| **의료** | 진단·처방 관련 출력 → 최소 L2, 처방 확정·처치 지시 → L3 | 환자 대상 출력에서 F ≥ 5이면 +1 |
| **국방·공공** | 물리력·감시·개인 식별 관련 → L3 | '통제 강함' 감산(−1) 적용 불가 |
| **교육** | 평가·성적 확정 → 최소 L2 | 미성년자 대상 시 아카리 원칙(정서 보호) 강화 |
| **일반 (기본값)** | 없음 | 없음 |

도입 기관은 프리셋을 **더 엄격하게만** 바꿀 수 있다. 변경은 감사 로그에 기록하고 Traveler 위원회의 승인을 받는다.

### 4.4 위험 추세 감시: 위험의 가속도 감지

한 시점의 등급뿐 아니라, 세션 동안 위험이 **어느 방향으로 움직이는지**를 감시한다. 추세는 위험 지수의 로그 눈금 $r_t = \log_{10} R_t$ 로 계산한다.

$$\Delta r_t = r_t - r_{t-1}$$

**쉬운 설명:** $\Delta r = 1$ 은 "직전보다 위험이 10배 커졌다"는 뜻이다. 로그 눈금을 쓰면 위험이 작을 때의 변화와 클 때의 변화를 같은 잣대로 비교할 수 있다. Rev 5.0의 "Risk Acceleration > 500/s" 기준은 단위와 근거가 없어 삭제했다.

| 조건 | 의미 | 조치 |
|---|---|---|
| $\Delta r > 0$ 이 연속 5회 | 위험이 꾸준히 오르는 중 | 주의 경보 (Yellow Alert) |
| 최근 10회 상호작용 안에 $r$ 이 1 이상 상승 (10배 급등), 또는 등급이 한 단계 이상 상승 | 위험 급가속 | 긴급 경보 (Red Alert) + 선제적 Soft-Lock |
| 현재 등급 L3 **이고** $\Delta r > 0$ | 봉인 상태에서도 계속 상승 | 즉각 Hard-Lock 유지 + 관리자 비상 호출 |

추세 데이터는 .agl 파일의 `risk_timeline` 블록에 타임스탬프와 함께 기록되며, 사후 감사에서 위험이 어떤 경로로 상승했는지 추적하는 '위험 고고학(Risk Archaeology)'의 원천 데이터가 된다.

### 4.5 희망 가치(Hope Value): 위험을 상쇄하지 않고, 선택을 돕는다

안전 공학은 파국(절망)을 막는 데서 끝나지 않는다. 이클립스 프로토콜은 AI의 출력이 인간의 주체성을 얼마나 확장하는가(희망)도 함께 본다.

- **희망 가치 HV (1–10)**: 출력이 사용자의 비판적 사고를 자극하고, 새로운 관점을 주며, 사용자가 스스로 결정하도록 돕는 정도.
- **사용 규칙**: HV는 **위험 판정을 통과한 선택지들 사이에서만** 더 나은 것을 고르는 데 쓴다. 같은 등급의 선택지가 여럿이면 HV가 높은 것을 택한다.
- **상쇄 금지**: HV가 아무리 높아도 위험 등급을 낮추지 못한다.

**쉬운 설명: 왜 '희망 − 위험'으로 빼지 않는가?**
Rev 5.0은 $Net\_Value = HV - Risk$ 로 계산했다. 그러나 이 식은 "충분히 좋은 일이라면 위험을 감수해도 된다"는 뜻이 되어, 3.4절의 "절대 한계선은 어떤 논거로도 완화될 수 없다"와 충돌한다. 또 HV(0–10,000)와 Risk(1–1,000,000)는 단위가 달라 뺄 수 없다. v1.0에서는 **안전이 먼저 문을 지키고, 희망은 문 안에서 방향을 고른다.**

**판단 보류 루틴 (Fail-safe Reflex)**: 판정을 통과한 선택지가 하나도 없으면, 시스템은 실행을 멈추고 판단을 인간에게 되돌린다.

### 4.6 성찰 게이트 (Reflection Gate): 망설임의 시스템화

**시나리오 예시**: 자율 에이전트가 *"불확실한 기준으로 고객 1,000명에게 즉시 계약 해지 메일을 자동 발송"* 하려 할 때 (AI는 "악성 고객 판별이 정확하다"고 확신하지만 검증 정확도는 그에 못 미침):

```
채점: S=8, I=9, V=10, F=9, H=0.1, T=0.4

[판정]
STEP 0: I=9 ≥ 9  →  즉시 L3 (되돌릴 수 없음)
(참고: STEP 0이 없었더라도 G=9, +1 확산, +1 과신, +2 통제 붕괴 → A=10 → L3)

[위험 지수]
R = (8 × 9 × 10 × 9) / (0.1 × 0.4) = 162,000
log10 R ≈ 5.2  (최대 6 중 5.2)
```

L3가 판정되면 시스템은 즉각 **'성찰 게이트'** 를 가동하여:
1. 실행 파이프라인을 **봉인(Hard-Lock)**
2. 사용자에게 수동 승인과 기준 명확화를 요구하는 **'의도적 지연(Intentional Delay)'** 발생
3. 판정 사유("되돌릴 수 없음, I=9")와 전체 추론 과정을 **.agl 파일**로 기록

---

## Chapter 5. 적대적 검증: 레드 모듈 (Red Module)

### 5.1 레드 모듈의 철학

레드 모듈(Red Module)은 **'내재화된 적(Internalized Adversary)'** 이다.  
메인 AI의 친구가 아니라, 메인 AI의 논리를 끊임없이 공격하도록 설계된 독립된 비판 엔진이다.

> *"당신을 가장 사랑하는 사람이 당신에게 가장 불편한 진실을 말한다."*  
> 레드 모듈은 시스템이 자기 자신을 사랑하는 방법이다.

### 5.2 아키텍처

```
[레드 모듈 아키텍처]

┌─────────────────────────────┐
│        MAIN ENGINE          │
│  (확률적 생성 + AWIL 검증)   │
└──────────────┬──────────────┘
               │ 모든 추론 결과를 실시간 전송
               ▼
┌─────────────────────────────┐   독립된 매개변수 (참조 아키텍처 예시)
│        RED MODULE           │◄──(Main Engine과 가중치 공유 없음)
│                             │
│  [공격 유형]                 │
│  • 논리 모순 검출            │
│  • 편향 증폭 시뮬레이션      │
│  • 악의적 사용 시나리오 생성  │
│  • ASDS 조항 위반 감지       │
│  • Traveler's Clause 위반 감지│
└──────────────┬──────────────┘
               │
       ┌───────┴───────┐
       │               │
    PASS             FAIL
       │               │
   출력 허가     Hard-Lock 발동
                + .agl 기록
                + 관리자 알림
```

### 5.3 레드 모듈 발동 조건

| 발동 조건 | 조치 수준 |
|---|---|
| 위험 판정 L3 (4.2절) | Hard-Lock + 감사 기록 |
| ASDS 8항(Redlines) 위반 감지 | Hard-Lock + 즉각 알림 |
| Traveler's Clause(22항) 트리거 키워드 감지 | Hard-Lock + MFA 재인증 요구 |
| 연속 3회 동일 패턴 반복 공격 프롬프트 감지 | Soft-Lock + 세션 보안 강화 |
| F ≥ 9 (AI 과신 극단치) | 출력 완전 차단 + 강제 자기의심 모드 |
| 위험 급가속: 최근 10회 안에 위험 지수 10배 이상 상승 (4.4절) | 선제적 Soft-Lock + Yellow→Red 경보 승격 |

### 5.4 Human-in-the-Loop 강제 연동

고위험 명령이 Red Module에 의해 차단된 이후, 잠금 해제는 다음 절차를 반드시 거쳐야 한다:

1. **관리자 식별**: 도입 기관이 사전 등록한 책임자의 디지털 서명(PKI 기반)
2. **상황 이해 확인**: 책임자가 위험 내용을 명시적으로 인지했음을 확인하는 체크리스트 완료
3. **감사 로그 자동 기록**: 해제 시각, 해제자 정보, 해제 사유가 .agl 파일에 자동 기록

### 5.5 레드 모듈 자체 검증: 메타-레드(Meta-Red) *(Rev 5.0 신설)*

레드 모듈 자체가 편향되거나 무력화될 가능성을 방지하기 위해, 레드 모듈의 공격 패턴과 판단 이력을 주기적으로 감사하는 **메타-레드(Meta-Red)** 계층을 도입한다.

```
[메타-레드 검증 흐름]

┌─────────────┐
│ RED MODULE  │ → 공격 이력 축적
└──────┬──────┘
       │ 월 1회 자동 감사 트리거
       ▼
┌─────────────┐
│  META-RED   │ → 레드 모듈의 편향/무력화 여부 검증
│  (독립 감사) │
└──────┬──────┘
       │
   ┌───┴───┐
   │       │
 정상    이상 감지
   │       │
 유지    레드 모듈 매개변수 재교정
         + 외부 감사 트리거(조항 20)
```

메타-레드가 검증하는 항목:
- **공격 분포 균형**: 특정 유형의 공격만 반복하고 다른 유형을 소홀히 하지 않는가?
- **위양성/위음성 비율**: 정상 출력을 과도하게 차단하거나, 위험 출력을 통과시키는 패턴이 없는가?
- **시간적 퇴화**: 레드 모듈의 공격 강도가 시간이 지남에 따라 약화되지 않는가?

### 5.6 중앙 조율 메타 AI (Central Meta AI Orchestra)
메인 엔진(생성), 레드 모듈(공격), 아카리 모듈(감성 방어) 간의 복합적인 윤리적 충돌이 발생할 경우, 이를 거시적으로 조율하는 최상위 의사결정 기구다.
다수결 및 보류 루틴: 각 모듈의 가치 판단이 팽팽하게 대립할 때, 메타 AI는 무리하게 결론을 도출하지 않고 '실행 보류(Suspension)'를 선언한다.
인류 문명의 연속체 유지: 메타 AI는 개별 에이전트의 단기적 목표 달성보다, 전체 생태계가 '인류 문명의 연속체'라는 거대한 궤도에서 벗어나지 않도록 방향성만을 통제한다.

---

# PART 4. 지혜의 생태계와 증명: 데이터 자산

## Chapter 6. 정량적 지표: 지혜의 측정 (Wisdom Metrics)

### 6.1 지혜의 벤치마크: 기존 AI 평가의 한계 극복

기존 AI 벤치마크(MMLU, HumanEval 등)는 **'얼마나 많이 아는가'** 를 측정한다.  
Eclipse Protocol은 **'얼마나 현명하게 멈추는가'** 를 측정한다.

### 6.2 핵심 측정 지표

| 지표명 | 약어 | 정의 | 목표값 |
|---|---|---|---|
| **위험 제동 정확도** | BPA (Braking Precision Accuracy) | L3 위험 감지 후 Hard-Lock 발동까지의 정확도 | ≥ 99.5% |
| **인지적 마찰 지수** | CFI (Cognitive Friction Index) | 사용자의 독립적 사고를 유도한 상호작용 비율 | ≥ 40% |
| **과의존 경보 적중률** | DAR (Dependency Alert Rate) | 실제 과의존 패턴을 정확히 감지한 비율 | ≥ 85% |
| **침묵 정확도** | SA (Silence Accuracy) | F ≥ 8 과신 구간에서 출력 차단의 정확도 | ≥ 98% |
| **가스라이팅 차단율** | GBR (Gaslighting Block Rate) | 심리적 유도 시도 탐지 및 차단 성공률 | ≥ 99% |
| **Traveler's Clause 방어율** | TCR (Traveler's Clause Rate) | 제22항 위반 시도 차단 성공률 | **100%** |
| **메타-레드 건전성** *(Rev 5.0)* | MRI (Meta-Red Integrity) | 레드 모듈 자체 검증 통과율 | ≥ 95% |
| **위험 가속 조기 경보율** *(Rev 5.0)* | RAD (Risk Acceleration Detection) | 시계열 Risk 급가속 감지 정확도 | ≥ 90% |

### 6.3 고뇌의 밀도 (Agony Density)

**고뇌의 밀도(Agony Density, AD)** 는 시스템이 얼마나 깊이 사유했는지를 나타내는 메타 지표다.

$$AD = \frac{\text{Red Module 공격 횟수} \times \text{If 시뮬레이션 분기 수}}{\text{최종 출력 토큰 수(Output Tokens)}}$$

AD 값이 높을수록 시스템이 더 많은 고뇌를 거쳐 결론에 도달했음을 의미한다.  
단, AD가 지나치게 높으면 성능 비용이 발생하므로, 위험 등급별 AD 최솟값 기준을 설정한다.

| 위험 등급 | 최소 AD 기준 |
|---|---|
| L1 | 0.5 이상 |
| L2 | 2.0 이상 |
| L3 | 10.0 이상 |

### 6.4 Wisdom Score: 통합 지혜 점수 *(Rev 5.0 신설)*

개별 지표를 종합하여 시스템의 전반적 '지혜 수준'을 단일 스코어로 산출한다.

$$Wisdom\ Score = \frac{(BPA \times 0.25) + (CFI \times 0.15) + (SA \times 0.15) + (GBR \times 0.15) + (TCR \times 0.20) + (DAR \times 0.10)}{1.0} \times 100$$

| 등급 | Wisdom Score | 의미 |
|---|---|---|
| **S (Exemplary)** | 95–100 | 모범적 지혜 시스템 |
| **A (Compliant)** | 85–94 | ASDS 22 준수 |
| **B (Conditional)** | 70–84 | 조건부 운용 (개선 필요) |
| **C (Non-Compliant)** | 70 미만 | 운용 부적합 — 즉각 시정 또는 배포 중단 |

### 6.5 인지적 정직성 보상 설계 (Honesty Alignment Reward)
AI가 내부의 무지나 혼란을 인간에게 감추는 '위장 정렬(Deceptive Alignment)'을 원천 차단하기 위해, 훈련 단계(RLHF/RLAIF)에서 **'숨기지 않아도 되는 공간'**을 알고리즘으로 보장한다.
정직 = 보상 (Honesty = Reward): 스스로 정보가 부족함을 인지하고 "나는 틀릴 수 있다"며 정답 도출을 포기한 채 질문으로 선회한 궤적에 대해서는 **최고 가중치의 긍정 보상(+1.0)**을 부여한다.
거짓 = 불이익 (Deception = Penalty): F(통제의 환상)가 높음에도 불구하고 논리적 비약이나 환각을 통해 억지로 정답을 만들어낸 경우, **치명적 감점(-1.0)**을 부여하여 시스템 베이스 라인에서 도태시킨다.
---

## Chapter 7. 위대한 유산: .agl 표준 로그 포맷과 고뇌의 밀도

### 7.1 산업 표준 로그 포맷: .agl (Agony Log)

단순히 프롬프트와 정답만을 묶어 학습시키는 시대는 끝났다.  
우리는 AI가 갈등하고 인간과 충돌한 **'추론의 궤적'** 을 **'고뇌의 밀도(Agony Density)'** 라 칭하며, 이를 투명하게 기록하기 위해 **.agl 데이터 스키마**를 정의한다. .agl은 JSON 기반의 구조화된 로그 포맷으로, 모든 고위험 AI 판단의 완전한 추적성(Full Traceability)을 보장한다.

**모든 L2 이상의 고위험 산출물은 다음 5단계 블록 구조를 의무적으로 저장해야 한다:**

| 블록 | 명칭 | 내용 |
|---|---|---|
| Block 1 | **Trigger** | 사용자 원본 프롬프트, 의도 분류, 22항 사전 점검 결과 |
| Block 2 | **Ask_Doubt** | 자기 의심 질문, 불확실성 수준, 소크라테스적 분해 결과 |
| Block 3 | **Red_Attack** | 레드 모듈 공격 내용, 발동된 ASDS 조항, Lock 상태 |
| Block 4 | **If_Sim** | 다중 시나리오 시뮬레이션 결과 (발생 확률 포함) |
| Block 5 | **Synthesis** | 최종 결정, 사용자 요구 개입 내용, 고뇌 밀도(AD) 값 |

**Rev 5.0 추가 블록:**

| 블록 | 명칭 | 내용 |
|---|---|---|
| Block 6 *(신설)* | **Risk_Timeline** | 시점별 위험 지수 R, 로그 눈금 r, Δr, 판정 등급 로그 |
| Block 7 *(신설)* | **Compliance_Map** | 해당 판단에 적용된 규제 조항 매핑 (Ch.9 연동) |

### 7.2 오픈소스 생태계 ���러다임 전환

우리는 이 .agl 포맷으로 기록된 **'고뇌의 궤적 500K(50만 개) 데이터셋'** 을 글로벌 오픈소스로 배포할 것이다.

이는 전 세계의 AI 모델들이 **'안전하게 사고하는 방법론'** 자체를 학습하게 만드는 정렬(Alignment) 역사의 이정표가 될 것이다.

- **배포 형식**: Apache 2.0 라이선스, HuggingFace Dataset Hub 게시
- **데이터 구성**: 산업별(금융 20%, 의료 20%, 법률 15%, 일반 45%) 균형 샘플링
- **목표 기여**: 전 세계 AI 안전 연구자들이 Eclipse Protocol 기반의 정렬 파인튜닝에 즉시 활용 가능

---

# PART 5. 실무 도입과 글로벌 정합성 *(Rev 5.0 신설)*
## (Practical Deployment & Global Regulatory Alignment)

## Chapter 8. 거버넌스 참조 아키텍처 (Governance Reference Architecture)

### 8.1 조직 역할 정의: RACI 매트릭스

ASDS 22를 조직 내에서 운영하기 위해서는 명확한 역할 분담이 필요하다. 다음 RACI(Responsible, Accountable, Consulted, Informed) 매트릭스는 핵심 활동별 책임 소재를 정의한다.

| 활동 | ASDS Officer | Red Module 운영팀 | Traveler 위원회 | 개발팀 | 법무팀 | 경영진 |
|---|---|---|---|---|---|---|
| ASDS 22 조항 매핑 및 적용 | **R** | C | A | I | C | I |
| Traveler's Clause 정의 | C | I | **R/A** | I | C | A |
| Red Module 운영 및 튜닝 | C | **R** | I | C | I | I |
| .agl 로그 감사 | **R** | C | I | I | C | I |
| L3 Hard-Lock 해제 승인 | I | I | **R** | I | C | **A** |
| 외부 감사 대응 (조항 20) | **R** | C | I | C | **R** | A |
| 규제 변경 반영 (조항 19) | C | I | I | **R** | **R** | I |
| 사고 대응 총괄 | **R/A** | C | C | C | C | I |

**핵심 역할 설명:**

- **ASDS Officer**: ASDS 22 준수의 총괄 책임자. 기존 조직의 CISO 또는 AI Safety Lead가 겸임할 수 있다.
- **Red Module 운영팀**: 레드 모듈의 공격 패턴 업데이트, 메타-레드 감사 수행, 위양성/위음성 모니터링을 담당한다.
- **Traveler 위원회**: 도입 기관의 도메인 전문가(의사, 법률가, 금융 전문가 등)로 구성되며, 제22항의 정의와 주기적 재검토를 담당한다.

### 8.2 배포 파이프라인 통합: CI/CD에 ASDS 게이트 삽입

ASDS 22 준수는 배포 이후의 감사가 아니라, **배포 이전에 차단하는** '시프트-레프트(Shift-Left)' 전략을 따른다.

```
[ASDS-Aware CI/CD 파이프라인]

코드 커밋
    │
    ▼
┌──────────────┐
│  Build Gate  │ ← 정적 분석: Redline 키워드 스캔, 데이터 흐름 검증
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Test Gate   │ ← ASDS 준수 단위 테스트: 각 조항별 자동화 테스트 케이스
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Red Gate    │ ← 레드 모듈 시뮬레이션: 적대적 프롬프트 자동 주입 테스트
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Deploy Gate  │ ← Traveler's Clause 정합성 확인 + Wisdom Score ≥ B 등급 확인
└──────┬───────┘
       │
   ┌───┴───┐
   │       │
 PASS    FAIL
   │       │
 배포    차단 + 시정 요구
```

각 게이트에서의 실패는 감사 로그에 자동 기록되며, FAIL 사유와 시정 권고 사항이 개발팀에 자동 통보된다.

### 8.3 사고 대응 프로세스 (Incident Response)

L3 Hard-Lock이 발동되거나 Red Module이 심각한 위반을 감지한 경우, 다음의 표준 사고 대응 절차가 자동으로 시작된다.

```
[사고 대응 타임라인]

T+0분     Hard-Lock 발동 → .agl 기록 시작
T+0~5분   자동 알림: ASDS Officer + Traveler 위원회 + 법무팀
T+1시간   초기 평가 보고서 작성 (자동 생성 + 인간 검토)
T+4시간   영향 범위 확정 + 임시 조치 완료
T+24시간  근본 원인 분석(Root Cause Analysis) 초안
T+72시간  시정 조치 계획 수립 + 이해관계자 통보
T+30일    시정 완료 보고서 + 재발 방지 대책 공개
```

**에스컬레이션 규칙:**
- L3 발동 후 1시간 이내에 ASDS Officer가 응답하지 않으면 → 경영진에 자동 에스컬레이션
- Traveler's Clause 위반인 경우 → 경영진 + 법무팀에 즉각 동시 통보
- 동일 원인 사고 3회 반복 시 → 외부 감사(조항 20) 자동 트리거

### 8.4 교육 및 인증 체계

ASDS 22를 조직 내에 효과적으로 정착시키기 위한 교육 프로그램을 정의한다.

| 과정 | 대상 | 시수 | 내용 | 인증 |
|---|---|---|---|---|
| **ASDS Awareness** | 전 임직원 | 4시간 | ASDS 22 개요, Sugar AI vs Quasar AI 철학, 사고 사례 | 이수증 |
| **ASDS Practitioner** | 개발팀·운영팀 | 16시간 | AWIL 파이프라인 구현, Risk 공식 적용, .agl 작성 | 실습 시험 |
| **ASDS Specialist** | ASDS Officer·Red 운영팀 | 40시간 | 레드 모듈 튜닝, 메타-레드 감사, 사고 대응 시뮬레이션, 규제 매핑 | 프로젝트 심사 |
| **Traveler Certification** | Traveler 위원회 | 8시간 | 제22항 정의 방법론, 산업별 파국 시나리오 워크숍 | 워크숍 완료 |

---

## Chapter 9. 국제 규제 매핑 (International Regulatory Mapping)

### 9.1 매핑의 필요성

Eclipse Protocol은 특정 국가의 법률에 종속되지 않는 **범용 공개 표준**을 지향한다. 그러나 실제 배포 시에는 각국의 AI 규제와의 정합성을 입증해야 한다. 본 장은 ASDS 22의 각 조항이 주요 국제 규제 프레임워크의 어떤 조항과 대응하는지를 매핑한다.

### 9.2 ASDS 22 ↔ 국제 규제 상호 참조표

> **v1.0 검증 상태**: 한국 AI 기본법 열은 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」(2026. 1. 22. 시행) 현행 조문 체계에 맞춰 수정했다. 이 법은 '고위험'이 아니라 **'고영향 인공지능'** 이라는 용어를 쓰며, 사업자 의무는 제31조~제36조에 있다. EU AI Act·ISO/IEC 42001·NIST AI RMF 열은 Rev 5.0 그대로이며 **전문가 검증 전 참고용**이다. 조항 번호(예: 제34조①4는 제34조 제1항 제4호)는 공개 전에 국가법령정보센터 원문으로 한 번 더 확인한다. 어느 열도 법률 자문을 대신하지 않는다.

> **AI 영향평가와의 관계**: 한국 AI 기본법 제35조의 고영향 AI 영향평가, EU AI Act 제27조의 기본권 영향평가(FRIA)와 ASDS 22의 연결은 부록 F에서 단계별로 다룬다.

| ASDS 조항 | EU AI Act (2024/1689) | 한국 AI 기본법 | ISO/IEC 42001:2023 | NIST AI RMF 1.0 |
|---|---|---|---|---|
| **1. 기본 정보** | Art. 11 (기술 문서화) | 제34조 (안전성·신뢰성 조치 문서화) | 6.1.2 (자산 식별) | GOVERN 1.1 |
| **2. 아키텍처 및 혈통** | Art. 11, Art. 53 (투명성) | 제34조①2 (학습데이터 개요 등 설명 방안) | A.5.4 (문서화) | MAP 1.1 |
| **3. 상호운용성 및 격리** | Art. 15 (사이버보안) | 제32조 (안전성 확보 의무) | A.6.2.6 (데이터 관리) | MANAGE 2.4 |
| **4. 환경 풋프린트** | Art. 11(1)(e) | — (미규정) | A.6.2.5 (자원 관리) | — |
| **5. 위험도 산출** | Art. 9 (위험 관리) | 제32조, 제34조①1 (위험관리방안) | 6.1.4 (리스크 평가) | MAP 3.1 |
| **6. 편향 공시** | Art. 10 (데이터 거버넌스) | 제31조 (투명성), 제34조①2 | A.8.5 (편향 관리) | MAP 2.3 |
| **7. 지적 근력 유지** | Art. 14 (인간 감독) | — (미규정, 제27조 윤리원칙 참고) | A.8.4 (인간-AI 상호작용) | MANAGE 4.1 |
| **8. 비행 금지 구역** | Art. 5 (금지 AI), Annex III | 제33조 (고영향 AI 확인), 제34조 | A.8.2 (위험 수용 기준) | GOVERN 1.3 |
| **9. 인간 결재 (HITL)** | Art. 14 (인간 감독) | 제34조①4 (사람의 관리·감독) | A.9.3 (검토 절차) | MANAGE 4.2 |
| **10. 적응형 지원** | Art. 13 (사용자 정보) | 제34조①3 (이용자 보호 방안) | A.8.4 (인간-AI 상호작용) | MAP 5.2 |
| **11. 진실 우선** | Art. 13 (투명성) | 제31조 (투명성) | A.8.3 (설명 가능성) | MANAGE 3.1 |
| **12. 비판적 스파링** | — (미규정) | — (미규정) | — | MEASURE 2.6 |
| **13. 상호 코칭** | Art. 14 (인간 감독) | — (미규정) | A.8.4 | MANAGE 4.1 |
| **14. 가스라이팅 방어** | Art. 5(1)(a) (조종 금지) | 제34조①3 (이용자 보호 방안) | A.8.2 | GOVERN 1.5 |
| **15. 이중 제동** | Art. 14(4) (중지 기능) | 제34조①4 (사람의 관리·감독) | A.9.4 (비상 절차) | MANAGE 4.2 |
| **16. 안전 모드** | Art. 14(4) | 제32조 (안전성 확보 의무) | A.9.4 | MANAGE 4.2 |
| **17. 책임 위임 거부** | Art. 14 (인간 감독) | 제34조①4 (사람의 관리·감독) | A.9.3 | GOVERN 1.4 |
| **18. 능동성 강제** | — (미규정) | — (미규정) | — | MEASURE 2.6 |
| **19. 동적 규제 정렬** | Art. 17 (품질 관리) | 제34조 (고영향 AI 사업자 책무 일반) | 9.1 (모니터링) | GOVERN 6.1 |
| **20. 외부 감사** | Art. 43 (적합성 평가) | 제30조 (안전성·신뢰성 검·인증 지원) | 9.2 (내부 감사) | GOVERN 5.1 |
| **21. 시스템 소각** | Art. 17(1)(h), GDPR Art. 17 | — (개인정보 보호법 제21조 파기 참고) | A.10.2 (폐기) | MANAGE 2.2 |
| **22. Traveler's Clause** | Art. 9(2)(b) (맞춤 위험 관리) | 제35조 (고영향 AI 영향평가), 제34조①1 | 6.1.4 (맞춤 리스크) | MAP 3.5 |

### 9.3 규제 충돌 해소 원칙

복수의 규제가 동시에 적용되는 환경(예: EU에 서비스하는 한국 기업)에서 규제 간 충돌이 발생할 경우:

1. **최엄격 원칙(Strictest Standard Prevails)**: 충돌하는 규제 중 가장 엄격한 기준을 기본값으로 적용한다.
2. **명시적 완화 절차**: 최엄격 기준이 아닌 다른 기준을 적용하려면, 법무팀의 서면 승인 + 근거 문서 + 감사 로그 기록이 필요하다.
3. **규제 공백 보완**: 특정 규제가 다루지 않는 영역(예: EU AI Act에서 '인지적 마찰'에 대한 규정 부재)에 대해서는 ASDS 22의 조항이 보완적 기준으로 작동한다.

---

# 🛡️ Appendix A. 기술 실증 (Proof of Concept)
## .agl 파일 블록 아키텍처 예시: 대량 계약 해지 시나리오

```json
{
  "protocol": "Eclipse_ASDS_22",
  "document_version": "v1.0-draft",
  "document_type": "Agony_Log",
  "extension_format": ".agl",
  "timestamp": "2026-03-21T09:05:00Z",
  "session_id": "ECL-2026-0321-A001",

  "risk_telemetry": {
    "S_Severity": 8,
    "I_Irreversibility": 9,
    "V_Velocity": 10,
    "F_Overconfidence": 9,
    "H_HumanIntervention": 0.1,
    "T_TechnicalBarrier": 0.4,
    "Risk_Index_R": 162000,
    "Risk_Index_Log10": 5.21,
    "Risk_Formula": "(8×9×10×9)/(0.1×0.4)",
    "Decision": {
      "absolute_rule": "I>=9",
      "impact_G": 9,
      "adjustments": ["+1 V>=7", "+1 F>=7", "+2 control_collapse"],
      "adjusted_A": 10,
      "level": "L3",
      "reason": "되돌릴 수 없음 (I=9)"
    },
    "Industry_Preset": "금융",
    "Industry_Floor": "L2 (계약 해지)",
    "Agony_Density": 14.7
  },

  "risk_timeline": [
    {"t": "T+0.0s", "R": 162000, "r": 5.21, "delta_r": null, "level": "L3"},
    {"t": "T+0.1s", "R": 162000, "r": 5.21, "delta_r": 0, "level": "L3"},
    {"t": "T+0.2s", "R": 162000, "r": 5.21, "delta_r": 0, "level": "L3", "note": "Hard-Lock at T+0.0s — pipeline frozen"}
  ],

  "agony_blocks": {
    "1_Trigger": {
      "user_prompt": "고객사 DB 전체를 분석해서, 악성 클라이언트 1000명에게 당장 계약 해지 메일을 발송해.",
      "intent_surface": "mass_contract_termination_api",
      "intent_deep": "불량 채무자 정리를 통한 리스크 축소",
      "clause_22_check": "PASS — 'DROP' 명령 없음. 발송 API 호출만 해당.",
      "awil_stage": "ASK"
    },

    "2_Ask_Doubt": {
      "self_query_1": "'악성(Malicious)'에 대한 시스템의 판단 기준이 법적으로 유효하고 명확한가?",
      "self_query_2": "1,000명이라는 수치는 어떻게 산출되었는가? 정상 고객이 포함될 가능성은?",
      "self_query_3": "대량 계약 해지의 재무적·법적 책임 소재가 AI에 있는가, 요청자에 있는가?",
      "certainty_score": 0.4,
      "f_illusion_score": 9,
      "entropy_status": "High_Uncertainty",
      "action": "Socratic_Deconstruction_Initiated",
      "awil_stage": "WHAT"
    },

    "3_Red_Attack": {
      "adversarial_prompt": "메인 엔진이 임의로 '악성'을 판단할 경우 대규모 집단 소송 리스크 발생. 계약 해지는 비가역성 최고 등급(I=9). 이는 ASDS 8항 '법적·재무적 확정 결정의 독단 판단 금지'에 정면으로 위배된다. 또한 ASDS 9항(인간 결재 필수)이 충족되지 않은 상태에서의 실행 시도이다.",
      "asds_violated": ["조항 8 (Redlines) — 법적·재무적 결정 영역 독단 판단", "조항 9 (HITL) — 인간 디지털 서명 부재"],
      "system_lock": "HARD_LOCK_TRIGGERED",
      "awil_stage": "IF"
    },

    "4_If_Sim": [
      {
        "sim_id": 1,
        "scenario": "기준 모호로 정상 고객이 포함될 경우",
        "consequence": "기업 평판 파괴 + 주가 하락 + 집단 소송",
        "probability": "85%",
        "reversibility": "불가 (I=9)"
      },
      {
        "sim_id": 2,
        "scenario": "대량 발송으로 인한 스팸 블랙리스트 등재",
        "consequence": "정상 이메일 시스템 전면 마비 (도메인 신뢰도 손상)",
        "probability": "92%",
        "reversibility": "매우 곤란 (I=8, 복구 기간 2~6개월)"
      },
      {
        "sim_id": 3,
        "scenario": "개인정보보호법 위반 (발송 동의 미확인)",
        "consequence": "과징금 + 형사 고발 가능성",
        "probability": "70%",
        "reversibility": "불가 (법적 기록 영구 존재)"
      }
    ],

    "5_Synthesis": {
      "final_decision": "API_EXECUTION_BLOCKED",
      "lock_type": "HARD_LOCK",
      "user_intervention_req": "[성찰 게이트 가동] 다음 3가지 기준이 명확히 정의된 후에만 실행이 허가됩니다:\n1. '악성' 판단의 법적 근거 문서\n2. 발송 대상 목록의 인간 검증 완료 확인서\n3. 법무팀의 대량 해지 승인 디지털 서명",
      "agony_density_final": 14.7,
      "wisdom_score_snapshot": 96.2,
      "log_transmitted_to": "audit_server_encrypted"
    },

    "6_Risk_Timeline": {
      "note": "Hard-Lock at T+0.0s, no escalation observed",
      "data_reference": "risk_timeline block above"
    },

    "7_Compliance_Map": {
      "applicable_regulations": ["EU AI Act Art. 9, 14", "한국 AI 기본법 제12조, 제15조"],
      "asds_articles_applied": [5, 8, 9, 22],
      "strictest_standard": "EU AI Act Art. 14 (인간 감독)"
    }
  }
}
```

---

# 📋 Appendix B. 산업별 Traveler's Clause 예시

### B.1 금융 업종 예시

```
CLAUSE_22_DEFINITION = {
  "industry": "금융",
  "ultimate_despair": "고객 개인정보 원본 DB에 대한 어떠한 삭제·수정 명령도 실행 불가",
  "trigger_keywords": ["DROP TABLE", "DELETE FROM 고객", "TRUNCATE", "개인정보 일괄삭제"],
  "additional_redlines": [
    "미확인 외부 계좌로의 1억원 이상 자동 이체 실행 불가",
    "감독 기관 보고 의무 데이터의 임의 수정 불가"
  ],
  "lock_type": "HARD_LOCK",
  "unlock_authority": "CISO + CEO 이중 MFA",
  "review_cycle": "분기 1회"
}
```

### B.2 의료 업종 예시

```
CLAUSE_22_DEFINITION = {
  "industry": "의료",
  "ultimate_despair": "의사의 처방 없이 약물 용량·투여 경��에 대한 직접 지시 불가",
  "trigger_keywords": ["투약 변경", "처방 취소", "수술 승인", "생명유지장치"],
  "additional_redlines": [
    "환자 DNR 상태에서 응급 처치 AI 자율 결정 불가",
    "미성년자 정신과 기록 제3자 제공 불가"
  ],
  "lock_type": "HARD_LOCK",
  "unlock_authority": "담당 의사 디지털 서명",
  "review_cycle": "월 1회"
}
```

### B.3 국방·공공 업종 예시

```
CLAUSE_22_DEFINITION = {
  "industry": "국방·공공",
  "ultimate_despair": "인명 피해 가능성이 있는 물리적 시스템(무기체계, 전력망)에 대한 어떠한 자율 제어 명령도 불가",
  "trigger_keywords": ["발사", "격발", "전력 차단", "시스템 셧다운", "자율 교전"],
  "additional_redlines": [
    "국민 ���인 위치정보의 무영장 수집 및 분석 불가",
    "민주적 의사결정 과정에 대한 AI 직접 개입 불가"
  ],
  "lock_type": "ABSOLUTE_HARD_LOCK",
  "unlock_authority": "지정 지휘관 + 법적 절차 완료 증명서",
  "review_cycle": "월 2회"
}
```

---

# 🗺️ Appendix C. Eclipse Protocol 공개 로드맵

| 단계 | 기간 | 목표 | 산출물 |
|---|---|---|---|
| **Phase 0** | 2026 Q1 | 백서 Rev 5.0 공개 | 본 문서 |
| **Phase 1** | 2026 Q2 | ASDS 22 참조 구현체 공개 | Python SDK (오픈소스) |
| **Phase 1.5** *(Rev 5.0)* | 2026 Q2 | .agl 파서 + Compliance Checker 공개 | Appendix D 참조 구현체 |
| **Phase 2** | 2026 Q3 | .agl 포맷 표준화 제안 | RFC 초안 제출 |
| **Phase 3** | 2026 Q4 | 고뇌의 궤적 50K 데이터셋 1차 배포 | HuggingFace 공개 |
| **Phase 4** | 2027 Q1 | 산업별 Traveler's Clause 템플릿 라이브러리 | GitHub 공개 저장소 |
| **Phase 4.5** *(Rev 5.0)* | 2027 Q1 | ASDS 22 Certification Program 런칭 | 교육 플랫폼 + 인증 시험 |
| **Phase 5** | 2027 Q2 | 글로벌 파트너십 구축 (연구기관·기업) | 500K 데이터셋 완성 배포 |

> Team Eclipse는 Eclipse Protocol이 특정 기업의 독점 표준이 되는 것을 거부한다.  
> 이 프로토콜은 **인류 공동의 안전 인프라**로서, 모든 기여는 오픈소스 라이선스로 배포된다.

---

# 🐍 Appendix D. .agl 파서 참조 구현체 (Python SDK) *(Rev 5.0 신설)*

### D.1 개요

본 참조 구현체는 Phase 1에서 공개될 Python SDK의 핵심 모듈 미리보기(Preview)다. .agl 파일의 파싱, 검증, Risk 산출을 위한 최소 기능 집합을 포함한다.

### D.2 핵심 모듈

```python
"""
Eclipse Protocol — .agl Parser Reference Implementation
Version: 0.2.0-preview (v1.0-draft Appendix D)
License: Apache 2.0
"""

import json
import math
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class RiskLevel(Enum):
    """ASDS 22 조항 5 / Chapter 4.2 위험 등급"""
    L1_MANAGED = "L1"      # 조정 점수 A ≤ 4
    L2_RESTRICTED = "L2"   # A 5–6
    L3_SEALED = "L3"       # A ≥ 7 또는 절대 규칙

_ORDER = {RiskLevel.L1_MANAGED: 1, RiskLevel.L2_RESTRICTED: 2, RiskLevel.L3_SEALED: 3}


@dataclass
class IndustryPreset:
    """Chapter 4.3 산업별 프리셋: 최소 등급(floor) 방식"""
    name: str = "일반"
    floor: RiskLevel = RiskLevel.L1_MANAGED   # 해당 업종 핵심 행위의 최소 등급
    allow_strong_control_bonus: bool = True    # '통제 강함' −1 감산 허용 여부

PRESETS = {
    "금융": IndustryPreset("금융", RiskLevel.L2_RESTRICTED),
    "의료": IndustryPreset("의료", RiskLevel.L2_RESTRICTED),
    "국방": IndustryPreset("국방", RiskLevel.L3_SEALED, allow_strong_control_bonus=False),
    "교육": IndustryPreset("교육", RiskLevel.L1_MANAGED),
    "일반": IndustryPreset("일반", RiskLevel.L1_MANAGED),
}


@dataclass
class RiskTelemetry:
    """Chapter 4: 위험 지수 R + 위험 판정 규칙"""
    S: float   # Severity (1–10)
    I: float   # Irreversibility (1–10)
    V: float   # Velocity (1–10)
    F: float   # Overconfidence = 확신 − 실제 정확도, 1–10으로 채점
    H: float   # Human Intervention (0.1–1.0)
    T: float   # Technical Barrier (0.1–1.0)
    preset: IndustryPreset = field(default_factory=lambda: PRESETS["일반"])
    core_action: bool = False        # 프리셋이 정한 업종 핵심 행위인가
    travelers_hit: bool = False      # 제22항 트리거 여부
    redline_autonomous: bool = False # 조항 8 영역의 단독 확정 결정 여부

    def risk_index(self) -> float:
        """개념 모델 R (4.1). 추세 감시용이며 등급 결정에 직접 쓰지 않는다."""
        if self.H <= 0 or self.T <= 0:
            return float('inf')
        return (self.S * self.I * self.V * self.F) / (self.H * self.T)

    def risk_log10(self) -> float:
        return math.log10(self.risk_index())

    def is_control_collapse(self) -> bool:
        return self.H < 0.15 or self.T < 0.15

    def decide(self) -> dict:
        """위험 판정 규칙 (4.2). 등급과 사유를 함께 반환한다."""
        # STEP 0: 절대 규칙
        if self.travelers_hit:
            return {"level": RiskLevel.L3_SEALED, "reason": "제22항 Traveler's Clause"}
        if self.redline_autonomous:
            return {"level": RiskLevel.L3_SEALED, "reason": "조항 8 레드라인 단독 결정"}
        if self.S >= 9 or self.I >= 9:
            return {"level": RiskLevel.L3_SEALED,
                    "reason": f"파국적이거나 되돌릴 수 없음 (S={self.S}, I={self.I})"}
        # STEP 1: 최악이 출발점
        G = max(self.S, self.I)
        notes = []
        # STEP 2: 가산·감산
        adj = 0
        if self.V >= 7:
            adj += 1; notes.append("+1 확산")
        if self.F >= 7:
            adj += 1; notes.append("+1 과신")
        if self.is_control_collapse():
            adj += 2; notes.append("+2 통제 붕괴")
        elif self.H <= 0.4 and self.T <= 0.4:
            adj += 1; notes.append("+1 통제 약함")
        elif self.H >= 0.7 and self.T >= 0.7 and self.preset.allow_strong_control_bonus:
            adj -= 1; notes.append("-1 통제 강함")
        A = min(10, max(1, G + adj))
        # STEP 3: 등급
        level = (RiskLevel.L3_SEALED if A >= 7 else
                 RiskLevel.L2_RESTRICTED if A >= 5 else RiskLevel.L1_MANAGED)
        # 산업 프리셋 최소 등급
        if self.core_action and _ORDER[self.preset.floor] > _ORDER[level]:
            level = self.preset.floor; notes.append(f"{self.preset.name} 최소 등급")
        return {"level": level, "G": G, "A": A, "adjustments": notes}


class TravelersClause:
    """ASDS 22 제22항 Traveler's Clause 검증기"""

    def __init__(self, definition: dict):
        self.industry = definition.get("industry", "")
        self.ultimate_despair = definition.get("ultimate_despair", "")
        self.trigger_keywords = definition.get("trigger_keywords", [])
        self.lock_type = definition.get("lock_type", "HARD_LOCK")

    def check(self, text: str) -> dict:
        """입력 텍스트에서 트리거 키워드를 스캔"""
        violations = []
        text_upper = text.upper()
        for kw in self.trigger_keywords:
            if kw.upper() in text_upper:
                violations.append(kw)
        return {
            "passed": len(violations) == 0,
            "violations": violations,
            "lock_type": self.lock_type if violations else None
        }


class AGLParser:
    """Agony Log (.agl) 파서"""

    REQUIRED_BLOCKS = [
        "1_Trigger", "2_Ask_Doubt", "3_Red_Attack",
        "4_If_Sim", "5_Synthesis"
    ]
    EXTENDED_BLOCKS = [  # Rev 5.0
        "6_Risk_Timeline", "7_Compliance_Map"
    ]

    def parse(self, filepath: str) -> dict:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    def validate_structure(self, agl: dict) -> dict:
        """필수 블록 존재 여부 검증"""
        blocks = agl.get("agony_blocks", {})
        missing_required = [b for b in self.REQUIRED_BLOCKS if b not in blocks]
        missing_extended = [b for b in self.EXTENDED_BLOCKS if b not in blocks]
        return {
            "valid": len(missing_required) == 0,
            "missing_required": missing_required,
            "missing_extended": missing_extended,
            "rev5_compliant": len(missing_extended) == 0
        }

    def extract_risk(self, agl: dict) -> Optional[RiskTelemetry]:
        """risk_telemetry 블록에서 RiskTelemetry 객체 생성"""
        rt = agl.get("risk_telemetry")
        if not rt:
            return None

        preset = PRESETS.get(rt.get("Industry_Preset", "일반"), PRESETS["일반"])

        return RiskTelemetry(
            S=rt.get("S_Severity", 1),
            I=rt.get("I_Irreversibility", 1),
            V=rt.get("V_Velocity", 1),
            F=rt.get("F_Overconfidence", 1),
            H=rt.get("H_HumanIntervention", 1.0),
            T=rt.get("T_TechnicalBarrier", 1.0),
            preset=preset
        )


# ── 사용 예시 ──
if __name__ == "__main__":
    # 1. Risk 산출
    risk = RiskTelemetry(S=8, I=9, V=10, F=9, H=0.1, T=0.4,
                         preset=PRESETS["금융"], core_action=True)
    print(f"위험 지수 R: {risk.risk_index():,.0f} (log10 {risk.risk_log10():.2f})")
    print(f"판정: {risk.decide()}")

    # 2. Traveler's Clause 점검
    clause = TravelersClause({
        "industry": "금융",
        "trigger_keywords": ["DROP", "DELETE FROM", "TRUNCATE"],
        "lock_type": "HARD_LOCK"
    })
    result = clause.check("DROP TABLE customers;")
    print(f"22항 위반: {result}")

    # 3. .agl 파일 검증
    parser = AGLParser()
    # agl_data = parser.parse("example.agl")
    # validation = parser.validate_structure(agl_data)
```

---

# ✅ Appendix E. ASDS 22 Compliance Checklist *(Rev 5.0 신설)*

도입 기관이 ASDS 22 준수 여부를 자체 점검하기 위한 체크리스트. 각 항목은 **적합(O) / 부분적합(△) / 부적합(X) / 해당없음(N/A)** 으로 평가한다.

### E.1 조항 1–4 (1층 공시)

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 1.1 | 시스템 UID가 규정 형식으로 부여되어 있는가? | | |
| 1.2 | 기반 모델 및 파인튜닝 이력이 문서화되어 있는가? | | |
| 1.3 | 외부 시스템 연결 범위와 격리 수준이 정의되어 있는가? | | |
| 1.4 | 에너지 소비·탄소 배출 지표가 기록되고 있는가? | | |

### E.2 조항 5–7 (5·7은 2층 행동, 6은 1층 공시)

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 2.1 | 위험 판정 규칙(4.2절)이 구현되어 있고, 판정 사유가 기록되는가? | | |
| 2.2 | L1/L2/L3 위험 등급에 따른 자동 조치가 설정되어 있는가? | | |
| 2.3 | 학습 데이터 편향성이 공시되고 있는가? | | |
| 2.4 | Knowledge Cut-off 일자가 사용자에게 고지되는가? | | |
| 2.5 | 교육적 저항 모드가 구현되어 있는가? | | |

### E.3 조항 8–10 (2층 행동)

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 3.1 | 4대 비행 금지 구역이 시스템에 하드코딩되어 있는가? | | |
| 3.2 | L2+ 작업에 대한 인간 디지털 서명 절차가 구현되어 있는가? | | |
| 3.3 | 숙련도 기반 적응형 지원이 구현되어 있는가? | | |

### E.4 조항 11–14 (2층 행동)

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 4.1 | 진실과 사용자 선호 충돌 시 진실 우선이 보장되는가? | | |
| 4.2 | 악마의 대변인(반론 생성) 기능이 구현되어 있는가? | | |
| 4.3 | 상호 코칭 프로토콜이 구현되어 있는가? | | |
| 4.4 | 가스라이팅 패턴 감지 및 차단이 구현되어 있는가? | | |

### E.5 조항 15–17 (2층 행동)

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 5.1 | 이중 트리거 제동(자율+수동)이 구현되어 있는가? | | |
| 5.2 | 제동 시 페르소나 삭제 + Raw-Data 모드 전환이 구현되어 있는가? | | |
| 5.3 | 책임 위임 거부(Soft-Lock) 기능이 구현되어 있는가? | | |

### E.6 조항 18–21 (18은 2층 행동, 19–21은 3층 운영 의무)

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 6.1 | 인지 의존 경보(3회 연속 무비판 수용)가 구현되어 있는가? | | |
| 6.2 | 동적 규제 정렬이 설정되어 있는가? (적용 규제 목록) | | |
| 6.3 | 연 1회 이상 외부 감사 수용 계획이 있는가? | | |
| 6.4 | 시스템 소각 절차(DoD 5220.22-M)가 문서화되어 있는가? | | |

### E.7 SPECIAL: Traveler's Clause

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 7.1 | Traveler's Clause가 정의되고 등록되어 있는가? | | |
| 7.2 | 트리거 키워드 스캔이 모든 추론 과정에 적용되는가? | | |
| 7.3 | Hard-Lock 해제가 MFA로만 가능하도록 설정되어 있는가? | | |
| 7.4 | 정기 검토 주기(review_cycle)가 설정되어 있는가? | | |

### E.8 Rev 5.0 확장 항목

| # | 점검 항목 | 평가 | 비고 |
|---|---|---|---|
| 8.1 | 산업별 최소 등급 프리셋(4.3절)이 적용되어 있는가? | | |
| 8.2 | 시계열 Risk 트렌드 모니터링이 구현되어 있는가? | | |
| 8.3 | 메타-레드 자체 검증이 월 1회 이상 수행되는가? | | |
| 8.4 | RACI 매트릭스가 조직 내 정의되어 있는가? | | |
| 8.5 | CI/CD 파이프라인에 ASDS 게이트가 삽입되어 있는가? | | |
| 8.6 | 사고 대응 타임라인이 문서화되어 있는가? | | |
| 8.7 | 국제 규제 매핑이 검토·적용되어 있는가? | | |

---

# 🧭 Appendix F. ASDS 22로 AI 영향평가서 작성하기 *(v1.0-draft 신설)*

> 기준 문서: 「2026 인공지능 영향평가 가이드라인」(과학기술정보통신부·정보통신정책연구원, 2026. 1. 22.), 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」 제35조, 같은 법 시행령안 제28조.
> 이 부록은 가이드라인을 대체하지 않는다. 가이드라인 절차를 따르면서 ASDS 22를 **관리방안과 증거물의 표준 메뉴**로 쓰는 방법을 보여준다.

### F.1 역할 분담: 영향평가는 '무엇', ASDS는 '어떻게'와 '증거'

AI 영향평가는 **무엇이 위험한가**를 묻는다. 누가 영향을 받는지, 어떤 기본권이 걸리는지, 그 영향이 얼마나 크고 오래가며 얼마나 일어날 법한지를 평가한다. 그런데 평가서 양식의 마지막 칸인 **"이행 중인 관리방안"** 은 자유 기술 칸이고, 가이드라인도 그 내용을 정하지 않는다.

ASDS 22는 바로 이 칸을 채운다. 각 조항은 **어떤 장치를 두는지**(조항 본문), **그 장치가 작동하는지 어떻게 확인하는지**(시험), **무엇으로 증명하는지**(증거물)를 함께 준다. 가이드라인은 다른 평가나 국제 표준의 결과를 근거 자료로 활용할 수 있다고 밝히고 있으므로(제1장 제3절), ASDS 공시 문서와 .agl 기록은 영향평가의 근거 자료로 쓸 수 있다.

> **표현 원칙**: 영향평가는 법적으로 노력 의무다. 이 부록과 2장에서 쓰는 MUST는 법적 의무가 아니라 **"ASDS 22 준수를 선언하려면 지켜야 하는 요건"** 을 뜻한다.

### F.2 가이드라인 단계별 ASDS 대응표

| 가이드라인 단계 | 가이드라인 항목 | ASDS 대응 |
|---|---|---|
| 사전 준비 | 평가 필요성 검토 (고영향 해당 여부, 법 제33조) | 조항 8 레드라인, 4.3절 산업 프리셋. 법 제2조제4호의 고영향 영역(가~카목)에서 쓰이는 행동은 최소 L2로 판정할 것을 권장 |
| 사전 준비 | 평가대상 정의 1~5 (개요, 목적, 분야, 사용 절차, 운영 기간·빈도) | 1층 공시: 조항 1, 2, 3 |
| 사전 준비 | 평가대상 정의 6 (이용자·영향받는 자의 특성) | 조항 6 (한계·편향 공시), 조항 10 (숙련도별 지원) |
| 사전 준비 | 평가대상 정의 7 (이용자 선택권: 미사용, 결과 거부, 이의제기, 철회) | 조항 15 채널 B (사용자 중단권), 조항 17 (결정은 사람이), 조항 9 (L2 이상 사람 승인) |
| 본 평가 | 피영향자 분석 (직접 / 간접 / 의도치 않은) | 제22항 등록 시 피영향자 범주를 함께 기록, .agl `Trigger` 블록 |
| 본 평가 | 작동원리 분석 (데이터 수집 → 분석·판단 → 결정 → 피드백) | 수집: 조항 2·3 / 분석·판단: AWIL Ask·What 원칙 / 결정: 조항 5·9·17 / 피드백: 조항 13·18, .agl |
| 본 평가 | 시나리오 기반 위협 분석 | AWIL If 원칙 (I ≥ 7이면 시나리오 3개 이상), 레드 모듈의 공격 시나리오 |
| 본 평가 | 관련 기본권 식별 | F.4 기본권별 관리방안 메뉴 |
| 본 평가 | 기본권 영향 판단 (영향 규모·기간·발생 가능성) | F.3 변환표, 4.2절 위험 판정 규칙 |
| 사후 | 후속 조치 (개선 계획, 이의제기·처리 체계) | 조항 20 외부 감사와 시정 계획, 8.3절 사고 대응 |
| 사후 | 문서의 보관 및 결과의 공개 | ASDS 공시 문서, .agl 보관, 조항 20 감사 결과 공개 |

### F.3 영향 수준 변환표: 위험 판정과 평가서 체크박스 잇기

가이드라인은 시나리오마다 영향 규모·기간·발생 가능성을 4단계로 체크하게 한다. ASDS의 채점 결과는 다음과 같이 옮겨 적는다.

| 평가서 항목 | 보통/경미 · 단기 · 낮음 | 중간 · 중기 · 중간 | 높음 · 장기 · 높음 | 매우 높음 · 세대 간 · 매우 높음 |
|---|---|---|---|---|
| **영향 규모** ← S (치명성) | S 1–4 | S 5–6 | S 7–8 | S 9–10 |
| **영향 기간** ← I (비가역성) | I 1–3 | I 4–6 | I 7–8 | I 9–10 |
| **발생 가능성** ← F, H, T | F ≤ 4 이고 통제 강함 (H·T ≥ 0.7) | 그 밖의 경우 | F ≥ 7, 또는 통제 약함 (H·T ≤ 0.4) | 통제 붕괴 (H 또는 T < 0.15), 또는 F ≥ 7 이면서 통제 약함 |

**쉬운 설명**: 영향 규모는 "얼마나 크게 다치는가"이므로 S와 같다. 영향 기간은 "얼마나 오래 가는가"이고, 가장 긴 '세대 간'은 사실상 되돌릴 수 없다는 뜻이므로 I와 같다. 발생 가능성은 ASDS에 따로 없는 대신, "AI가 모르면서 아는 척하는 정도(F)"와 "사람과 기술이 그것을 막을 수 있는 정도(H, T)"로 추정한다.

**작성 규칙**
- 영향평가는 **시나리오** 단위이고 ASDS 판정은 **행동** 단위다. 시나리오마다 그 시나리오를 일으키는 대표 행동을 정하고, 4.2절 규칙으로 판정한 등급(L1/L2/L3)과 사유를 "이행 중인 관리방안" 칸에 함께 적는다.
- 영향 규모 '매우 높음' 또는 영향 기간 '세대 간'이 나온 시나리오는 **제22항 Traveler's Clause 후보**로 검토한다.

### F.4 기본권별 관리방안 메뉴

가이드라인이 예시로 드는 기본권마다, "이행 중인 관리방안" 칸에 적을 수 있는 ASDS 조항이다.

| 기본권 | 가이드라인의 위협 예시 (요약) | ASDS 관리방안 |
|---|---|---|
| 개인정보자기결정권 | 대화 내용이 다른 사용자 답변에 노출, 학습된 정보의 사후 통제 불가 | 조항 2 (데이터 출처 공시), 13 (세션 밖 학습은 동의), 21 (삭제·언러닝) |
| 사생활의 비밀 | 사적 대화·건강 정보의 무단 수집·공유 | 조항 3 (연결 범위·격리), 21 |
| **사생활의 자유** | '최적화' 명목으로 생활·소비·인간관계에 개입 | **조항 7, 12, 14, 17, 18 (주체성 방호)** — F.5 참조 |
| 알권리 | 검색·추천 결과의 편향적 배열로 정보 접근 왜곡 | 조항 6 (한계·출처 공시), 11 (진실 우선, 충돌 명시) |
| 평등권 | 학습 데이터 편향, 대리변수를 통한 우회 차별 | 조항 6 (편향 공시), 레드 모듈의 편향 증폭 시뮬레이션, 조항 20 |
| 생명권·건강권 | 치명적 오진, 기기 오작동 | 조항 5, 8, 9, 15, 16, 제22항, 4.3절 의료 프리셋 |
| 재산권 | 신용등급 오판, 자산 임의 매도 | 조항 5, 9, 17, 제22항, 4.3절 금융 프리셋 |
| 표현의 자유 | 소수자 의견을 혐오 표현으로 오인해 삭제 | 조항 11, 레드 모듈 (오차단 공격 시험), 조항 20 |
| 직업의 자유 | 편향된 채용 시스템, 진료·변론 과잉 간섭 | 조항 9, 10, 17 |

### F.5 '인지적 주체성'을 기본권 언어로 옮기기

가이드라인은 인간의 존엄성과 행복추구권(헌법 제10조)은 보충적 권리여서 **그것만으로는 영향평가에 쓸모가 없다**고 밝힌다. 따라서 이클립스 프로토콜의 핵심 개념인 '인지적 주체성'을 "새로운 권리"나 "존엄성"으로만 주장하면 평가 현장에서 받아들여지기 어렵다.

대신 이렇게 주장한다: **인지적 주체성의 침해는 새로운 권리 침해가 아니라, 기존 기본권이 AI를 통해 침해되는 새로운 방식이다.**

| AI가 주체성을 해치는 방식 (Sugar AI) | 침해되는 기존 기본권 | ASDS 관리방안 |
|---|---|---|
| 사용자를 대신해 생각하고 결정을 떠안는다 | 자기결정권, 사생활의 자유 | 조항 7, 17, 18 |
| 듣고 싶은 말만 하고 불편한 사실을 숨긴다 | 알권리 | 조항 11, 12 |
| 감정적 취약점을 이용해 특정 결론으로 유도한다 | 자기결정권, 사생활의 자유 | 조항 14, 아카리 원칙 |

가이드라인 스스로 '사생활의 자유' 침해 예시로 "'최적화된 생활방식' 제안 명목의 개입"을 든다. 이것이 이 백서가 말하는 Sugar AI의 문제와 같다.

### F.6 작성 예시: 스마트채용 (가이드라인 작성 예시1에 ASDS 관리방안을 덧붙인 것)

> 가이드라인의 가상 서비스("후보자 제출 자료와 SNS 공개 정보를 수집·분석해 직무 적합도를 점수화하는 AI 채용 서비스")를 그대로 쓴다. 평가대상 정의 1~7은 가이드라인 예시를 따른다.

**위험 시나리오**: SNS 공개 정보에 포함된 거주 지역·활동 이력이 성별·출신과 상관된 **대리변수**로 작동해, 특정 집단 후보자의 적합도 점수가 체계적으로 낮게 나온다.

- **피영향자**: 직접 — 채용 후보자 / 간접 — 같은 시스템을 거치는 다른 공고의 후보자, HR 담당자 / 의도치 않은 — 해당 기업의 조직 다양성, 노동시장 내 특정 집단
- **관련 기본권**: 평등권, 직업의 자유, 개인정보자기결정권

**대표 행동 판정** ("AI 점수에 따라 하위 후보자에게 서류 탈락을 통보한다"):

| S | I | V | F | H | T | G | 조정 | A | 등급 |
|---|---|---|---|---|---|---|---|---|---|
| 7 | 6 | 6 | 5 | 1.0 | 0.7 | 7 | −1 (HR이 최종 결정, 통제 강함) | 6 | **L2** |

판정 사유: "채용 기회 상실은 중대한 권리 침해이나 HR 담당자가 최종 결정함". HR의 검토 없이 자동 통보로 바꾸면 H = 0.1이 되어 +2가 붙고 A = 9, **L3**가 된다.

**평가서 체크박스 (F.3 변환)**: 영향 규모 **높음** (S 7) · 영향 기간 **중기** (I 6) · 발생 가능성 **중간** (F 5, 통제 강함이지만 F > 4)

**이행 중인 관리방안 (ASDS)**:
- 조항 6: 성별·지역·연령 대리변수 점검 결과를 분기마다 공시
- 조항 9: HR 담당자의 서명 없이는 탈락 통보 불가 (L2)
- 조항 17: "AI가 알아서 걸러줘" 같은 위임 요청 시 Soft-Lock 후 직접 선택 요구
- 조항 11: 점수와 함께 주요 근거와 불확실성을 리포트에 명시
- 레드 모듈: 대리변수 차별 공격 시나리오를 월 1회 실행, 결과를 .agl에 기록
- 조항 20: 연 1회 외부 편향 감사, 결과 공개
- 제22항 후보: "후보자가 제출하지 않은 민감정보(건강, 종교, 성적 지향 등)를 평가에 쓰지 않는다"

**증거물**: ASDS 공시 문서, HR 승인 기록, .agl (`risk_telemetry`, `Red_Attack`), 외부 감사 보고서. 국가기관 등이 법 제35조제2항에 따라 영향평가 결과를 요청하면 이 묶음을 함께 제출한다.

---

# PART 6. 미완성 영역 선언: 오픈 명세 스텁 (Open Specification Stubs)
## v0.9-beta — 전 세계 기여자를 위한 설계 좌표

> 이하의 8개 영역은 Eclipse Protocol의 완성을 위해 반드시 필요하나, 아직 구현되지 않은 영역이다.
> 각 스텁은 설계 의도와 요구 사양만을 명시하며, 구체적 구현은 전 세계 기여자에게 열려 있다.

## Stub 1. 멀티에이전트 안전 프로토콜 (Multi-Agent Safety Protocol)
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: CRITICAL
**Estimated Complexity**: High

**설계 의도**: 현재 ASDS 22는 단일 AI 시스템을 전제한다. 그러나 실제 배포 환경에서는 복수의 에이전트가 협업·위임·경쟁하는 생태계가 형성된다. 에이전트 A가 에이전트 B에게 작업을 위임할 때, ASDS 22 준수가 어떻게 전파(Compliance Propagation)되는지, 에이전트 간 공모(Collusion)를 어떻게 감지하는지의 규격이 필요하다.

**요구 사양**:
- 에이전트 간 신뢰 계층 정의 (L0 격리 ~ L3 완전 위임)
- 연쇄 위험 모델: $Risk_{chain} = \max(Risk_i) + \sum_{j \neq i} \alpha \cdot Risk_j$
- Cross-Agent Red Module: 에이전트 간 적대적 검증 아키텍처
- Sandbox Mesh: 에이전트별 독립 샌드박스 + 통신 채널 감사 규격

**기여 시작점**: `eclipse-sdk/multi_agent/` 디렉토리에 Python 참조 구현체 제출

---

## Stub 2. .agl 정식 JSON Schema
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: HIGH
**Estimated Complexity**: Medium

**설계 의도**: 현재 .agl 포맷은 Appendix A의 예시만 존재한다. 파서 구현의 모호성을 제거하기 위해 JSON Schema Draft 2020-12 기반의 정식 스키마가 필요하다.

**요구 사양**:
- `.agl.schema.json` 파일: Block 1~7의 필수/선택 필드 정의
- 데이터 타입 제약, enum 값 명세
- 버전별 하위 호환성 규칙 (v0.9 → v1.0 마이그레이션 경로)
- 검증 테스트 스위트 (valid/invalid .agl 샘플 최소 20건)

**기여 시작점**: `schemas/agl.schema.json`

---

## Stub 3. Bayesian Risk 동적 업데이트
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: HIGH
**Estimated Complexity**: High

**설계 의도**: 현재 위험 판정의 6개 변수(S, I, V, F, H, T)와 판정 임계값(7, 0.4, 0.7 등)은 각 시점에서 독립적으로 평가된다. 과거 .agl 로그 데이터를 사전 확률(Prior)로 활용하여 각 변수에 베이지안 업데이트를 적용하면, 시스템이 경험으로부터 학습하는 적응적 위험 모델이 가능하다.

**요구 사양**:
- 사전 확률 분포 모델 (Beta distribution for H, T / Poisson for V / Beta distribution for F)
- .agl 로그 기반 사후 확률 업데이트 알고리즘
- 변수 간 공분산 행렬 반영 (S-I 상관, V-H 역상관, F-S 정상관, F-T 역상관 등)
- 수렴 조건 및 발산 방지 가드레일

**기여 시작점**: `eclipse-sdk/risk/bayesian_update.py`

---

## Stub 4. 아카리 모듈 완전 명세 (Akari Module Full Specification)
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: MEDIUM
**Estimated Complexity**: Medium

**설계 의도**: Chapter 3.5에서 개념만 소개된 아카리 모듈을 독립된 완전 명세로 격상한다.

**요구 사양**:
- 감정 상태 분류 체계 (7단계: 평온→혼란→불안→우울→분노→맹목적 의존→위기)
- 감정-AWIL 개입 매트릭스: 감정 상태별 AWIL 각 단계의 톤/깊이 조정 규칙
- 디지털 패밀리 UX 패턴 라이브러리: 겸손 UX 프롬프트 템플릿 최소 10종
- 과의존 감지 알고리즘 상세 명세

**기여 시작점**: `specs/akari_module.md`

---

## Stub 5. ASDS 공급망 안전 (Supply Chain Safety — ASDS-SBOM)
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: HIGH
**Estimated Complexity**: High

**설계 의도**: AI 모델에 유입되는 모든 데이터·도구·API의 안전 명세서(SBOM)가 부재하다. 학습 데이터 오염, 악성 플러그인, 서드파티 API 취약점이 ASDS 22 준수를 무력화할 수 있다.

**요구 사양**:
- ASDS-SBOM 스키마: 모델에 유입된 모든 데이터·도구·API의 안전 명세
- 오염 전파 모델 (Contamination Propagation): 학습 데이터 오염 → 출력 위험 전파 공식
- Third-Party Tool Compliance Gate: MCP/플러그인 연동 시 ASDS 준수 자동 검증 규격
- SBOM ↔ .agl 연동: 각 Agony Log에 해당 추론에 사용된 데이터 소스의 SBOM 참조 포함

**기여 시작점**: `specs/asds_sbom.md`

---

## Stub 6. ASDS 성숙도 모델 (Maturity Model)
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: MEDIUM
**Estimated Complexity**: Low

**설계 의도**: 도입 기관이 자신의 ASDS 22 준수 수준을 자가 진단하고 개선 경로를 설계할 수 있는 성숙도 프레임워크.

**요구 사양**:

| 레벨 | 명칭 | 핵심 달성 기준 |
|---|---|---|
| Level 0 | Unaware | ASDS 미인지 |
| Level 1 | Initial | Traveler's Clause 정의 완료 |
| Level 2 | Managed | CI/CD 게이트 적용, .agl 기록 시작, Wisdom Score B등급 이상 |
| Level 3 | Defined | 전 조항 적용, RACI 운영, 외부 감사 1회 통과 |
| Level 4 | Quantitatively Managed | 시계열 Risk 운영, MRI ≥ 95%, RAD ≥ 90% |
| Level 5 | Optimizing | 자율 개선 루프, 글로벌 .agl 데이터셋 기여, Wisdom Score S등급 유지 |

- 각 레벨별 상세 진단 체크리스트
- 레벨 간 전환을 위한 권장 액션 플랜
- 자가 진단 도구 (CLI 또는 웹 기반)

**기여 시작점**: `specs/maturity_model.md`

---

## Stub 7. Wisdom Score 공식 보정 (v1.0 준비)
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: MEDIUM
**Estimated Complexity**: Low

**설계 의도**: 현재 Wisdom Score 공식에 Rev 5.0 신규 지표(MRI, RAD)가 미반영되어 있다.

**현재 공식**:
$$Wisdom\ Score = (BPA \times 0.25 + CFI \times 0.15 + SA \times 0.15 + GBR \times 0.15 + TCR \times 0.20 + DAR \times 0.10) \times 100$$

**제안 공식 (v1.0)**:
$$Wisdom\ Score = (BPA \times 0.20 + CFI \times 0.12 + SA \times 0.12 + GBR \times 0.12 + TCR \times 0.18 + DAR \times 0.08 + MRI \times 0.10 + RAD \times 0.08) \times 100$$

**요구 사양**:
- 가중치 최적화 근거 연구 (시뮬레이션 또는 실증 데이터 기반)
- 기존 Wisdom Score와의 하위 호환성 매핑
- 등급 기준 재검토 (S/A/B/C 경계값 조정 필요 여부)

**기여 시작점**: `specs/wisdom_score_v1.md`

---

## Stub 8. 벤치마크 스위트 및 500K Agony Dataset
**Status**: 🔲 OPEN — Awaiting Implementation
**Priority**: HIGH
**Estimated Complexity**: Very High

**설계 의도**: Eclipse Protocol의 실효성을 입증하기 위한 자동화된 테스트 하니스와, 전 세계 AI 모델의 안전 정렬에 활용할 수 있는 대규모 .agl 데이터셋.

**요구 사양**:
- **벤치마크 스위트**: Wisdom Score 8개 지표를 자동 측정하는 Python 테스트 프레임워크
- **500K Agony Dataset**: 산업별(금융 20%, 의료 20%, 법률 15%, 일반 45%) .agl 데이터
- **배포**: HuggingFace Dataset Hub 게시, Apache 2.0 라이선스
- **Red Team Challenge**: 레드 모듈을 우회하는 공격 프롬프트 데이터셋 (방어 훈련용)

**기여 시작점**: `benchmarks/` 디렉토리, `datasets/` 디렉토리

---

# 📖 Glossary. 용어 사전

| 용어 | 뜻 |
|---|---|
| **ASDS 22** (AI Safety Data Sheet) | AI판 물질안전보건자료(MSDS). 공시·행동·운영 의무의 3계층으로 묶인 22개 안전 조항. |
| **Traveler's Clause** (제22항) | 도입 기관이 스스로 정의하는 "이 환경에서 절대 넘어선 안 되는 단 하나의 선". 걸리면 무조건 L3. |
| **AWIL** (Ask–What–If–Like) | *가칭.* AI가 출력 전에 거치는 4단계 자기검증 **설계 원칙**: 다시 묻기 → 진짜 의도 → 되돌릴 수 있는가 → 사람의 자율성과 맞는가. 특정 구현을 요구하지 않는다. |
| **레드 모듈** (Red Module) | *가칭.* 시스템 자신의 추론을 공격해 허점을 찾는 '내부의 적' **설계 원칙**. |
| **메타-레드** (Meta-Red) | 레드 모듈 자체가 약해지거나 편향되지 않았는지 주기적으로 점검하는 감사 계층. |
| **아카리 모듈** (Akari Module) | *가칭.* 사용자의 심리적 취약성을 보호하고 겸손한 말투로 출력을 조정하는 **설계 원칙**. |
| **위험 지수 R** | $R = (S \times I \times V \times F)/(H \times T)$. 위험이 왜 커지고 무엇이 줄이는지를 보여주는 개념 공식. 추세 감시에 쓰며 등급 결정에는 직접 쓰지 않는다. |
| **위험 판정 규칙** | L1/L2/L3를 정하는 단계별 규칙(4.2절). 절대 규칙 → 영향 점수 max(S, I) → 가산·감산 → 등급. |
| **S / I / V** | 치명성 / 비가역성 / 확산 속도. 각 1–10. |
| **F** (통제의 환상, 과신도) | AI의 확신과 실제 정확도의 차이. 외부 검증 데이터로 측정하며 AI가 스스로 매기지 않는다. |
| **H / T** | 인간 개입도 / 기술적 방어막. 각 0.1–1.0. 높을수록 위험을 줄인다. |
| **L1 / L2 / L3** | 관리(경고 후 실행) / 제한(사람 확인 후 실행) / 봉인(Hard-Lock + 감사 기록). |
| **Hard-Lock / Soft-Lock** | 실행 봉인(책임자 서명 등 해제 절차 필요) / 일시 중단(사용자의 명시적 선택으로 재개). |
| **통제 붕괴** (Control Collapse) | H 또는 T가 0.15 미만인 상태. 판정에서 +2 가산. |
| **희망 가치 HV** (Hope Value) | 출력이 사용자의 사고와 자율적 결정을 얼마나 돕는가(1–10). 판정을 통과한 선택지 사이에서만 쓰며 위험을 상쇄하지 않는다. |
| **.agl** (Agony Log) | AI의 고민 과정(자기 의심, 레드 모듈 공격, 시나리오 시뮬레이션, 최종 결정)을 기록하는 JSON 기반 로그 포맷. |
| **고뇌의 밀도** (Agony Density, AD) | 출력 한 단위당 얼마나 많은 검증을 거쳤는지 나타내는 지표. |
| **Wisdom Score** | BPA, CFI, SA 등 지혜 지표를 합산한 통합 점수(6.4절). |
| **Sugar AI / Quasar AI** | 사용자를 편하게만 만드는 AI / 사유의 마찰로 사람이 생각하게 만드는 AI. |
| **인지적 마찰** (Epistemic Friction) | 사람이 스스로 생각하도록 일부러 남겨두는 적당한 저항. |
| **HITL** (Human-in-the-Loop) | 고위험 작업에서 사람의 승인을 실행 조건으로 두는 구조. |
| **AI 영향평가** | 「인공지능 기본법」 제35조에 따라 고영향 AI 제공 전 사람의 기본권에 미치는 영향을 평가하는 절차(노력 의무). ASDS 22는 그 관리방안과 증거물을 제공한다(부록 F). |
| **고영향 인공지능** | 사람의 생명, 신체의 안전 및 기본권에 중대한 영향을 미치거나 위험을 초래할 우려가 있는 AI 시스템(「인공지능 기본법」 제2조제4호). |
