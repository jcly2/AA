# 5장 Architectural Design Description 작성·검토 기준

> 문서 성격: 5장을 쓰고 검토할 때 따르는 규칙. 두 자료의 5장 관련 글과 그림을 대조해 정리했다(2026-12-13).
> 이 파일이 5장에 관해서는 `guides/report-template-analysis.md` §2.5보다 우선한다. 그 파일의 일부 쪽 번호(p8~p42 표기)는 작성안내 갱신 전 번호다.

## 0. 근거 자료

| 표기 | 자료 | 경로 | 5장 관련 쪽 |
|---|---|---|---|
| [양식] | 인증과제 보고서 양식 v4.2 | `references/template/2026 AA 인증과제-보고서-양식-v4.2.pdf` (`.docx`도 있음) | PDF 23~31쪽 |
| [안내 pN] | 11월 Final 리포트 작성안내 (updated) | `references/lectures/feedback/2026 AA 11월 Final 리포트 작성안내 updated.pdf` | 15~17, 20~57, 82, 91~97쪽 |

- 쪽 번호는 PDF 쪽 순서(1부터)다. 작성안내의 텍스트판은 `guides/2026 AA 11월 Final 리포트 작성안내.md`이며 같은 번호를 쓴다.
- 양식 그림 7장(Structure 4, Behavior 2, Deployment 1)은 docx의 이미지로 확인했다. 작성안내 그림은 텍스트판의 그림 설명과, 21~42쪽·52~57쪽 화면 확인으로 정리했다.
- 두 자료가 다르면 3절에 적고, 이 과제에서 따를 기준을 함께 적는다.

## 1. 5장 공통

- 양식 5장 제목: "Architectural Design Description (**제시된 Diagram 및 표 양식만 작성**)". 자유 서술은 최소로 한다.
- 절 구성 [양식, 안내 p91]: 5.1 Structure View, 5.2 Behavior View, 5.3 Deployment View(5.3.1 Deployment Model, 5.3.2 Deployment Specification).
- 배점 [안내 p82]: 5장 35% = Structure View 15, Behavior View 10, Deployment View 10.
- 그림은 해상도 높게 embed하고 원본 파일도 제출한다 [안내 p83].

## 2. 절별 규칙

### 2.1 Structure View (5.1)

#### 범위와 구성

| 규칙 | 근거 |
|---|---|
| Deployment model에 표시된 노드 중 **SW 컴포넌트가 배치되는 노드마다** 작성한다 | [양식], [안내 p92] |
| 노드마다 **System Structure Model**(Simplified version, Strict version)과 **Component List**를 둔다 (예: 5.1.1 Elevator 관리 서버 → 5.1.1.1 System Structure Model, 5.1.1.2 Component List) | [양식], [안내 p92–93] |
| Component List 열: `Layer \| Component \| Component Responsibility \| Provided Interfaces \| Provided Interfaces 설명`. 제공 인터페이스가 없으면 N/A, 인터페이스가 여럿이면 행을 나눈다 | [양식] |
| UML **Component Type**으로 그린다. 인스턴스(`:C1`, `lib1:Catalog`)는 Behavior View에서만 쓴다 | [안내 p15–16] |
| Package는 namespace일 뿐이다. Component는 runtime instance가 있고 여러 인스턴스를 가지며 Port/connector로 통신한다 | [안내 p17] |

#### 양식 체크리스트 (System Structure Model `<작성 방법>`)

