# 소프트웨어 아키텍처 명세 보고서 양식 분석·작성 규칙

> 문서 성격: 인증과제 보고서 양식의 장별 **작성 규칙**을 정리한 문서. 리뷰 관점의 점검 항목, 평가자 지적 패턴, 이 과제에서 내린 결정은 `guides/review_guide.md`에 있다.
> 대상 과제: 공공자전거 대여 시스템 (2026 AA 4차 인증과제)
> 개정: 2026-12-04. 양식 PDF v4.2, Interim 피드백 강의, Final 리포트 작성안내, 피드백 예제를 대조해 다시 정리

## 0. 근거 자료와 출처 표기

| 표기 | 자료 | 경로 |
|---|---|---|
| [양식 pN] | 보고서 양식 v4.2 (PDF 32쪽) | `references/template/2026 AA 인증과제-보고서-양식-v4.2.pdf` (`.docx`도 있음) |
| [Interim pN] | 11월 Interim Report Feedback 강의 | `references/lectures/feedback/2026 AA 11월 Interim-Report-Feedback.pdf` |
| [Final pN] | 11월 Final 리포트 작성안내 | `references/lectures/feedback/2026 AA 11월 Final 리포트 작성안내 updated.pdf` |
| [예제-I pN] / [예제-F pN] | 다른 과제(취약계층돌봄) Interim / Final 피드백 요약 | `references/feedback-examples/` |

- 쪽 번호는 PDF 쪽 번호다. 슬라이드 하단 번호와 다를 수 있다.
- 표기가 없는 규칙은 양식 `<작성 방법>`의 내용이다.
- 예제는 다른 도메인이므로 일반화할 수 있는 교훈만 옮겼다.
- 양식과 강의가 다를 때는 강의(강사의 최신 기준)를 따르고, 양식 문구를 함께 적었다(9절).
- `references/lectures/exercise/`의 실습 자료는 근거로 쓰지 않는다(review_guide.md §1).

---

## 1. 문서 전체 구조

| 장 | 제목 | 분량 제한 | 핵심 내용 |
|---|---|---|---|
| 표지 | `<시스템 명>` 소프트웨어 아키텍처 명세 | - | 작성자. 다음 쪽에 Revision History(Version / Date / Summary) [양식 p2] |
| 1 | Project Overview | 2쪽 이내 | 프로젝트 배경, 이해관계자, 비즈니스 목표 |
| 2 | System Overview | 2쪽 이내 | 시스템 컨텍스트, 외부 엔티티, 시스템 기능, 가정 |
| 3 | Architectural Driver | UC·QA별 1쪽 이내 | 주요 기능(Use Case), 품질 속성 시나리오 |
| 4 | Architectural Design Decision | Goal 0.5쪽, Approach별 2쪽, Decision 1쪽 이내 | QA별 설계 목표, 설계 대안, 결정 |
| 5 | Architectural Design Description | 제시된 다이어그램·표 양식만 작성 | Structure / Behavior / Deployment View |
| 6 | Epilogue | 1쪽 이내 | 6.1 소감, 더 연구해 볼 만한 주제, 특별하게 사용된 용어 등 [양식 p32] |

하위 제목 형식 [양식 p14, p20; Final p87]
- 3장 UC 명세: `3.1.2 UC-01 [UC Name]` 아래 `3.1.2.1 Use Case Scenario`
- 4장: `4.1 Design Decision for QA-01 [Title]` 아래 Design Goal / Design Approach List(`4.1.2.1 Design Approach #1 Description: …`) / Decision

### 1.1 추적성(Traceability)

```
Stakeholder → Business Goal(BG) → System Feature(SF) → Use Case(UC) / QA Scenario(QA)
   → Design Decision(QA별) → Structure / Behavior / Deployment View
```

- 이 흐름은 양식 표의 ID 열(Related BG, System Feature ID, Related Use Case)에서 읽어 낸 구조다.
- Overall Traceability는 Interim과 Final 모두에서 **따로 배점되는 평가 항목**이다(7절) [Interim p2–3; Final p82].
- 추상화 수준: BG는 Why(이해관계자), SF는 What, UC·QA는 How(개발자) 수준이다 [Interim p6, p20].

---

## 2. 장별 작성 규칙

### 2.1 Project Overview (2쪽 이내)

#### 1.1 Project Background
- 프로젝트 배경 지식, 개발 제품의 일반적 필요성·역할
- 시장 환경, 기존·경쟁 제품 분석·비교는 **간략히**
- 프로젝트 **범위**: 비즈니스가 발생하는 장소·공간, 사용자 범위, 핵심 기능, 가치·기대효과

#### 1.2 Stakeholder List

| 평가 관점 | 내용 |
|---|---|
| 구체성 | 조직·단체 같은 광범위 개념이 아니라 **구체적 관련자**로 식별. BG를 고려해 세분화(예: 일반 사용자 vs 관리자) |
| 완전성 | 시스템 **전체 생애주기**(기획, 개발, 시험·인증, 획득·도입, 판매, 배포·설치, 사용, 운영·관리, 유지보수, 폐기) 관련자 포함 |
| 서술 구체성 | **배경**(소속 조직·목적), **역할**(업무), **애로사항**(비즈니스 관점의 어려움, 시스템 관점 아님). 이 배경에서 어떤 BG를 요구하는지 파악할 수 있어야 함 [양식 p5] |
| BG와의 관련성 | BG를 갖게 된 *배경*만 서술. 원하는 것·목표는 BG에서 서술 |

추가 규칙
- 서비스나 시스템 자체는 이해관계자가 아니다. 이해관계자는 비즈니스 관점의 사람과 조직이다 [Interim p11].
- 개발조직도 중요한 이해관계자이므로 넣는다 [Interim p11].
- Description은 "배경 / 역할 / 애로사항(관심사)"이 BG로 이어지게 쓴다 [Interim p12, p15].
- 역할은 시스템과 무관한 본래 업무로, 애로사항은 "시스템 도입 후 부담"이 아니라 현재 비즈니스상 어려움으로 쓴다 [예제-I p10–11].
- 강의의 공공자전거 이해관계자 예: 이용자, 관리자, 결제대행사, 운영기관, 관제센터 직원, 재배치 기사, 정비 업체, 개발조직(시스템·앱), 지자체, 관계 부처 [Interim p13].

표 양식: `Stakeholder | Description(배경·역할·애로사항)`

#### 1.3 Business Goal List

| 평가 관점 | 내용 |
|---|---|
| 타당성 | 이해관계자별 비즈니스 수준 목표. 역할·애로사항과 부합 |
| 명확성 | 달성 여부를 판단할 **지표와 목표치** 제시 |
| 달성 가능성 | 이후 System Feature로 실현 가능해야 하며, 목표치도 시스템으로 달성 가능해야 함 |
| 중요도 | BG 간 충돌 시 우선순위로 쓸 수 있도록 타당하게 부여 |

이해관계자별 BG 예시 [양식 p6; Interim p16]

| 이해관계자 | 예시 목표 |
|---|---|
| 최종 사용자 | 업무 편의성·효율성 개선, 만족도 개선 |
| 비즈니스 관리자·운영자 | 고객 만족도 개선, 시장 점유율 확대, 매출 증대, 관리·운영 비용 절감 |
| 시스템 개발·판매 조직 | 개발 편의성·비용 절감(개발), 시장 점유율·매출(판매) |
| 시스템 관리자·운영자 | 비즈니스 연속성 제고, 고객(비즈니스 관리자·운영자) 만족도 제고 |
| 시스템 유지보수 조직 | 유지보수 편의성·비용 절감, 고객(시스템 관리자·운영자) 만족도 개선 |
| 검사·인증 조직 | 편의성·비용 절감 [Interim p16] |
| 운영 조직 | 안전성 확보 [Interim p16] |