| 구분 | 점검 항목 |
|---|---|
| Component | 시스템의 AD(기능·QA)를 달성하는 데 필요한 주요 Component를 식별했는가 |
| | 각 컴포넌트의 응집도가 높은가. 즉 기능·변경·재사용 단위가 될 수 있는가 |
| | Provided Interface를 구현하는 특정 구현 방법·플랫폼·기능 범위를 구체적으로 표현했는가 |
| | QA(성능, 가용성 등) 달성에 필요한 적절한 **Multiplicity**를 정의했는가 |
| | 컴포넌트가 많으면 Package로 타당하게 grouping했는가 |
| Interface | Component가 구현하는 기능의 명세를 정의하는가 |
| | 각 Provided Interface가 **ISP**를 충족하는가. 즉 Client별로 정의했는가 |
| | **Provider에 독립적**인가. 구현 방법·플랫폼·기능 범위를 암시하지 않는 일반 용어로 쓴다 |
| | **Client에 독립적**인가. 특정 Client 관점에서 필요한 기능을 명세하지 않는다 |
| 설계 기법 | QA 달성에 필요한 architecture pattern을 적절히 적용했는가 (유지보수성: Layer, Front controller, Gateway, Wrapper / 성능: Master-slave 등) |
| Tactic | Availability, Performance 등에 적절한 설계 전술을 적용했는가 |
| Strict version | 각 Component의 **Port**를 명확히 식별했는가 |
| | 각 Port의 **communication mechanism을 stereotype으로** 명시했는가 |

#### 작성안내의 추가 규칙

| 주제 | 규칙 | 근거 |
|---|---|---|
| 컴포넌트 식별 | 노드별로 식별하고, 노드에 부여한 역할(기능·QA)을 반영한다 | [안내 p31] |
| Layer | 각 layer의 역할이 명확하고, 역할에 맞는 컴포넌트만 둔다. layer 간 의존은 **단방향** | [안내 p31] |
| 패턴 | Front Controller, UI(MVC, MVP), Façade, Pipe-and-filter, Master-slave, DAC, Gateway, Wrapper 등 | [안내 p31] |
| Port | 상호작용 지점. method call, RPC, Web service, data stream, 공유 메모리, message passing 등 | [안내 p25] |
| Port stereotype | **일반 method call/return이 아닌 Port에만** stereotype을 붙인다. 주로 노드 간 통신 Port다 (예: «socket», «REST», «RMI») | [안내 p26] |
| Assembly connector | required interface → provided interface로만 잇는다(ball-and-socket) | [안내 p27] |
| Delegation connector | 컴포넌트 외부 계약과 내부 실현을 잇는다. 같은 종류의 interface·port 사이만 | [안내 p28] |
| 규모·응집·결합 | 너무 작으면 Scattered functionality·Shotgun surgery, 너무 크면 낮은 응집·강한 결합. 기능 하나·변경 요인 하나. incoming 결합이 강하면 ripple effect, outgoing이 강하면 독립성·재사용성 약화 | [안내 p36] |
| Multiplicity | **Component·Port Multiplicity**를 성능·가용성을 고려해 설계한다 | [안내 p36] |
| 노드 간 통신 | Inter-node 통신은 **protocol을 표현**하고 Deployment View와 일관되게 한다 | [안내 p36] |
| Interface 명세 | 예시 그림(Elevator 관리·제어 서버)은 컴포넌트 다이어그램 옆에 `«interface»` 상자로 operation(이름·인자·반환 타입)과 `«enumeration»`을 그린다 | [안내 p20, p32–33] |

명명 지침 [안내 p37–38]

| 유형 | 이름 |
|---|---|
| 공통 | 이름만으로 역할(UC/QA)을 알 수 있게, 최종 결과를 동사를 포함해 쓴다. 구현 방법은 컴포넌트 이름에는 써도 되지만 인터페이스 이름에는 동작 결과만 쓴다 |
| UI | Actor + UI, 또는 Actor + BL 대표 이름 + UI |
| Front Controller | BL 대표 이름 + FrontController |
| Business Logic | UC 관점의 제공 기능 동사. Controller·Handler·Service 접미어는 피한다 |
| Gateway | 외부 시스템·장치 + Gateway. 여러 대상에 같은 목적으로 접근하면 목적 + Gateway |
| DAC | 관리하는 주요 데이터·엔티티 + DAC |
| Wrapper | 감싸는 플랫폼 요소·기능 + Wrapper |

Interface·Operation 평가 기준 [안내 p39–42]
- Interface는 관련 operation만 담는다(응집도, ISP). 쓰지 않는 operation에 Client가 의존하지 않게 나눈다.
- Interface 이름은 기능을 명확히, 구현이 아니라 명세를, Client에 독립적으로 나타낸다. 컴포넌트는 구현, 인터페이스는 명세다(QuickSorting이 ISort 제공) [안내 p24].
- operation set이 같은 인터페이스는 하나로 합친다(IGateMonitor·ISignageMonitor·ICameraMonitor → IMonitor).
- Operation 이름은 기능의 전체를, 구현이 아니라 명세를(outcome-revealing, implementation free) 나타내고, 여러 Interface에서 일관된다.
- Operation 인자·반환 타입을 올바르게, 구현이 아니라 명세(data·implementation abstraction)로 정의한다.

#### 양식 그림에서 보이는 표기 (Elevator 관리 서버·제어 서버)

| 항목 | Simplified version | Strict version |
|---|---|---|
| Layer | «layer» 탭 묶음과 layer 간 점선 의존 화살표 | 같음 |
| 연결 | 맞물린 ball-socket과 인터페이스 이름 | 요구 Port의 socket → 점선 화살표 → 제공 쪽 ball |
| Port | 없음 | 경계의 작은 사각형. 이름은 `p관리: IElevator관리`, `r상태갱신`처럼 p(제공)/r(요구) + 이름 |
| Port stereotype | 없음 | 노드 밖으로 나가는 Port에만 (`«socket» r제어`, 제어 서버의 `«socket» p: IElevatorController`) |
| Multiplicity | 컴포넌트 안 `{Elevator 수}` | 컴포넌트 `{Elevator 수}`, Port `r제어[1..Elevator 수]` |
| 노드 밖 인터페이스 | 아래쪽 끝 socket(IElevatorController), 위쪽 끝 ball | 같음 |
| «interface» 상자 | 없음 | 없음 |
| Layer 구성 | 관리 서버: presentation / business logic / system access / data access | 제어 서버: system interaction / business logic / device access / «sidecar» shared data access. 노드마다 layer 구성이 다를 수 있다 |

### 2.2 Behavior View (5.2)

양식 체크리스트 (`<작성 방법>`)
- 주요 기능 요구사항의 realization이 정의되었는가. 즉 Architectural driver로 식별된 각 use case의 realization이 있는가.
- UC 기능에 필요한 **component instance를 lifeline**으로 정의했는가.
- 각 component instance의 **deployment target이 Deployment view의 node와 일치**하는가.
- 각 message가 **receiver component의 interface operation**인가.
- UC 기본 시나리오와 주요 대안 시나리오의 동작을 message로 표현하고, **alt, opt, loop** 등으로 구체화했는가.
- 각 Message의 **인자**를 제시했고, 그 인자가 해당 interface 연산의 인자와 일치하는가.
- UC 간 «include»를 **Interaction Use**로 표현했는가.

작성안내의 추가 규칙

| 주제 | 규칙 | 근거 |
|---|---|---|
| 개수 | **Detailed UC 3개**에 대해 작성. QA 달성과 관련이 있을수록 좋다 | [안내 p94] |
| 노드 정보 | lifeline 위에 노드 구획(`:Elevator 관리 서버`)을 둔다 | [안내 p44] |
| 대응 관계 | Component ↔ Lifeline, Interface Operation ↔ Message, **Dependency ↔ Message 방향** | [안내 p45–46] |
| Lifeline | Structure View 컴포넌트의 인스턴스(`c1: Component1`) | [안내 p45] |
| Combined fragment | alt, opt, loop, par, break, critical. 각 operand에 `[guard]` | [안내 p49–50] |
| 노트 | 관련 QA·DD ID를 노트로 연결할 수 있다 | [안내 p51] |