추가 규칙
- BG에는 정량 목표를 넣는다. 나쁜 예: "빠르고 정확한 인증", "다양한 지점 이용" [Interim p21].
- 응답시간·처리시간·서버 자원 같은 **시스템 지표는 BG가 아니라 QA**에 둔다. 나쁜 예(공공자전거): "QR 스캔부터 잠금 해제까지 95% 이상 10초 이내", "서버 자원 증설 20% 이내" [Interim p22; 예제-I p14–15].
- 좋은 연결 예: BG "인건비 10% 절감" → SF "최적의 점검 주기 제시" → 요구사항 "장비 중요도별 점검 주기 결정" [Interim p19].
- 여러 이해관계자가 같은 BG를 공유한다면 그게 타당한지 검토한다 [예제-I p14].

표 양식: `Stakeholder | ID(BG-01…) | Statement | I(Importance: 상/중/하)`

---

### 2.2 System Overview (2쪽 이내)

#### 2.1.1 System Context Diagram
- 개발 대상 시스템과 **External Entity**(사용자, 외부 시스템, 외부 장치)를 명확히 구분
- External Entity는 개발 범위 **외부** 대상이며, 시스템과 직접 상호작용하는 모든 대상을 식별. 이후 Use Case의 **Actor와 일치**해야 함
- Stakeholder 중에서 시스템과 직접 상호작용하는 사용자는 External Entity가 될 수 있음 [양식 p8]
- 명칭은 구체적이고 역할을 의미해야 하며, **Multiplicity**를 명시(BG 측면에서 타당해야 함)
- **External Interface**
  - 식별: Entity와 시스템 간 **communication channel별**로 정의
  - 방향: 데이터 흐름이 아니라 **최초 제어 방향**(Client → Server). Use Case의 Association과 일치
  - 명명: **External Entity 입장**에서, 인터페이스의 목적·특성이 드러나게. 예: "빈자리알림 인터페이스"가 아니라 "앱푸시 인터페이스" [예제-I p45–46]

추가 규칙
- System은 **하나의 블록**으로 그리고 내부 구조(API 서버, 앱, 중앙 서버 등)는 보이지 않는다. 내부 구조는 설계 대상이다. 그런 구조가 constraint로 주어졌다면 예외다 [Interim p26, p28; 예제-I p21].
- 시스템 범위 판단 [Interim p27, p49, p53]
  - 고장 판별 같은 기능은 우리 시스템의 설계 범위 안에 둔다. 외부 "고장판별 시스템"을 EE로 두지 않는다.
  - 거치대를 통째로 EE 하나로 두지 않는다. 인식 리더기, 잠금 장치, 거치대 카메라, 키오스크 같은 개별 장치를 각각 EE·Actor로 둔다. 묶는 것(Gateway 등)은 설계 단계에서 한다.
- 조직·팀·장소는 EE가 아니다. EE는 사용자·외부 시스템·외부 장치뿐이다 [예제-I p23, p29–30].
- 시스템과 입출력하는 중계 시스템(Push 발송 서버, SMS 서버 등)도 EE로 그린다 [예제-I p24–27, p48].
- Multiplicity [Interim p26; 예제-I p31–34]
  - 추정값과 근거(프로젝트 범위, BG)를 함께 적는다.
  - 사용자는 누적 수(데이터 용량)와 동시 사용 수(성능)를 구분한다.
  - 사양이 같은 장치는 EE 하나에 multiplicity로, 사양이 다르면 EE를 따로 둔다.
- 한 EE에 EI를 둘 이상 두면 근거가 있어야 한다. 같은 인터페이스는 같은 이름을 쓴다 [예제-I p36–40].

#### 2.1.2 External Entity List
- Context Diagram의 모든 Entity를 나열. 유형: 사용자 / 외부 시스템 / 외부 장치
- 설명: 시스템 관점의 **역할**, multiplicity와 BG 부합 근거
  - 사용자: 단말기 환경, 숙련도, 사용 패턴(연령에 따른 조작 능력, 언어, 사용 시간·장소) [Interim p29; 예제-I p51–55]
  - 외부 장치·시스템: 가용성, 성능, 신뢰성 등 품질 수준, 복구 방법(예: 외부 리셋 가능 여부), 사양(예: 카메라 이미지 크기) [Interim p29]
- EE 설명은 우리 시스템이 EE에 **바라는 요구사항이 아니라 EE의 현재 특성**이다. 예시 형식: "역할 / 특징(초당 처리량, 가용성, 점검 중단 여부) / 사양" [Interim p30]
- 인터페이스 특성(입출력 규모, 주기·빈도, 신뢰도)도 현재 상태로 적는다. 예: 대여·반납은 집중 시간대를 반영한 빈도, 파손 판단은 빈도와 이미지 용량. QA 성능 Stimulus의 부하는 이 값과 일치해야 한다 [Interim p31–32, p107].
- 표 양식: `Name | Kind | Description`

#### 2.2 System Feature List

| 평가 관점 | 내용 |
|---|---|
| 타당성 | Feature와 BG의 관련이 타당. **각 BG마다 feature가 누락 없이** 제시. 이해관계자가 이해·평가할 수준(구체 기능·품질 아님) |
| Title | 시스템 수준이 아니라 **비즈니스 수준**(이해관계자의 BG 수준)으로 기술 [양식 p10] |
| Description | 시스템이 어떤 역할을 해서 BG를 달성시키는지, 개발자가 아니라 **이해관계자가 이해할 수준**으로 서술 |
| Importance | 관련 BG의 이해관계자가 동의할 수 있는 중요도. 관련 BG의 중요도와 일관 [Interim p40] |

추가 규칙
- BG 하나에 SF 여러 개를 연결할 수 있다(양식 예시에서 SF-01·SF-02가 모두 BG-01) [양식 p10].
- Title 비교 예: "장애 탐지/복구" → "24시간 식당 운영 지원", "새로운 결제 시스템 지원" → "신규 페이 즉시 지원" [Interim p36].
- SF는 기능 목록만이 아니다. **QAS의 근거가 되는 특성(가용성, 확장성 등)도 SF에 드러나야** 한다. 나쁜 예: QAS는 성능·가용성·변경용이성인데 SF는 모두 UC 같은 기능 목록 [Interim p37–38].
- SF가 UC와 같은 수준의 정보면 안 된다. 서비스 소개 수준의 상위 표현으로 쓴다 [Interim p39; 예제-I p62–65].

표 양식: `ID(SF-01…) | Title | Description | I(상/중/하) | Related Business Goal ID`

#### 2.3 Assumptions about the System
- 안내 자료에 없지만 설계에 필요한 **가정**을 상세 기술
- 안내 자료의 조건·기능을 **수정·확장**했다면 그 내용도 기술
- 아키텍처 결정을 미리 내려야 한다면 QAS에 쓰지 말고 constraint로 적는다 [Interim p111]. 양식에 Constraint 절이 없으므로 가정에 적는 방안을 검토한다(위치는 해석).

---

### 2.3 Architectural Driver

#### 3.1 Primary Functionality (UC별 1쪽 이내)

**3.1.1 Use Case Diagram**

| 요소 | 작성 기준 |
|---|---|
| Actor | 개발 범위 외부 대상, 상호작용하는 모든 대상 식별, Context Model의 External Entity와 **일관** |
| Use Case | 시스템이 제공할 기능 [양식 p11]. 사용자 관점의 개별 기능 단위, 주요 기능 요구사항이 모두 UC로 식별. 다이어그램에는 **최대 20개**, 텍스트 명세는 중요성이 가장 높은 **5개(UC-01~05)**. 여러 시나리오를 하나의 UC로 묶고, 사용자 관점의 궁극적 결과로 명명 |
| Association | Actor–UC 간 실제 입출력(구현·제공될 기능). **방향 = 최초 interaction 방향**. UC에 필요한 interaction 대상 Actor와 모든 Association이 정의되어야 함 [양식 p11] |
| Generalization | Actor 간: 공통 UC 관계를 간략히 표현할 때. UC 간: 여러 UC의 공통 동작 표현용이지만 명세가 복잡해지므로 **권장하지 않음** [양식 p11] |
| `<<include>>` | Included UC는 Including UC의 **공통 기능**이자 **일부로 수행**되며 Including UC에 독립적. Including UC 이름은 Included UC 기능을 포함 |
| `<<extend>>` | 기본 기능(Base UC)과 추가 기능(Extending UC)을 구분. 추가 기능은 대안 시나리오와 달리 **일부 사용자에게만** 제공(예: 일부 사용자 할인, 일부 도서관 연체료, 일부 스마트폰 무선충전) [양식 p12]. Base UC는 Extending UC에 독립적 |