양식 그림에서 보이는 표기 (UC-01 Elevator관리, UC-04 Elevator이동)
- 노드 구획 제목은 `:노드 이름`, Actor는 `:관리자`, lifeline은 `:컴포넌트 이름`.
- 메시지에 번호(1.0, 1.1, …)와 operation·타입 있는 인자·반환을 쓴다: `1.1 엘리베이터배정(destFloor: int): int`.
- 반환은 점선 화살표와 값(`1.5 :selectedElevatorId`), 노드 간 호출도 같은 operation 형식.
- 다른 UC는 `ref UC-04 Elevator 이동 Behavior Model`로 가리키고, 그 UC는 따로 그린다(진입은 diagram gate).
- self call로 내부 단계(`1.4 선택(status: Status[]): int`)를 보인다.
- loop 안에 alt를 넣고 guard(`[목적지 존재]`, `[else]`)를 쓴다.

### 2.3 Deployment View (5.3)

#### 5.3.1 Deployment Model

양식 체크리스트 (`<작성 방법>`)

| 구분 | 점검 항목 |
|---|---|
| Context/UC Diagram ↔ Infrastructure Diagram 일관성 | External entity·Actor의 존재·multiplicity가 external entity로 표현됨 |
| | External interface·Association의 존재·방향·Protocol·multiplicity가 Comm. Path의 존재·방향·Protocol·multiplicity와 같음 |
| Node 설계 | 노드 이름이 노드의 역할(기능/QA)을 표현 |
| | 각 노드 Instance의 역할 명시: Primary, Spare(Hot, Warm, Cold), DB Server Master-slave 등 |
| Comm. Path 설계 | 필요성: 상대 노드와의 communication(message 전송)과 일관 |
| | 방향: Client → Server |
| | Multiplicity: 동시에 몇 개의 상대 노드와 경로를 유지하는가. 상대가 N개면 메시지 상대 결정 동작 설계(Load balancer, Broker, Client-side load balancing) |
| «execution environment» 설계 | 노드에 요구되는 QA(성능, 가용성, 신뢰성 등)를 고려한 SW 플랫폼 결정 |
| | Comm. Path의 Protocol과 일관 (예: http면 Server 쪽 «execution environment»는 Web server) |

작성안내의 추가 규칙

| 주제 | 규칙 | 근거 |
|---|---|---|
| 설계 요소 | Node, Execution Environment, Communication Path (그림 예시에는 «artifact»도 있음) | [안내 p52] |
| Node stereotype | «application server», «client workstation», «mobile device», «embedded device» 등 | [안내 p53] |
| Execution environment | «OS», «workflow engine», «database system», «J2EE container», «web server», «web browser» 등. 중첩 가능(«device» ⊃ «OS» ⊃ «JSP server» ⊃ «web archive») | [안내 p54] |
| Node 속성 | tag로 적을 수 있다(`{model=…, os=…, cpu=…, memory=…}`) | [안내 p55] |
| Comm. Path | multiplicity(`1..3 — 1..2`), «ethernet» 1000BASE-T, «protocol» TCP/IP 등으로 표기 | [안내 p56] |
| QA 정보 | **multiplicity와 역할 등 QA에 중요한 정보를 기재**. 예: `{2대(Primary 1대, Hot spare 1대)}` | [안내 p57, p95] |
| 노드 이름 | **노드의 역할이 이름으로 표현**되어야 함. 예: `Elevator 제어 서버 {N(Elevator 수)대}` | [안내 p57] |
| 외부 노드 | «external system», «external device»와 수(`{N개}`)를 적는다 | [안내 p57, 양식 그림] |

양식 그림에서 보이는 표기 (Elevator 예시)
- 노드는 입체 상자, 이름 아래 `{2대(Primary 1대, Hot spare 1대)}`, `{N(Elevator 수)대}`.
- 노드 안에 «executionEnvironment»(Tomcat → JRE, MariaDB → RedHat, HTML5 Browser, Ubuntu)와 점선 의존.
- 경로는 화살표(Client → Server)와 protocol 라벨(HTTP, TCP/IP, gRPC, Modbus TCP), 필요한 곳에 multiplicity(`*`).
- 외부는 «external system» 원격관제시스템, «external device» ArrivalSensor `{N*F개}`, ElevatorMotor `{N개}`.
- 양식 예시에는 «artifact»가 없다.

#### 5.3.2 Deployment Specification

| 규칙 | 근거 |
|---|---|
| Infrastructure model에 표시된 **각 노드별로** 기술한다. 표: `Name \| Description \| Deployed BL Components` | [양식], [안내 p95, p97] |
| Description은 구체적으로, 각 노드가 **기능/QA 측면에서 어떤 역할**을 하는지 쓴다 | [양식], [안내 p97] |
| Multiplicity가 복수이면 **각 Instance의 역할**을 명확히 쓰고, **왜 그렇게 구성했는지** 쓴다 | [양식], [안내 p97] |
| Deployed BL Components: 노드에 배치되는 컴포넌트 중 business logic 컴포넌트를 나열. **Structure View의 business logic layer 컴포넌트와 일치** | [양식], [안내 p97] |
| SW 컴포넌트가 없는 노드(관리자 PC, DB 서버)도 행을 두고 "없음"으로 쓴다 | [양식 예시] |

## 3. 두 자료가 다른 점과 이 과제의 기준

| 주제 | 양식 | 작성안내 | 이 과제의 기준 |
|---|---|---|---|
| Behavior View 개수 | Architectural driver로 식별된 **각 UC** | **Detailed UC 3개**, QA 관련이 클수록 좋음 [p94] | 결정(12-14): 명세 UC-01~05를 모두 그리고(UC-01은 반납 확정·파손 점검·재투입 3장, UC-04는 UC-05의 ref), 흐름에 드러나지 않는 QA-02 노드 장애 처리를 따로 그린다. Behavior View 첫머리에 QA 달성과 직접 관련된 UC 3개(UC-01·03·05)를 먼저 밝힌다 |
| «interface» operation 정의 | 그림에 없음 (operation은 Component List 설명) | 예시 그림에 «interface» 상자 [p32–33] | 결정(12-12): Simplified 그림의 «interface» 상자를 지웠다. operation은 Component List "Provided Interfaces 설명"에 `· operation(인자: 타입): 반환`으로만 적고, Sequence message와 이름·인자를 같게 한다 |
| «artifact» | Deployment 예시에 없음 | Deployment View 설명 그림에 있음 [p52] | 둘 다 허용으로 본다. 현재 5장은 BL 컴포넌트별 «artifact»를 그린다 |
| Component List 범위 | 예시는 관리 서버에만 | 노드마다 [p92–93] | 노드마다 둔다 |
| Port Multiplicity | Strict 예시에 `r제어[1..Elevator 수]` | Component/Port Multiplicity 설계 [p36] | 현재는 노드 밖 Port에만 `[n]`. 노드 안 Port에도 필요한지 검토 |

## 4. 검토 시 확인할 것 (현재 5장 기준)

1. **"제시된 Diagram 및 표 양식만 작성"**: 노드마다 있는 설계 기법·Multiplicity 문단, 긴 범례, Behavior의 설명 문단이 이 규칙에 맞는지 본다. (12-14 결정: 서술 문단은 유지하고 범례만 기호 중심으로 줄인다. review_guide.md 7절)
2. **Structure ↔ Deployment**: Port stereotype의 protocol이 Deployment 경로의 protocol과 같은지, Deployed BL Components가 business logic layer 컴포넌트와 같은지 본다.
3. **Structure ↔ Behavior**: lifeline이 Structure View 컴포넌트와 같은지, message가 Component List의 operation·인자와 같은지, 메시지 방향이 의존 방향과 같은지 본다.
4. **Behavior 표기**: 메시지 번호, 타입 있는 인자·반환, 반환 점선, 노드 구획, «include»의 ref를 본다.
5. **Deployment ↔ 2장 Context**: 외부 entity와 multiplicity, 외부 인터페이스의 방향·protocol이 경로와 같은지 본다.
6. **4장과의 일관성**: 4장 노드 표·그림 4-1·그림 4-25의 노드와 컴포넌트가 5장에 빠짐없이 있는지 본다.