추가 규칙 (Actor·Association)
- **Timer Actor**: 정해진 시점·주기에 시작하는 동작은 Timer Actor가 시작시킨다. 주기가 다르면 Timer를 따로 둔다. Timer는 Context Diagram에 없어도 된다(Actor = EE 규칙의 예외) [Interim p46; 예제-I p75–81].
- Association 방향은 세 가지다: 활성화(Actor → UC), 결과 통보(UC → Actor), 외부 서비스 요청(UC → 외부 시스템) [Interim p47].
- **모든 UC에는 활성화 경로가 하나 이상** 있어야 한다. 활성화하는 Actor가 없는 UC는 오류다 [Interim p49, p51, p53, p113; 예제-I p108–112].
- 실제로 UC를 시작시키지 않는 Actor는 incoming으로 연결하지 않는다. incoming이 둘 이상이면 같은 절차로 실행하는지 확인한다 [Interim p53, p113].
- **UC 간 association은 오류**다. UC 사이의 호출·선후 관계는 모델링하지 않는다(선후 관계는 Activity Diagram). 데이터를 공유한다는 이유로 UC를 잇지 않는다(공유 데이터는 `[ ]`로 표기). 양방향 association, Actor 간 association도 쓰지 않는다 [Interim p55, p60, p113; 예제-I p116–123].
- 입출력이 있는 모든 Actor와는 Association을 그리고, 입출력이 없는 Actor와는 그리지 않는다 [예제-I p105–107].
- 같은 입력이 두 UC를 동시에 시작시키지 않게 한다. 한 UC가 저장하고 다른 UC는 Timer로 시작하는 식으로 나눈다 [예제-I p124].

추가 규칙 (UC 식별·관계)
- 병합: 설계 단위로 쪼갠 기능(카드판독+암호확인+출금 → 출금), 유관한 시나리오(현금 입금·수표 입금 → 입금), 같은 Actor의 CRUD(→ "○○ 관리")는 하나로 합친다 [Interim p56–59].
- 분할: 입금·출금, 검색·예약, 예약·결제처럼 결과가 다른 기능은 나눈다. 시작하는 Actor가 다르면 Actor별로 나눈다 [Interim p56–59].
- UC가 아닌 것: 개발업체의 배포·테스트 같은 유지보수 활동, QA와 무관한 단순 기능(로그인, 단순 정보 관리) [Interim p57; 예제-I p84, p100].
- UC 이름은 Actor 관점의 최종 결과를 동사구로 간결하게 쓴다 [Interim p63; 예제-I p154–158].
- include는 사용자 수준에서 의미 있는 공통 기능에만 쓴다. include에서는 base UC가 included UC에 의존하고(없으면 불완전), extend에서는 base UC가 extending UC에 의존하지 않는다 [Interim p72, p85; 예제-I p126–140].
- extend를 쓰면 base UC에 **extension point**를 정의한다. 이름은 확장이 일어나는 상황·조건만 나타낸다(좋은 예 "신규도서등록시", 나쁜 예 "도서대출가능통보") [Interim p53, p86–87].
- extend는 일반화·상세화가 아니다(예약 → Zone 예약·부름 예약을 extend로 그리면 틀림). 선택적으로 실행되는 로직도 extend가 아니다 [Interim p88; 예제-I p141–148].

**3.1.2~3.1.6 UC-01 ~ UC-05 [UC Name]: Use Case 명세**

시나리오 작성 기준

| 구분 | 기준 |
|---|---|
| 기본 시나리오 | 일반적·정상적 상황 |
| 대안(Alternative) 시나리오 | 정상이지만 기본과 다른 상황(사용자의 다른 선택, 다른 비즈니스 상황, 데이터에 의한 차이) |
| 예외(Exceptional) 시나리오 | 시스템·외부 엔티티 오동작(입출력 조건 위반, 시간 초과, 시스템 동작 오류) |
| 비기본 시나리오 식별 | **아키텍처 측면에서 고려할 이슈를 포함하는** 대안·예외 시나리오가 식별되어야 함 [양식 p14] |
| 시나리오 Title | 유형과 상황이 명확히 드러나야 함 |
| 선행 조건 | 기본 시나리오 시작에 필요한 **모든** 조건 식별. 1st step 시점에 판정 가능 **AND** 입력이 들어와도 UC를 시작시키지 않는 (사용자도 수긍할) 조건 [양식 p14–15] |
| 후행 조건 | 기본 시나리오 종료 시 충족해야 할 모든 조건 |
| 공통 | 이름·설명이 **설계·구현할 수 있을 정도로 구체적이고 명확**. 시스템으로 구현될 수 있는 것만 **선행·후행조건**이 됨 [양식 p15] |

선행·후행 조건 추가 규칙
- **조건 칸에는 조건(상태)만 쓰고 action은 Flow에 쓴다.** 나쁜 예(공공자전거 원격 잠금·해제): 조건 칸에 "미충족 시 시스템은 요청을 거부하고 종료한다", "재잠금을 명령하고 실패를 표시한다"를 적음 [Interim p66, p113]. 양식과의 관계는 9절 ①.
- 시작 시점에 판단할 수 없고 입력이 들어온 뒤에야 판단되는 조건은 선행조건이 아니다. Flow나 대안 흐름에서 처리한다. 나쁜 예: "현재 최고가보다 높은 가격으로 응찰한다" [Interim p65; 예제-I p172–177].
  - 수신 후에야 알 수 있는 조건(등록 여부, 형식 지원 여부), 입력 자체를 불가능하게 하는 조건, 우리 설계로 막을 수 있는 조건도 선행조건이 아니다 [예제-I p174–177].
- 좋은 선행조건 예: 로그인 여부, ATM 보유 현금. 시스템이 판단하고 대처할 수 있는 조건이다 [Interim p64].
- 후행조건은 UC 수행 전후 **시스템 상태 변화**에 대한 제약이다. EE의 상태를 쓰지 않는다 [Interim p67; 예제-I p204–205].

Flow of Events 작성 기준
- 각 Step은 **System 또는 오직 하나의 Actor**의 동작 하나만 기술(능동태). Actor와 System이 **번갈아** 서술 [Interim p68]
- System 기능만 서술. 첫 Step은 **Triggering actor의 입력**이고, 그 Actor는 UC Diagram의 활성화 Actor와 같아야 함 [예제-I p108–112]
- UC Diagram에서 해당 UC와 연결된 **모든 Actor가 언급**되어야 함
- 주요 시스템 동작(입력, 변환·계산, 출력) 기술. 다른 UC와 공유되는 데이터는 같은 이름 + `[공유 데이터 명]` 표기
- 입출력은 `EI명.항목명` 형식으로 쓰고, 이름은 구체적으로 쓴다 [예제-I p178, p198–201]

추가 규칙 (문장)
- 주어를 생략하지 않는 능동태로 쓰고, 각 문장에 Actor가 주어나 목적어로 나와야 한다. 예: "카드가 삽입된다" → "ATM사용자는 카드를 삽입한다" [Interim p70, p113].
- 개발자 기술 용어(트랜잭션, 스레드, DB, 자료구조, 파일 save/load, 소켓, IP, XML) 대신 도메인 용어를 쓴다 [Interim p69].
- **Flow에 설계 결정을 쓰지 않는다**: 앱·노드·컴포넌트·DB·캐시·프로토콜·패턴(Front Controller, ping/echo)·판정 알고리즘·응답시간 수치 [Interim p111; 예제-I p186–193].
- **Included UC는 base UC를 모른다.** 다른 UC 이름을 불필요하게 언급하지 않는다 [Interim p66, p113].
- include는 Flow 안의 step으로 표기한다(예: "1. 카드판독 유스케이스를 포함한다.") [Interim p80–82].
- extension point는 Flow의 해당 step 앞에 번호 없이 표시하고, extending UC에는 삽입 세그먼트를 쓴다 [Interim p76–77].
- Timer는 시간이 됐음을 알리기만 하고, 상태 수집과 판단은 System이 한다 [예제-I p187].
- "~하지 않는다"보다 "~한다"로 쓰고, 알림 수신자·내용, 분기 조건을 구체적으로 쓴다 [예제-I p199, p203, p206].
- 예외 시나리오는 시스템 내부 오류(메모리, DB 장애)보다 통제하기 어려운 **외부 EE 오류**를 중심으로 쓴다 [예제-I p172, p204].
- 다른 입력으로 시작하는 처리는 대안 흐름이 아니라 별도 UC로 다룬다 [예제-I p207].
- 장애 감지 UC는 가용성 QAS의 Source·Stimulus·Response와 일관되게 "탐지 정보 수집 → 판단 → 복구 → 보고"를 쓴다 [예제-I p194–195, p199].

표 양식 [양식 p15]

| 항목 | 내용 |
|---|---|
| UC name | |
| Pre-conditions | 조건1(이름): 조건 설명 |
| Flow of events (Main success flow) | 1, 2, 3… |
| Alternative or exceptional flow | A1: alternative 시나리오명 / E1: exceptional 시나리오명 |
| Post-conditions | 조건1(이름): 조건 설명 |

- 강의의 명세 항목에는 개요, 관련 액터, 우선순위, 비기능 요구사항도 있지만 인증 양식에는 없으므로 선택 사항이다 [Interim p63].

#### 3.2 Quality Attribute Scenario (QA별 1쪽 이내)

**3.2.1 QA Scenario List**
- QA가 시스템 경쟁력·사업적 우위 관점에서 의미 있게 선정되었는가
- System Feature 실현에 필요한 **모든 QA** 식별, **중요한 순서대로 QA-01부터** 배치
- QA Type이 올바르고 Title이 구체적일 것
- **Importance(I)**: stakeholder(특히 사용자) 관점에서 합의, **Difficulty(D)**: 개발자 관점에서 합의
- 관련 기능 요구사항이 Use Case로 연결될 것
- 표 양식: `ID | Title | Type | Priority(I, D) | Related Use Case | System Feature ID`
- 총 **5개** QA 명세 작성 (QA-01~QA-05)

추가 규칙
- QA Type은 ISO/IEC 25010의 주·부 특성 이름으로 쓴다. 2023판에서 Usability는 Interaction capability로 바뀌었고 Flexibility(Scalability 포함), Safety가 생겼다 [Interim p93–96]. 정확성은 Performance가 아니고, 장애 탐지 시간은 성능이 아니라 가용성이다 [예제-I p214, p216].
- Importance는 QA 간 trade-off가 생길 때 우선순위를 정하는 데 쓰며 비즈니스 측면에서 정한다 [Interim p100].
- SF와의 관계는 "관련 있다"가 아니라 "이 SF 때문에 이 QAS가 도출됐다"는 근거가 있어야 한다 [Interim p101].
- 정말 Top 5에 들 만큼 중요한지, 너무 협소하지 않은지 검토한다. **순서도 의미가 있어야 한다**(QA 충돌 시 기준) [Interim p110; Final p85].
- 가용성은 연계 시스템 고장만이 아니라 **우리 서버·DB 고장**도 고려한다 [Interim p110].
- 앱 UI 사용성 QAS는 피한다(앱 UI는 기본 설계 범위가 아님). 너무 쉬운 QAS도 피하고, 패턴·tactic을 적용할 설계 재료가 되는 QAS를 고른다 [Interim p114].
- QAS는 설계의 재료이자 평가 기준이다 [Final p85].

**3.2.2~3.2.6 QA-0x Title Scenario: 6요소 명세**

| 요소 | 작성 기준 |
|---|---|
| Description | 시나리오 간략 설명. **요약일 뿐**이고 실제 내용은 6요소에 나눠 배치 [Interim p110] |
| Source of Stimulus | Stimulus를 발생시키는 내·외부 존재. 성능·보안은 **입력 부하 규모**도 서술. Stimulus에 대해 유효한 Source여야 함 [Interim p106] |
| Stimulus | Artifact의 Response를 유발하는 이벤트. 실제 입력이 무엇인지 판단 가능하고 **객관적으로 만들어 낼 수 있을** 정도로 구체적 [Interim p106]. External Interface의 항목과 일관 (성능 예: 초당 1,000개 센서 데이터 / 변경용이성 예: 새로운 암호화 알고리즘 추가) |
| Artifact | **Runtime QA**(성능, 보안 등): Stimulus를 받아 Response를 만드는 주체 / **Development-time QA**(유지보수성 등): Response(수정, 테스트)의 **대상**. Artifact는 Stimulus의 대상이자 Response의 주체여야 함 [Interim p106] |
| Environment | Response가 발생하는 내·외부 상황. Stimulus에 대한 Response를 관찰하며 Measure 수치가 기대될 수 있는 구체적 환경(예: Stimulus 수신 당시 시스템 부하) [양식 p17]. Artifact의 조건과 Response·Measure의 조건을 씀 [Interim p106] |
| Response | Stimulus에 따른 동작·작업. 평가 시 관찰·판단 대상이 되는 동작·결과를 구체적으로 |
| Response Measure | Response를 관찰·분석해 충족 여부·수준을 결정할 수 있어야 함 [양식 p17]. Response와 **유형·수치 일관**. 측정 기준 / 목표치 / **목표치 설정 근거**(관련 SF·BG 측면) 포함 |

- 표 양식 예: `QA Type`, `Description`, `Source of Stimulus`, `Stimulus`, `Artifact`, `Environment`, `Response`, `Response Measure(측정 기준: stimulus 입력~response 완료 소요시간, 목표치: 평균 2초, 근거 서술)`
- Stimulus·Environment·Response·Measure 전체가 **System Feature 달성에 타당하고 충분**해야 함

추가 규칙
- **3장은 Requirement이지 Solution이 아니다.** QAS 안에서 특정 아키텍처(노드 분리, 재시도 방식 등)를 결정하지 않는다 [Interim p111].
- **측정 구간을 정확히** 쓴다. 예: "고객 앱 요청 시점부터 앱에 결과가 표시될 때까지", "서버 도착부터 서버 응답 송신까지" [Interim p110].
- 성능 Stimulus는 이벤트 도착과 그 부하(크기·빈도)를 쓰고, EI 설명의 값과 일치시킨다 [Interim p107; 예제-I p219].
- QA는 end-to-end, 사용자 수준 요구사항이다. Source와 Response는 외부 EE 관점으로 쓰고, 외부 구간 성능은 Environment나 EE·EI 설명에 적는다 [예제-I p220–225].
- Artifact에 내부 모듈·컴포넌트 이름을 쓰지 않는다(설계 전) [예제-I p228].
- Source 이름은 EE·Actor 이름과 같게 쓴다. Environment를 특수 상황으로만 한정하지 않는다 [예제-I p228, p230].
- 변경용이성은 Development-time과 Run-time을 구분해 Source·Response·Measure를 정한다. 변경용이성 Source는 개발자·관리자·운영자다 [Interim p109; 예제-I p232].

QA 유형별 작성 예시 [Interim p103–109]

| QA | Stimulus | Response | Measure | Environment |
|---|---|---|---|---|
| 성능 | 이벤트 도착(주기·확률 분포·부하) | 이벤트 처리 | latency, throughput, miss rate, jitter, 자원 사용률 | normal, peak, overload, degraded |
| 가용성 | fault 유형: crash, omission, incorrect timing, incorrect response | 탐지(기록·통보), 복구(degraded 운영, masking 등) | 가용률(%), 탐지 시간, 복구 시간, degraded 허용 시간 | 정상, startup, shutdown, repair 모드 |
| 변경용이성 | 기능 추가·변경·삭제 요청 | 변경·테스트·배포 | 영향받는 산출물의 수·크기, 공수 | design time, code freeze 전후, release 전후, 도구·인력 |

- 가용성의 Source에는 내부(node, network, platform SW, application SW)도 포함한다. Source별로 탐지할 fault 유형을 적는다 [Interim p103, p108; 예제-I p227–230].

---

### 2.4 Architectural Design Decision (QA별 반복: 4.1~4.5)

QA-01~05 각각에 대해 **Design Goal → Design Approach List → Decision** 순서로 작성. 제목은 "Design Decision for QA-01 [Title]" [Final p87].

#### Design Goal (0.5쪽 이내)
- QA를 다시 서술하지 말고, 달성을 막는 **세부·구체적 설계 이슈**로 구체화. 대응하는 QAS보다 상세해야 함 [Final p74]
- 서술한 Design Goal은 **Design Approach로 접근·달성**되어야 함 [양식 p19; Final p87]
- QA 유형별로 던질 질문

| QA | Goal 설정 시 던질 질문 |
|---|---|
| 성능 | Bottleneck은? 대규모 입력인가, 빈번한 입력인가, 처리 복잡도인가? |
| 가용성 | 어떤 상황에서, 얼마나 자주 fault가 발생? Fault 탐지가 어렵거나 느린 원인은? |
| 변경용이성 | 어떤 상황·빈도로 변경 요청 발생? 수용이 어렵거나 느린 원인은? |
| 정확성 | 저해 요인은 데이터 문제(부족, 노이즈, 오차)인가, 계산 로직의 부정확성인가? |
| 사용성 | 사용자를 불편하게 하는 입력은? 왜 반복 입력·실수가 많은가? |

추가 규칙
- Design Problem은 "서버가 1대뿐이면…"처럼 특정 설계를 가정한 문제가 아니라, 주어진 context·제약에서 생기는 위험 요인이다 [예제-F p8–9].
- 성능은 EE 수·EI 빈도·규모로 부하를 계산해 병목 자원을 지목한다. 변경용이성은 변경 항목과 반영 시점을 적는다 [예제-F p10–18].
- 하나의 DD에 여러 QA를 묶지 않는다. QA별·핵심 design problem별로 나눈다(예: 성능은 병목별, 가용성은 탐지와 복구) [예제-F p4–6].

#### Design Approach List (Approach별 2쪽 이내)
- 목표 QA를 달성할 수 있는 **주요·타당한 대안을 식별하고 비교** [양식 p20]
  - 적절한 예: Design Goal이 application process의 liveness 분석일 때 *ping/echo vs heartbeat* 비교 [양식 p19]
  - 부적절한 예: *ping/echo(crash 탐지) vs exception handling(incorrect response 탐지)* 비교 (해결하려는 문제가 서로 다름)
- 외부 연동 시스템·장치 및 사용자와의 인터페이스 방식은 **요구사항**이므로 Design Decision 대상이 아님 [양식 p19]. EE·EI는 설계 범위가 아니며 시스템 내부만 설계 [Final p76, p78]
- **학습한 패턴·전술(tactic) 적용** 중심. 플랫폼·프레임워크 비교·선택, component·interface 식별과 거리가 있는 알고리즘 선택은 다루지 않음 [양식 p20]
- 각 Approach 작성 기준
  - **Title**: 핵심 기법, 다른 DA와 차별성 명확
  - **설명**: 적절한 View(Structure / Behavior / Deployment)로 표현, 패턴·Tactics 적용을 **명시**. 각 DA 설명은 목표 Design Goal과 일관 [양식 p20]
  - **설계 구체성**: 일반론이 아니라 **이 시스템에 적용한 아키텍처 모습**. 실질적이고 세부적인 design 제시 [양식 p20; Final p73]

| 적용 설계 | 구체화해야 할 결정 |
|---|---|
| Layer 패턴 | Layer 수, 각 역할, Layer interface |
| Health check | ping/echo vs heartbeat의 **단순 비교보다** health check 수준(liveness, state consistency(invariant))에 대한 결정 [양식 p20] |
| Cache, Replication | 위치(노드 in-memory / 공용 DBMS), 보관 데이터, 동기화 시점·방법, 구조(key+value), 갱신 방법 [Final p77] |
| Passive redundancy | 동기화 대상 데이터, 주기, 비용 |
| Increase concurrency | thread pooling, scheduling, data race 대책(mutual exclusion) [Final p77] |
| Maintain multiple copies of computation | 단위 생성·제거, 통신·동기화, 데이터 공유와 보호 [Final p77] |

추가 규칙
- Goal을 달성하는 방안끼리만 비교한다. **목적이 다른 설계·패턴, 다른 유형의 패턴, 다른 Architecture View를 쓴 설계끼리 비교하지 않는다**(예: Gateway vs Adapter, Adapter vs Abstract Factory) [Final p76, p78; 예제-F p33–35].
- DA와 problem의 수준을 맞춘다(노드 fault vs 프로세스 fault, dev-time vs run-time, 요청량 vs 데이터 접근) [예제-F p22–27].
- 목표 QA를 달성할 수 없는 안(Pros가 없는 안, 목표 시간 안에 복구할 수 없는 cold spare 등)은 대안으로 내세우지 않는다 [예제-F p28–29].
- 유지보수성은 Structure View(컴포넌트·인터페이스)로 설계한다 [예제-F p30, p37].
- 대안이 하나뿐이고 그것을 선택해도 되지만 드문 경우다 [Final p75].
- DA는 텍스트보다 다이어그램으로 표현한다 [예제-F p76, p79].
- 참고(ADD 3.0 순서): Reference Architecture·Deployment Pattern으로 큰 그림 → 패턴으로 Primary Functionality 배치 → 다른 AD를 위한 Tactic 반영 [Final p65].
- Design Concept는 5가지다: Reference Architecture, Deployment Pattern, Architecture Style, Tactics, Externally Developed Components(COTS·프레임워크·플랫폼) [Final p60]. 단계별 기법: Top Level Design은 Reference architecture·Deployment pattern·Architectural pattern·Tactics·외부 개발 컴포넌트, Component Level Design은 Tactics·Design pattern [Final p63]. 외부 개발 컴포넌트는 Design Concept이지만, 플랫폼·프레임워크끼리 비교·선택하는 것은 Design Approach가 아니다(위 규칙).
- 분해(Decomposition) 결과는 AD를 만족해야 한다. 각 AD는 만족되었거나, 하위 요소 하나에 위임되었거나, 여러 하위 요소에 배분되어야 한다 [Final p66]. DA 설명과 5장 Component List에서 AD가 어느 컴포넌트로 갔는지 보이게 한다.
- 분해 전략: 기능, 품질 속성(변경 영향 국소화, 병렬성·통신량·병목 관리), Archetype(도메인 핵심 타입), 아키텍처 패턴(패턴이 정의하는 요소로 분해), Build-vs-buy, Product line(공통·가변 컴포넌트), 팀 배분 [Final p67–69].

#### Decision (1쪽 이내)

| 평가 관점 | 내용 |
|---|---|
| 분석의 타당성·구체성 | 각 DA의 장단점 분석이 타당하고 구체적이어야 함 [양식 p21] |
| 분석의 완전성 | 목표 QA 및 관련 AD 관점의 장단점 모두 제시 |
| 분석의 구체성 | 단순 사실이 아니라 기준(QA 등)에 **어떤 이유로 어느 정도 영향**을 주는지. 예: "오버헤드 존재 → 성능에 얼마나?", "복잡하다 → 유지보수성·비용에 얼마나?" |
| 차이점 중심 | DA 간 **공통점이 아니라 상대 대비 차이** |
| 선택의 타당성 | 분석 결과에 부합하는 DA 선택. QA당 DA 하나 선택 [Final p79] |
| 선택안의 단점 대책 | 위험성 분석(발생 가능성, 피해 규모). **수용할 수 없는 위험이면** 발생 가능성 낮추기·피해 규모 줄이기 방안을 설계에 반영 [양식 p21] |

표 양식 [양식 p21–22; Final p79–80]
- 열: `Quality Attribute(ID | Title) | Analysis(Pros/Cons) | Approach #1 | Approach #2 | …`. 선택안에 `(Selected)` 표시
- 행: QA-01~04 등 관련 QA와 "구축 및 운영 비용". 셀에는 `(+)`, `(++)`, `(-)`, `(--)`로 영향 정도를 적고 사유를 함께 씀. 영향이 없으면 "없음", "해당없음"
- 표 머리에 QA ID·Title과 CDA 이름(어떤 기법의 조합인지)을 적는다. CDA가 3개여도 되고, #1이 아닌 안을 선택해도 된다 [Final p79–80]

추가 규칙
- 선택 근거는 준수하는 설계 원칙으로 뒷받침하고, 위반하는 원칙이 있으면 이유를 설명한다. 원칙: Cohesion, Coupling, Extensibility, Functional Flexibility, Separation of concerns, Consistency [Final p70, p79].
- Pros·Cons에 "구현 난이도 낮음" 같은 단순 사실을 쓰지 말고, overhead가 얼마이며 QA에 영향을 주는 수준인지 정량화한다 [예제-F p83–84, p88–89].
- 표 행에 제약사항을 넣는 경우도 있다 [예제-F p82].

---

### 2.5 Architectural Design Description (제시된 다이어그램·표 양식만 작성)

#### 5.1 Structure View
- Deployment Model에서 **SW 컴포넌트가 배치되는 노드별**로 작성(SW가 없는 노드는 제외) [Final p92–93]
- 각 노드마다 **System Structure Model**(Simplified / Strict 버전)과 **Component List**를 둔다(5.1.N.1 / 5.1.N.2) [Final p92–93]. 양식 예시에는 관리 서버에만 Component List가 있다 [양식 p26]. 차이는 9절 ④
- 노드마다 layer 구성이 다를 수 있다(예: 제어 서버는 system interaction / business logic / device access) [Final p93]

Component·Interface 작성 기준

| 구분 | 기준 |
|---|---|
| Component | AD(기능·QA) 달성에 필요한 주요 컴포넌트 식별, **높은 응집도**(기능·변경·재사용 단위), 구현 방법·플랫폼·범위를 구체적으로, QA 달성에 맞는 **Multiplicity**, 많으면 Package로 grouping |
| Interface | Component 기능 명세, **ISP 충족**(Client별 인터페이스), **Provider 독립**(구현 방법·플랫폼 암시 금지), **Client 독립**(특정 Client 관점 기능 명세 금지) |
| 설계 기법 | QA에 맞는 아키텍처 패턴(유지보수성: Layer, Front controller, Gateway, Wrapper 등 / 성능: Master-slave 등) |
| 설계 전술 | Availability, Performance 등의 QA에 적절한 tactic 적용 [양식 p24] |
| Strict version | 각 Component의 **Port** 식별, 각 Port의 communication mechanism을 **stereotype**으로 명시 |
| Interface 명세 | Structure View에 Component Diagram과 함께 **Class Diagram으로 인터페이스 명세**를 그린다. `«interface»`마다 operation 이름·인자·반환 타입을 적고, 인자로 쓰는 타입은 `«enumeration»`·데이터 타입으로 정의한다. Behavior View의 message는 이 operation과 같아야 한다 [Final p20, p32–33, p45] |
| Multiplicity | Component뿐 아니라 **Port에도 multiplicity**를 붙일 수 있다(예: `OnlineService[1..5]`). 성능·가용성을 고려해 Component·Port multiplicity를 설계한다 [Final p15, p36] |

추가 규칙 (개념) [Final p15–31]
- Structure View에는 Component **Type**을 쓴다. Instance(`:C1`)는 Behavior View에서만 쓴다 [p8–9].
- Package는 namespace일 뿐이다. Component는 runtime instance이고 multiplicity를 가지며 port·connector로 통신한다 [p10].
- **Component는 구현, Interface는 명세**다. 좋은 예: `QuickSorting` 컴포넌트가 `ISort` 제공. 나쁜 예: `IQuickSort` [p17].
- «RMI», «socket», «REST» 같은 stereotype은 method call이 아닌 포트(주로 노드 간 통신)에만 붙인다 [p19].
- Assembly connector는 required → provided(ball-and-socket)로만, Delegation connector는 같은 종류의 interface·port 사이만 잇는다 [p20–21].
- Layer는 역할이 명확하고 역할에 맞는 컴포넌트만 두며, **layer 간 의존은 단방향**이다. 노드에 부여된 역할(기능·QA)을 컴포넌트에 반영한다 [p24].

추가 규칙 (평가 기준) [Final p36–42]
- UC·QA를 충족하는 컴포넌트를 모두 식별하고 책임을 명확히 한다.
- 규모: 너무 작으면 기능이 흩어지고(Scattered functionality, Shotgun surgery), 너무 크면 응집도가 낮아지고 결합도가 강해진다. 응집도는 기능 하나·변경 요인 하나, 결합도는 incoming이 강하면 ripple effect, outgoing이 강하면 독립성·재사용성 약화 [p29].
- 노드 간 통신에는 protocol을 표기하고 Deployment View와 일치시킨다 [p29].
- 인터페이스는 관련 operation만 담고(응집도), 이름이 기능을 나타내며 구현이 아니라 명세여야 한다 [p32].
- Operation 이름은 기능의 전체를 나타내고(outcome-revealing, implementation-free), 여러 인터페이스에 걸쳐 일관되며, 인자·반환 타입이 추상화된 명세여야 한다 [p32, p35].
- operation set이 같은 인터페이스는 하나로 합친다. 나쁜 예: IGateMonitor·ISignageMonitor·ICameraMonitor → 좋은 예: IMonitor [p34].

명명 규칙 [Final p37–38; 예제-F p219–221]

| 구분 | 규칙 |
|---|---|
| 공통 | 이름만 보고 역할(UC·QA)을 알 수 있게, 최종 결과를 동사를 포함해 씀. 구현 방법은 컴포넌트 이름에만 넣고 인터페이스 이름에는 동작 결과만 씀 |
| UI | Actor + UI, 또는 Actor + BL 대표명 + UI |
| Front Controller | BL 대표명 + FrontController |
| Business Logic | UC 관점의 동사. Controller·Handler·Service 같은 접미어는 피함 |
| Gateway | 외부 시스템·장치명 + Gateway. 여러 외부 대상을 같은 목적으로 접근하면 목적 + Gateway |
| DAC | 주요 데이터·엔티티명 + DAC |
| Wrapper | 감싸는 플랫폼 요소 + Wrapper |

통신 컴포넌트·Layer 규칙 [예제-F p136–155, p194–197]
- 사용자 입력은 UI, 다른 노드에서 오는 입력은 FrontController, 다른 노드로 나가는 출력은 외부 노드별 Gateway, DB 접근은 DAC, OS·플랫폼 접근은 Wrapper가 맡는다.
- UI는 상단, Gateway는 하단에 둔다. BL은 다른 노드와 직접 통신하지 않는다. 상향 통보는 Callback으로 한다.
- Port 수는 Communication Path 수와 맞아야 한다 [예제-F p136]. Provided·Required 방향은 Communication Path 방향과 일치해야 한다 [예제-F p224–240].
- Operation은 하나의 기능만 하고, Provider 관점 이름을 쓴다(send·request 같은 Client 관점 이름은 부적합). Command 연산과 Event 연산을 구분하고, 비동기는 Callback 인자를 쓴다 [예제-F p243–252].

Component List 표 양식: `Layer | Component | Component Responsibility | Provided Interfaces | Provided Interfaces 설명`

예시(Elevator 관리 서버)

| Layer | Component | Provided Interface |
|---|---|---|
| presentation | Elevator관리UI | N/A |
| business logic | Elevator관리 | IElevator관리 |
| business logic | ElevatorScheduler | IElevator선택 |
| system access | Elevator제어GW | IElevator제어 |
| data access | Elevator상태관리 | IElevator상태갱신, IElevator상태조회 |

#### 5.2 Behavior View
- Architectural Driver로 식별된 UC의 **realization(Sequence Diagram)** 정의. 제출 기준은 **Detailed UC 3개, QA 달성과 관련이 있을수록 좋음** [Final p94]. 양식 문구("각 use case")와의 관계는 9절 ②
- 체크 항목
  - UC 기능 구현에 필요한 **component instance를 lifeline**으로 정의
  - 각 instance의 **deployment target이 Deployment View의 node와 일치**
  - 각 message = receiver component의 **interface operation**
  - 기본 시나리오 + 주요 대안 시나리오를 message로 표현, `alt / opt / loop`로 구체화
  - 각 message의 **인자(parameter)** 제시 + interface 연산 인자와 일치
  - UC 간 `<<include>>`는 **Interaction Use**로 표현

추가 규칙
- 노드별 프레임으로 lifeline을 묶어 노드 정보를 표현한다 [Final p44–45].
- 대응 관계: Component ↔ Lifeline, Interface Operation ↔ Message, **Dependency ↔ Message 방향** [Final p46].
- fragment는 alt·opt·loop 외에 par·break·critical을 쓸 수 있고, guard는 `[ ]`로 쓴다 [Final p49–50]. guard는 먼저 판단할 수 있는 조건이어야 하고, 주기 동작은 loop가 아니라 Timer로 표현한다. Actor 동작을 fragment로 강제하지 않는다 [예제-F p264–273].
- 메시지에 번호(1.0, 1.1 …)와 인자·반환 타입을 쓰고(`선택(destFloor:int):int`), 다른 UC는 `ref` 프레임으로 참조한다. 노트로 QA·DD ID를 연결한다 [Final p51, p94].
- 관련된 모든 노드·컴포넌트를 표현하고, 인자 데이터를 실제로 확보할 수 있는지 확인한다 [예제-F p259, p275–280].
- 가용성 시퀀스에서 장애 노드가 복구 메시지를 받는 모순이 없어야 한다. 성능은 비동기·par·cache 등으로 overhead를 줄였는지 반영한다 [예제-F p283–295].

#### 5.3 Deployment View

**5.3.1 Deployment Model**
- Context·UC Diagram ↔ Infrastructure Diagram **일관성**: External entity·Actor의 존재·multiplicity, External interface·Association의 존재·방향·Protocol·multiplicity가 Communication Path로 이어짐 [양식 p29]
- **Node 설계**: 이름에 역할(기능·QA) 표현(구현 방법 이름은 피함), 각 instance의 역할 명시(Primary, Spare(Hot/Warm/Cold), DB Server Master-slave 등). 예: "2대(Primary 1대, Hot spare 1대)" [Final p57, p96]
- **Comm. Path 설계**: 필요성(메시지 전송과 일관), 방향(Client → Server), Multiplicity(동시에 유지하는 상대 노드 수), 상대가 N개면 **결정 동작 설계**(Load balancer, Broker, Client-side load balancing)
- **«execution environment»**: 노드의 QA를 고려한 SW 플랫폼 결정, **Protocol과 일관**(예: http → Server 쪽에 Web server)

추가 규칙
- Node stereotype 예: «application server», «mobile device», «embedded device». Execution environment 예: «OS», «database system», «web server», «web browser». 노드 속성은 tag로 적을 수 있다 [Final p53–55].
- 외부 노드는 «external system»·«external device»로 표기하고 multiplicity를 적는다. **모든 communication path에 protocol**을 표기한다 [Final p95].
- 서버가 1대뿐이면 down 시 대책이 있어야 한다. Load balancer는 같은 서비스를 하는 backend가 여럿일 때만 쓰고, primary가 1대면 primary + standby로 충분하다 [예제-F p115, p122–123]. 노드를 모두 Primary로 두고 LB로 나누기만 하면 Recoverability가 없다. 장애 노드를 빼는 것과 Spare가 넘겨받는 것은 다르다 [예제-F p122].

**5.3.2 Deployment Specification**
- Infrastructure model에 표시된 **각 노드별로** `Name | Description | Deployed BL Components` [양식 p30–31]
- Description: 노드가 기능·QA 측면에서 하는 **역할**을 구체적으로. 복수 multiplicity면 **각 instance 역할**과 **그렇게 구성한 근거** [양식 p31; Final p97]
- Deployed BL Components: 해당 노드에 배치되는 business logic 컴포넌트. **Structure View의 business logic layer 컴포넌트와 일치** [양식 p31]

| Name | Deployed BL Components(예시) |
|---|---|
| 관리자 PC | 없음 |
| Elevator 관리 서버 | Elevator관리, ElevatorScheduler |
| Elevator 제어 서버 | Elevator이동, Elevator상태관리 |
| Elevator DB 서버 | 없음 |

---

### 2.6 Epilogue (1쪽 이내)
- 6.1 소감, 더 연구해 볼 만한 주제, 특별하게 사용된 용어 등 [양식 p32]
- Final 작성안내에도 목차와 배점 외의 규칙은 없다 [Final p82, p86]

---

## 3. 일관성(Consistency) 체크포인트

| 출발 | 도착 | 일관성 내용 | 근거 |
|---|---|---|---|
| Stakeholder | Business Goal | BG는 이해관계자의 역할·애로사항과 부합 | 양식 p6 |
| Business Goal | System Feature | **모든 BG에 feature 존재**, Feature 중요도는 관련 BG와 일관 | 양식 p10, Interim p40 |
| System Feature | QA | QAS의 근거가 되는 특성이 SF에 드러남 | Interim p37–38, p101 |
| External Entity (Context) | Actor (UC Diagram) | 같은 대상, 같은 이름. Timer Actor는 예외 | 양식 p11, Interim p46 |
| External Interface | Association(UC) | 존재·방향(최초 제어) 일치 | 양식 p8, p11 |
| External Interface | UC Flow 입출력 | `EI명.항목명`으로 같은 항목 사용 | 예제-I p56–57, p178 |
| EE·EI 특성 | QA Stimulus·Environment | 부하 규모·빈도, 외부 품질 수준 일치 | 양식 p17, Interim p107 |
| System Feature | UC / QA | QA 목록에서 관련 UC, SF ID 연결 | 양식 p16 |
| UC Diagram | UC 명세 | Triggering actor = 첫 Step 주어, 연결된 모든 Actor 언급 | Interim p68, p113 |
| Response | Response Measure | 유형·수치 일관, 측정 구간 명시 | 양식 p17, Interim p110 |
| QA | Design Goal → Approach → Decision | 목표 QA의 장애 요인 → 해결 대안 → 장단점 분석 | 양식 p19–21 |
| Design Goal | Design Approach | Goal은 DA로 달성되고, DA 설명은 Goal과 일관 | 양식 p19–20 |
| UC | Sequence Diagram | 선택한 UC의 realization, lifeline·message가 component·interface와 일치 | 양식 p27–28, Final p94 |
| Message 인자 | Interface 연산 인자 | 같은 인자 | 양식 p28 |
| `<<include>>` | Interaction Use | include 관계를 Sequence에서 Interaction Use로 | 양식 p28 |
| Dependency | Message 방향 | 같은 방향 | Final p46 |
| Sequence의 lifeline | Deployment Node | 배치 대상 노드 일치 | 양식 p27 |
| External Interface·Association | Communication Path | 존재·방향·Protocol·multiplicity | 양식 p29 |
| Comm. Path | 메시지 전송 | 메시지가 오가는 곳에만 경로 존재 | 양식 p29 |
| «execution environment» | Protocol | 프로토콜에 맞는 실행 환경 | 양식 p30 |
| Structure의 BL layer 컴포넌트 | Deployed BL Components | 같은 컴포넌트 | 양식 p31 |
| 노드 간 통신 컴포넌트 | Deployment protocol | protocol 표기 일치 | Final p36 |

---

## 4. 분량·개수 제약 요약

| 항목 | 제한 |
|---|---|
| 1장 Project Overview | 2쪽 이내 |
| 2장 System Overview | 2쪽 이내 |
| Use Case 다이어그램 | UC 최대 20개 |
| Use Case 명세 | 중요성이 가장 높은 5개(UC-01~05), UC별 1쪽 이내 |
| QA Scenario | 총 5개(QA-01~05), QA별 1쪽 이내 |
| Design Goal | 0.5쪽 이내 |
| Design Approach | Approach별 2쪽 이내 |
| Decision | 1쪽 이내 |
| 5장 Architectural Design Description | 제시된 다이어그램·표 양식만 작성 |
| Behavior View | Detailed UC 3개 [Final p94] |
| Epilogue | 1쪽 이내 |

---

## 5. 작성 시 주의점 요약

1. **추상화 수준 구분**: Stakeholder 애로사항·BG·SF Title은 비즈니스 관점, UC·QA는 시스템 요구사항, 4~5장은 설계다(해석) [Interim p6, p20].
2. **3장은 요구사항**: UC Flow와 QAS에 설계 결정(노드 구성, 패턴, 재시도 방식, DB 등)을 쓰지 않는다 [Interim p111].
3. **구체성과 측정 가능성**: BG는 지표·목표치, QA는 Stimulus 부하·측정 구간·Measure 수치, Design Approach는 "이 시스템에 적용한 구체 구조".
4. **설계 대안은 같은 문제에 대한 비교**: 목적·유형·View가 다른 설계끼리 비교하지 않는다.
5. **학습한 패턴·전술 중심**: 프레임워크·플랫폼 선택과, 컴포넌트·인터페이스 식별과 거리가 있는 알고리즘 선택은 범위 밖이다.
6. **외부와의 인터페이스 방식은 요구사항**: 외부 시스템·장치·사용자와의 인터페이스 방식은 Design Decision이 아니다.
7. **단점 대책**: 선택한 DA의 단점은 위험성을 분석하고, 수용할 수 없으면 대책을 설계에 반영한다.
8. **ID 기반 추적성**: BG → SF → UC·QA → Design → View의 ID 연결을 유지한다. Traceability는 별도 배점 항목이다.

---

## 6. 원본 양식에서 확인된 특이사항

- 원본은 **양식 파일**이므로 `<작성 방법>` 블록은 안내문이다. 제출 시 삭제하라는 명시 지시는 양식에 없다.
- 다이어그램 예시는 PDF를 렌더링하면 확인할 수 있다. `<예시>` 위치는 p8, p12, p30, `<Simplified / Strict version>` 위치는 p24~26이다.
- 표 안의 `Elevator`, `주차장 번호 인식` 내용은 **작성 예시**일 뿐 본 과제(공공자전거 대여 시스템)의 내용이 아니다.
- 목차의 쪽 번호는 양식 기준이며 작성 후 갱신해야 한다. Elevator 예시 소제목은 5.1(5.1.1 관리 서버, 5.1.2 제어 서버)과 5.2(5.2.1 UC-01 Elevator관리, 5.2.2 UC-04 Elevator이동)에 있으므로 프로젝트에 맞게 바꾼다. 5.3은 일반 소제목(Deployment Model / Specification)이다.
- 5장은 "제시된 Diagram 및 표 양식만 작성"이라는 지침이 있으므로 자유 서술은 최소화한다.

---

## 7. 평가 배점과 제출 규칙

### 7.1 배점 (총 600점) [Interim p2–3; Final p82]

| 단계 | 배점 | 구성 |
|---|---|---|
| Interim (1~3장) | 180점 (30%) | 1장 10, 2장 10, UC Diagram 15, UC 명세 15, UC 다이어그램–명세 일치 10, **QAS 30**, Overall Traceability 10 |
| Final | 420점 | 4장 40%, 5장 35%(Structure 15, Behavior 10, Deployment 10), 3장 15%, Overall Traceability 10% (6장 Epilogue는 배점 없음) |

### 7.2 Final 보고서 작업 방법 [Final p83–84]
- **강사가 코멘트한 Interim 파일 위에서** Final 작업을 한다.
- 목차가 깨졌으면 복구한다. Ctrl-F 탐색 창에서 계층 목차가 보이고 이동이 되는지 확인한다.
- **Interim에 제출한 3장에서 바뀐 부분(Delta) 표시** [Final p83]: 메모(댓글) 기능으로 변화된 내용을 요약하고, 본문의 해당 부분을 형광펜으로 표시한다. 예: 메모 제목 "[Pre-Final] Use Case Diagram 수정", 항목별로 "Interim: … / Pre-Final: …"을 대비해 적는다.
- 그림은 고해상도로 문서에 embed하고 해상도를 점검한다.
- 그림 원본도 함께 제출한다. EA를 썼으면 `.eap` 또는 `.qea`, 다른 도구는 ppt·jpg·png 등.

### 7.3 제출 범위가 아닌 것 [Interim p10, p31, p112]
- Business Context Diagram, External Interface List, Constraint 절은 인증과제 제출 범위가 아니다. 분석용 사고 도구로만 쓴다.
- 중간 피드백 예제(예제-I)의 목차에는 이 항목들이 있지만 현재 양식 v4.2와 다르다 [예제-I 목차].

---

## 8. 이 과제에 적용할 때 참고

- 이 과제의 장별 원본은 `report/01-Project_Overview` ~ `report/06-Epilog`, 제출 문서는 `submissions/final/*.docx`다.
- 그림 원본·해상도 규칙(§7.2)의 이 과제 적용은 `guides/review_guide.md` §3.5를 따른다.
- 이 과제에서 이미 내린 결정과 리뷰 체크리스트는 `guides/review_guide.md`(3절 장별 체크리스트, 4절 지적 패턴, 7절 결정 사항, 8절 4~5장 감점 포인트)를 따른다.
- 강의가 공공자전거 사례를 직접 든 항목: 이해관계자 예 [Interim p13], BG 나쁜 예 [Interim p22], 거치대 개별 장치 EE와 고장 판별 범위 [Interim p27, p49, p53], 선·후행조건 나쁜 예 [Interim p66], 인터페이스 특성(대여·반납 빈도, 파손 판단 이미지 용량) [Interim p31–32].

---

## 9. 양식과 강의가 다른 부분

| 주제 | 양식 | 강의 | 이 가이드의 기준 |
|---|---|---|---|
| ① 선·후행조건의 미충족 동작 | "조건/상황의 충족여부 판단과 미충족 시의 동작은 시스템에 대한 요구사항", 표 형식 "조건1(이름): 조건설명, 미충족시 시스템동작설명" [양식 p14–15] | 조건 칸에 action을 쓰면 오류. 조건은 condition만, action은 Flow에 [Interim p66, p113] | 조건 칸에는 상태만 쓰고, 미충족 시 처리는 대안·예외 흐름에 쓴다. 미충족 동작도 요구사항이라는 양식의 취지는 흐름으로 충족한다 |
| ② Behavior View 개수 | "Architectural Driver로 식별된 각 use case에 대한 realization" [양식 p27] | "Detailed UC 3개에 대해 작성 (QA 달성과 관련이 있을수록 좋음)" [Final p94] | 제출 기준은 UC 3개. QA 달성과 관련이 큰 UC를 고른다 |
| ③ Health check 비교 | ping/echo vs heartbeat 비교는 적절한 예 [양식 p19], 단순 비교보다 health check 수준 결정 [양식 p20] | 같은 취지 [Final p89] | 두 기법을 비교하더라도 liveness·state consistency 수준 결정을 함께 다룬다 |
| ④ Component List 범위 | 관리 서버에만 Component List 예시(5.1.1.2) [양식 p26] | 노드마다 System Structure Model과 Component List(5.1.1.2, 5.1.2.2) [Final p92–93] | SW 컴포넌트가 배치되는 모든 노드에 Component List를 둔다 |
