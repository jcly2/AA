# Final Report 작성 가이드

중앙대학교 소프트웨어학부 이찬근 교수

> 원본: `references/lectures/feedback/2026 AA 11월 Final 리포트 작성안내 updated.pdf` (슬라이드 98장, 2026-12-07 갱신). 갱신본에서 1장에 SEI 뷰 설명 7장(p.8–14)이 추가되어 그 뒤 페이지 번호가 7씩 밀렸다. 그림은 본문 설명으로 대신하고, 표는 Markdown 표로 옮겼다. 각 절 제목 옆 `(p.N)`은 PDF 페이지 순서(1부터)이며, 슬라이드 하단에 인쇄된 번호와는 다르다. `guides/report-template-analysis.md`의 `[Final pN]` 표기와 같은 기준이다.

## Index (p.2)

1. Views and Viewpoints
2. Top-level Design Views
3. Architectural Design Techniques
4. Architectural Design Decisions
5. Writing Final Report

## Where We Are Now (p.3)

> 그림: Software architecture life-cycle activities (FIGURE 1.1)
> Architectural Requirements → Architectural Design → Architectural Documentation → (Architectural Evaluation / Architectural Implementation). Evaluation은 다시 Requirements로 피드백된다.

- **AA CEP (인증과제)** 범위: Architectural Requirements ~ Architectural Documentation
- **CEP AD 1~3장**: Architectural Requirements
- **CEP AD 4~5장**: Architectural Design (이번 Final 범위)

---

# 1. Views and Viewpoints

## Software Architecture (p.5)

> "The **software architecture** of a system is **the set of structures** needed to **reason about the system**, which comprise *software elements*, *relations* among them, and *properties* of both."
> — *Software Architecture in Practice*, 4th ed. (Bass, Clements, Kazman)

- reason about the system → Functionalities, Qualities
- the set of structures → Views: Static Structure, Behavior, …
- software elements / relations / properties → Depends on View

## Viewpoints and Views (p.6)

- **Viewpoint**
  - a perspective or an aspect from which the system is viewed at architectural level
  - frames the concerns for stakeholders
  - establishes the conventions on its view
    - constructing, interpreting, and analyzing the view
    - language, notations, model kinds, design rules, modelling methods, analysis techniques, etc.
- **View**
  - representation of a set of system elements and the relations between them
  - addresses one or more concerns
  - governed by its viewpoint

**Modern systems are more than complex enough to make it difficult to grasp them all as a single structure → No single view accurately represents the system**

## Architectural Design (p.7)

- 왼쪽 그림: Views in our AA CEP architecture document — **Structure View**(컴포넌트 다이어그램), **Behavior View**(시퀀스 다이어그램), **Deployment View**(Web Client ↔ App. Server, TCP/IP, artifact와 execution environment)
- 오른쪽 그림: A conceptual model of an architecture description (ISO/IEC/IEEE 42010:2011)
  - System-of-Interest, Stakeholder, Concern, Architecture, Architecture Description, Architecture Viewpoint, Architecture View, Model Kind, Architecture Model, Architecture Rationale, Correspondence, Correspondence Rule 사이의 관계 (Viewpoint governs View, Model Kind governs Architecture Model, View addresses Concern 등)

## SEI's Architecture View (p.8)

| View | Description |
|---|---|
| **Module view** | implementation elements that exist at **development time**, like modules and classes |
| **Component & Connector view** | dynamic elements that exist at **run-time**, like processes and threads |
| **Allocation view** | 1) the mapping of implementation elements to an artifact<br>2) the mapping of the artifact to an execution environment in the computing platform |

## Module View (p.9)

- A module is an implementation unit that provides a coherent set of responsibilities.
- A module might take the form of a class, a collection of classes, a layer, an aspect, or any decomposition of the implementation unit
- Relevant patterns: layer pattern

> 그림: Module 간 관계 세 가지
> - **Is-part-of relation**: 패키지 `com.sun.ebank.web` 안에 하위 패키지 `com.sun.ebank.web.taglib`와 `Dispatcher`, `ContextListener`가 들어 있다.
> - **Depends-on relation**: `Dispatcher` → `BeanManager` (점선 화살표, `«use»`)
> - **Is-a relation**: `CheckingAccount`, `SavingsAccount` → `Account` (일반화), `AdminAccountView` → `«interface» Observer` (실현)

## Component & Connector View (p.10)

- Component-and-connector views show
  - <u>the elements that have some runtime presence</u>, such as processes/threads, objects, clients, servers, and data stores.
  - <u>the pathways of interaction</u>, such as communication links and protocols, information flows, and access to shared storage
- Relevant patterns: Broker, Service-oriented architecture (SOA), Client-server, or Publish-subscribe, …

> 그림: 같은 Publish-subscribe 구조를 두 스타일로 그림
> - **Message bus style**: C1, C2가 버스에 이벤트를 올리고 C3, C4, C5가 버스에서 받는다.
> - **Hub-and-spoke style**: C1~C5가 각자 Port로 가운데 `Event Dispatcher`에 연결된다.
> - Key: Event producer/consumer(사각형), Dispatcher(타원), Publish-subscribe(이중선), Announce-notify(실선), Port(검은 사각형)

## Module View vs C&C View (p.11)

- The **implementation units shown in module views** have a mapping to **components that execute at runtime**

Example: a simple system that
- accepts a stream of characters as input and
- produces a new stream of characters identical to the original but with uppercase and lowercase characters alternating

> 그림:
> - **C&C View** (Pipe-and-Filter): `Split` → `To-upper`, `To-lower` → `Merge`. Filter 사이를 Pipe로 잇고 각 Filter에 Port가 있다.
> - **Module View**: `main`이 `split`, `to_lower`, `to_upper`, `merge`를 쓰고(uses), 이 네 모듈은 다시 `config`와 `stdio`를 쓴다.

## Allocation View — Install View (p.12)

- Allocation views describe the **mapping of software units to elements of an environment** in which the software executes
- <u>**Install view**</u> describes the <u>mapping of **modules** to an **artifact**</u> in the production environment

> 그림: `DukesBankApp.ear` 안에 `account-ejb.jar`(AccountControllerEJB, AccountEJB), `customer-ejb.jar`(CustomerControllerEJB, CustomerEJB), `tx-ejb.jar`(TxControllerEJB, TxEJB), `web-client.war`(Dispatcher(servlet), JSPs, WebMessages.properties, .tld files, .gif and .html files, struts.jar)가 들어 있고, 따로 `app-client.jar`(BankAdmin, AdminMessages.properties)가 있다.
> Key: JAR file, File, Web component, EJB, Java application

## Allocation View — Deployment View (p.13)

- <u>**Deployment view**</u> describes the <u>mapping of **artifacts to the execution environment**</u> of the computing platform

> 그림 (Notation: UML):
> - `Internet user PC` [*] —`«internet»`— [1] `«Win server» Application server`
> - `«Win desktop» Admin user PC` [1] —`«intranet»`— [1] `«Win server» Application server`
> - `«Win server» Application server` —`«intranet»`— `«linux server» Database server`
> - Application server 안에 `«execution environment» :WebSphere`
> - `«artifact» EnterpriseWebApp.ear` —`«deploy»`→ `:WebSphere`
> - `«artifact» app-client.jar` —`«deploy»`→ Admin user PC

## View Comparison (p.14)

| SEI's Views | | AA's Views | |
|---|---|---|---|
| Module View | | **Structure View** (using UML **component type**) | |
| Component and Connector View | | - | |
| | | **Behavior View** | |
| Allocation View | Install View | Deployment View | Artifact Definition Model |
| Allocation View | Deployment View | Deployment View | **Artifact Deployment Model** |

- AA의 Structure View는 SEI의 Module View에 해당하며, UML **component type**(인스턴스가 아님)으로 그린다.
- SEI의 C&C View에 대응하는 AA 뷰는 없다. Behavior View는 AA에만 있다.
- AA의 Deployment View는 SEI의 Allocation View에 해당한다. Install View는 Artifact Definition Model, Deployment View는 Artifact Deployment Model에 대응한다(슬라이드에서는 Artifact Deployment Model이 강조색).

## UML Component Type (Use this in Structure View) (p.15)

| Design Element | Description |
|---|---|
| **Component** | A component represents a modular part of a system whose behavior is defined by interfaces |
| **Port** | A port specifies an interaction point through which communications take place (may include multiplicity) |
| **Interface** | An interface declares of a set of coherent public features and obligations |
| Package (for Grouping) | Package is a namespace used to group together elements that are semantically related and might change together. |

> 그림 예시: `SearchEngine` 컴포넌트(searchPort, 제공 인터페이스 ProductSearch), `«server» Catalog`(AdminService, OnlineService[1..5], DataAccess 포트), Component1~3 간 연결

## UML Component Instance (Do not use this in Structure View) (p.16)

- Distinguished by use of ':'
  - Example of named component: "lib1:Catalog"
  - Example of anonymous component: ":Catalog"
- Show ports
  - Should be consistent with type
  - Multiple ports of the same type
- We are using Component Instance (in simpler form) in Behavior View (`:C1`, `:C2`, `:C3` 라이프라인)

## Package vs. Module vs. Component (p.17)

| | Package | Module | Component |
|---|---|---|---|
| Role | namespace | Functional Implementation | Functional Implementation |
| Runtime instance | No | No | Yes |
| Multiple instances | No | No | Yes |
| Encapsulation | No | Yes | Yes |
| Communicates via | X | interface | Port/connector |

*Just enough software architecture – A risk driven approach (2010)*

---

# 2. Top-level Design Views

## Top-level Design (p.19)

- **System Context Model**(System)을 **Architectural Drivers**(Use Case, QA Scenario, Constraint)에 따라 **Decomposition**
- **Top-level Design Results**: 컴포넌트 다이어그램(Structure), 시퀀스 다이어그램(Behavior), 배포 다이어그램(Deployment)

## Top-level Design Views in AA CEP document (p.20)

| View | Design Elements | UML Diagram |
|---|---|---|
| Structure View | Component with Port, Interface | Component Diagram, Class Diagram |
| Behavior View | Lifeline and Message | Sequence Diagram |
| Deployment View | Node, Artifact, Execution Environment, Communication Path | Deployment Diagram |

## Structure View (p.21)

| Design Element | Description |
|---|---|
| Component | A component represents a modular part of a system whose behavior is defined by interfaces |
| Port | A port specifies an interaction point through which communications take place |
| Interface | An interface declares of a set of coherent public features and obligations |
| Package | Package is a namespace used to group together elements that are semantically related and might change together. |

> 그림 예시: `SearchEngine`(searchPort – ProductSearch), `Library Services`(searchPort – SearchBooks, SearchVideo 제공 / Inventory 요구)

## Component (p.22)

- **Definition**
  - a **unit of composition** with **contractually specified interfaces** and **explicit context dependencies only**
  - component can be deployed independently and is subject to composition by third parties
- **Component**
  - has particular <u>responsibilities</u> and **(보고서에서 Naming 중요!)**
  - exposes <u>well-defined interfaces (Provided/Required)</u> that allow it to be connected to other elements.
- 컴포넌트 = Processing(functionality) + State(information or data), 그리고 Interaction(communication)
- 예: `«component» WeatherServices`(제공: WeatherForecast), `UserServices`(요구: IOrderServices)

*Software systems architecture: Working with stakeholders using viewpoints and perspective (2012)*

## Interface (p.23)

- An interface is a **well-defined mechanism** by which the functions of an element can be **accessed by other elements**.
  - **Provided interfaces**
    - interface that the component realizes (provided services)
    - other components and classes interact with a component through its provided interfaces.
  - **Required interfaces**
    - interface that the component needs to function (expected services)
    - the component needs another class or component that realizes that interface to function.
- An interface is defined by the inputs, outputs, and semantics of each operation offered and the nature of the interaction needed to invoke the operation.

> 예: `Garage Door` 컴포넌트 — 제공 `IMovementControl`, 요구 `ISensor`. `«interface» IMovement Control`: `ascend()`, `descend()`, `halt()`

*Software systems architecture: Working with stakeholders using viewpoints and perspective (2012)*

## Component vs Interface (p.24)

- Component: Implementation of required behavior
- Interface: Specification of required behavior

> 그림: (1) Sorting – ISort, (2) Sorting – IQuickSort, (3) QuickSorting – ISort, (4) QuickSorting – IQuickSort 네 가지 조합 비교 (컴포넌트 이름은 구현을, 인터페이스 이름은 명세를 드러내야 함)

## Port (p.25)

- <u>Ports represent interaction points</u> through which a component communicates with its environment.
- Those interactions can take a variety of forms, such as
  - function or method calls,
  - remote procedure calls,
  - Web service requests,
  - data streams, shared memory, and message passing.

*Documenting software architecture: Views and beyond, 2nd edition (2010)*

## Port with Stereotypes (p.26)

- Stereotypes are used to denote the type of the port
  - **보고서에서는 일반적인 method call/return 이 아닌 경우 stereotype으로 별도 표시해주시기 바랍니다.**
  - **주로 노드 간 통신을 담당하는 포트들이 이에 해당할 것입니다.**

> 예: `Library System` — pDesk `«socket»`(ICheckout, IQuery), pWeb `«REST»`(IQuery), rPeople `«RMI»`(IPeople 요구)

## Assembly Connectors (p.27)

- A connector between 2 components defines that one component provides the services that another component requires
- It must only be defined from a required interface to a provided interface
- An assembly connector is notated by a "ball-and-socket" connection

> 예: `«component» Web Store` 내부 `:Authentication`, `:Orders` → `ICustomers` → `:Customers`

## Delegation Connector (p.28)

- Links the external contract of a component to the internal realization
- Represents the forwarding of signals
- It must only be defined between used interfaces or ports of the same kind

> 예: Web Store의 외부 `ISearch` 포트 → 내부 `:SearchEngine`, 내부 `:Authentication`의 요구 `ICustomers` → 외부 포트

## Structure View Example: Holiday Reservation System (p.29)

- Describe components that implement the functionalities and QAs

> 그림: `Holiday Reservation Session`(제공 IHolidayRes)이 `HotelRes`(IHotelRes), `CarRes`(ICarRes), `AirRes`(IAirRes)를 사용하고, `HotelRes`는 `LoyaltyProgram`(ILoyaltyProgram), `CreditCardBilling`(IBilling)을 사용

## Structure View Example: Online Shopping System (p.30)

> 그림: `«subsystem» WebStore`(:SearchEngine, :Shopping Cart, :Authentication), `«subsystem» Warehouses`(:Inventory), `«subsystem» Accounting`(:Orders, :Customers)
> 표기 설명: structured classifier(subsystem component), internal structure compartment, port, provided/required interface, delegation connector, assembly connector(ball-and-socket), dependency, role/part component

## 컴포넌트 식별 (p.31)

- **노드 별로 컴포넌트 식별**
  - 컴포넌트의 Deploy가 필요한 노드(Node in Deployment View) 별로 컴포넌트를 식별
  - 노드에 부여된 역할(기능/QA)를 반영한 컴포넌트 식별
- **Layer 구조를 적용한 컴포넌트 식별**
  - 각 layer의 역할이 명확해야 함
  - Layer에는 해당 layer의 역할에 부합되는 component만 배치
  - Layer간의 의존관계는 단방향이어야 함
- **Architecture pattern을 적용한 컴포넌트 식별**
  - Front Controller, UI(MVC, MVP, …)
  - Façade, Pipe-and-filter, Master-slave
  - DAC(Data Access Component), Gateway, Wrapper, …

## Structure View: Elevator 관리 서버 (p.32)

> 그림: Layer 구성 — `«layer» presentation`(Elevator 관리 UI), `«layer» business logic`(Elevator 관리, Elevator Scheduler), `«layer» system access`(Elevator 제어 GW {Elevator 수}, `«socket»` r제어 → IElevatorController), `«layer» data access`(Elevator상태관리)

인터페이스 정의:

- `«interface» IElevator관리`
  - `+ 동작시작(): void`
  - `+ 엘리베이터사용설정(elevatorID: int, 사용여부: boolean): void`
  - `+ 엘리베이터배정(destFloor: int): int`
- `«interface» IElevator제어`
  - `+ 시작(elevatorID: int): void`
  - `+ 중지(elevatorID: int): void`
  - `+ 목적지추가(elevatorID: int, destFloor: int): void`
- `«interface» IElevator상태갱신`
  - `+ 상태설정(elevatorID: int, value: Status): void`
  - `+ 사용여부설정(elevatorID: int, 사용여부: boolean): void`
- `«interface» IElevator상태조회`
  - `+ 상태조회(): Status[]`
  - `+ 상태조회(elevatorID: int): Status`
  - `+ 사용여부조회(elevatorID: int): boolean`
- `«enumeration» Status`: OK, DEGRADED, FAILED

## Structure View: Elevator 제어 서버 (p.33)

> 그림: `«layer» system interaction`(Elevator 제어 Front Controller, `«socket»` p: IElevatorController), `«layer» business logic`(Elevator 이동, Elevator 상태관리), `«layer» device access`(Motor GW, ArrivalSensor GW, Door GW, ElevatorButton GW), `«sidecar» shared data access`(Device 상태 — pRead: IStatusRead, pUpdate: IStatusUpdate)
> 노트: device access의 각 Component는 자신의 상태를 IStatusUpdate 인터페이스를 이용해서 갱신함

인터페이스 정의:

- `«interface» IElevatorController`: `+ getStatus(): Status`, `+ 시작(): void`, `+ 중지(): void`, `+ 목적지추가(목적지층: int): void`
- `«interface» IElevatorStatusRead`: `+ getStatus(): Status`
- `«interface» IElevator이동`: `+ 목적지추가(목적지층: int): void`, `+ 시작(): void`, `- 이동방향결정(): Direction`, `- 다음목적지결정(): int`, `- Sleep(msec: int): void`, `+ 중지(): void`
- `«interface» IElevatorArrived`: `+ hasArrived(): boolean`, `+ getArrivedFloor(): int`
- `«interface» IDoorControl`: `+ open(): void`, `+ close(): void`, `+ isOpen(): boolean`
- `«interface» IMove`: `+ stop(): void`, `+ move(direction: Direction): void`, `+ isIdle(): boolean`
- `«enumeration» Direction`: UP, DOWN

## Structure View: 도서관 빈자리 알림 시스템 (p.34–35)

- **빈자리관리 서버**
  > `«layer» User Interface`(열람실 예약 신청 UI {1..20}, 좌석 착석 등록 UI {1..20}, `«https»`), `«layer» Interface`(CCTVMonitoring FrontController {1}), `«layer» Business Logic`(Seat Reservation {1..10}, Seating Registration {1..10}, Malfunction Notification {1..10}), `«layer» Data`(열람실 예약정보 DAC, 좌석상태 DAC, 관리자정보 DAC — `«tcp/ip»` IMariaDBConnect), `«layer» External Interface`(MMS Gateway, `«https»` ISendMessage)
- **빈자리 판단/알림 서버**
  > `«layer» Business logic`(EmptySeat Analyzer {1..20}, SeatAuthority Activation {1..5}, EmptySeat Notification {1..5}), `«layer» Data`(열람실 예약정보 DAC, 좌석상태 DAC), `«layer» External Device Access`(CCTV Gateway {1..20}, `«rtsp»`/`«tcp/ip»`), `«layer» External Interface`(MMS Gateway)

## 컴포넌트 설계 평가 기준 (p.36)

- Use case 및 QA를 충족시킬 수 있는 모든 Component가 식별되었는가?
- 각 Component의 Responsibility가 명확한가?
- **규모**
  - 컴포넌트는 개발(변경/빌드/배포)의 단위
  - 너무 작으면: Scattered functionality smell, Shotgun surgery smell 발생
  - 너무 크면: 낮은 응집도 초래, 강한 결합도 초래
- **응집도**
  - Component가 하나의 기능을 제공하는가?
  - Component가 하나의 변경요인을 갖고 있는가?
- **결합도**
  - 약한 결합도 필요: 낮은 의존성, 강한 독립성 필요
  - 강한 incoming 결합도: Ripple effect 초래
  - 강한 outgoing 결합도: 과도한 의존성 → 독립성 약화 → Modularity 약화, 재사용성 약화
- **Component/Port Multiplicity 설계**
  - 성능, 가용성 등 고려
- **컴포넌트 간의 통신 설계**
  - Inter-node 통신인 경우는 protocol 표현 필요
  - Deployment View와 일관성 필요

## 컴포넌트 명명 지침 (p.37)

- **역할(기능/QA) 표현**
  - 이름만으로 컴포넌트의 <u>역할(UC/QA)</u>을 파악할 수 있어야 함
  - 구체적인 최종 결과를 명확하게(동사 포함) 표현
    - 컴포넌트 이름에는 구현 방법도 언급 적절
    - 인터페이스 이름에는 동작 결과만 언급 필요
- **컴포넌트 유형에 따른 명명 관행**

| 유형 | 이름 예시 |
|---|---|
| UI 컴포넌트 | 사용자 별 UI 컴포넌트: 사용자(즉 Actor) + UI<br>사용자 주요 기능(UC) 별 UI 컴포넌트: 사용자(즉 Actor) + 이후 BL을 대표하는 이름 + UI |
| Front Controller 컴포넌트 | 이후 BL을 대표하는 이름 + FrontController |
| BL 컴포넌트 | 유스케이스 관점에서 제공 기능을 의미하는 동사 사용<br>Controller, Handler, Service 등 접미어 사용 자제 |
| Gateway 컴포넌트 | 하나의 외부 시스템/장치 접근 시: 접근하는 외부 시스템/장치 + Gateway<br>여러 외부 시스템/장치를 동일한 방식/목적으로 접근 시: 목적 + Gateway |
| DAC 컴포넌트 | 관리되는 주요 데이터/엔티티명 + DAC |
| Wrapper 컴포넌트 | Wrapping하는 플랫폼 요소/기능 + Wrapper |

## 컴포넌트 유형에 따른 명명 관행 적용: 예 (p.38)

> 그림: `«layer» User Interface`(고객UI), `«layer» Front Controller`(장애탐지/복구 Front Controller), `«layer» Business Logic`(상품조회요청, 상품결제요청, 모니터링 데이터 수집), `«layer» Internal System`(상품 조회 서버 Gateway, 이미지분석 서버 Gateway, 상품 결제 서버 Gateway — `«TCP/IP»`), `«layer» Data`(상품결제 DAC — IMariaDBAccess). 점선 박스로 UI / Front Controller / Gateway / DAC 명명 예시를 강조

## Interface: 평가 기준 (p.39)

- Interface가 관련된 operation을 정의하고 있는가? 즉, 인터페이스 응집도가 우수한가?
  - Interface Segregation Principle (ISP)
- Interface의 이름이 제공되는 기능을 명확하게 표현하는가?
- Interface의 이름이 제공되는 기능의 구현이 아니라 명세를 표현하는가?
- Interface의 이름이 Client에 독립적인가?

## ISP (Interface Segregation Principle) (p.40)

- Fat interface or polluted interface or non-cohesive interface
- Part of the interface is exclusively used by different clients.

> 그림: Client1, Client2는 op1(), op2()만, Clientn-1, Clientn은 opm-1(), opm()만 쓰는 하나의 큰 Interface(op1()…opm())를 → Interface1(op1(), op2()) … InterfaceX(opm-1(), opm())로 분리

**Clients should not be forced to depend upon interfaces that they do not use.**

## Interface Naming (p.41)

- 인터페이스는 컴포넌트 구현에 독립적이어야 함
- IGateMonitor, ISignageMonitor, ICameraMonitor가 정의하는 **operation set이 같기 때문에 ⇒ IMonitor 하나로 통합 가능**
  - 세 인터페이스 모두 `+ IsOK(): boolean` 하나만 정의 (GateHandler, SignageHandler, CameraHandler가 각각 제공)

## Operation: 평가 기준 (p.42)

- Operation의 이름이 제공되는 기능을 명확히 나타내는가?
- Operation의 이름이 제공하는 기능의 부분이 아니라 전체를 나타내는가?
- Operation의 이름이 기능의 구현이 아니라 명세를 나타내는가?
  - Outcome-revealing, implementation free
- Operation의 이름이 여러 Interface에서 일관성이 있는가?
- Operation의 인자/반환 타입이 올바르게 정의되었는가?
- Operation 인자/반환 타입이 구현이 아니라 명세를 나타내는가?
  - Data abstraction, implementation abstraction

## Behavior View (p.43)

- Define a realization for each use case identified as an Architecture Driver

> 그림: Use Case Model(UC-01, UC-02, UC-03)과 Static Structure Model(Component1~3)을 바탕으로, UC마다 `:C1`, `:C2`, `:C3` 사이 시퀀스 다이어그램을 하나씩 작성

## Sequence Diagram (p.44)

- Describe interactions among component instances of system structure model
- **Node 정보 표현**: 라이프라인 위에 노드 구획(`:Elevator 관리 서버`, `:Elevator 제어 서버`)을 표시

> 예: :관리자 → :Elevator 관리 UI → :Elevator 관리 → :Elevator Scheduler → :Elevator상태관리 / :Elevator 제어 GW → (제어 서버) :Elevator 제어 Front Controller, 마지막에 `ref UC-04 Elevator 이동 Behavior Model`

## Consistency between Structure View and Behavior View (p.45–46)

- Behavior View의 라이프라인은 `c1: Component1`처럼 Structure View의 컴포넌트 인스턴스이며, 포트(`/pPort1` 등)와 노드 정보(`:User PC`, `:Application Server`)를 표시한다.
- 메시지는 Structure View 인터페이스에 **정의된 operation**(예: `op1(distance: Distance, value: int)`)이어야 한다.

| Structure View | Behavior View |
|---|---|
| Static Structure Model | Use Case Behavior Model |
| Component Diagram | Sequence Diagram |
| Component | Lifeline |
| Interface Operation | Message |
| Dependency | Message Direction |

## Behavior View: UC-01 Elevator 관리 예시 (p.47)

> 그림: 왼쪽에 Use Case Diagram(UC-01 Elevator 관리, UC-02 목적지로 이동, UC-03 Elevator 요청 — 모두 UC-04 Elevator 이동을 «include»)과 Structure View, 오른쪽에 시퀀스 다이어그램

메시지 흐름:

1. 1.0 목적지층 선택(destFloor) — :관리자 → :Elevator 관리 UI
2. 1.1 엘리베이터배정(destFloor: int): int — → :Elevator 관리
3. 1.2 선택(destFloor: int): int — → :Elevator Scheduler
4. 1.3 상태조회(): Status[] — → :Elevator상태관리
5. 1.4 선택(status: Status[]): int — self call
6. 1.5 : selectedElevatorId (return)
7. 1.6 목적지추가(elevatorID: int, destFloor: int) — → :Elevator 제어 GW
8. 1.7 목적지추가(목적지층: int) — → :Elevator 제어 Front Controller (제어 서버)
9. 1.8 : selectedElevatorId (return)
10. 1.9 시작() — `ref UC-04 Elevator 이동 Behavior Model`
11. 1.10 선택된 Elevator 정보 출력(selectedElevatorId)

## Behavior View: UC-04 Elevator 이동 (p.48)

> `ref` 프레임을 펼친 시퀀스: :Elevator 제어 Front Controller → :Elevator 이동 → :Motor GW

- 1.0 시작() (diagram gate에서 진입)
- 1.1 시작()
- `loop`
  - 1.2 다음목적지결정(): destFloor
  - `alt 이동`
    - [목적지 존재] 1.3 이동방향결정(): Direction → 1.4 move(direction: Direction)
    - [else] 1.5 Sleep(1초)

## Combined Fragment (p.49–50)

- Combined fragment
  - 다양한 상호작용(동작)의 유형을 표현
  - alt(2개 이상의 대안 동작), opt(1개의 선택 동작), loop(반복 동작), par(병렬 동작), break(종료) 등
- 예: :CarController — 1.0 start() (Diagram gate), 1.1 ignite() → :EngineController, `loop` 안에서 1.2 inject(fuelAmount: int): int
- Operator and Operands: 프레임 왼쪽 위 = Interaction Operator, 점선으로 나뉜 영역 = Interaction Operand(각각 `[guard condition]`)

| Operator | 의미 |
|---|---|
| alt | alternatives |
| opt | option |
| loop | iteration |
| break | break |
| par | parallel |
| critical | critical region |

## Behavior View: 도서관 빈자리 알림 시스템 (p.51)

- **도서관 열람실 예약** 시퀀스 예시
  > 노드: `:도서관 사용자 스마트폰` / `:도서관 빈자리 관리 서버`. 라이프라인: :도서관 사용자, :열람실 예약 신청 UI, :Seating Registration, :열람실 예약정보 DAC.
  > 최근 예약 정보 조회 → `alt`(List Count 0이면 기본 예약, 아니면 최근 예약 설정) → 예약 정보 입력 → 예약 개수 확인(`opt` [reservationCount > 2]면 초과 알림) → `alt`(사용자 예약 취소 / 예약 등록). 노트로 관련 QA(QA-04)와 DD(DD-02)를 연결해 둠.

## Deployment View (p.52)

- High-level representations of the physical infrastructure
- Design elements

| Element | Description |
|---|---|
| **Node** | Deployment target which represents **computational resource** upon which artifacts may be deployed for execution (servers, sensors, devices, and so forth) |
| **Execution Environment** | A (software) node that offers an execution environment for specific types of artifacts |
| **Communication Path** | Association between two deployment targets, through which they are able to exchange signals and messages |

> 그림: Web Client(«artifact» client-module, «execution environment») —TCP/IP (*)→ App. Server(«artifact» server-module, «execution environment»)

## Node (p.53)

- Node is a deployment target which represents <u>computing resource</u>
- Examples of stereotypes are: «application server», «client workstation», «mobile device», «embedded device»

## Execution Environment (p.54)

- A (software) node that offers an execution environment for specific types of artifacts (executables)
- Examples of stereotypes are: «OS», «workflow engine», «database system», «J2EE container», «web server», «web browser», …

> 예: «device» Sun Fire X4150 Server ⊃ «OS» SUSE Linux Ent 10 ⊃ «JSP server» Apache Tomcat Server 5.5 ⊃ «web archive» shopping.war

## Properties of Node (p.55)

- Properties of a node can be described with tags
  - 예: `«processingNode» Primary Server {model = 'HP BL870ci2', os = 'RHEL5', cpu = '4 x 1.73GHz', memory = '128GB'}`
  - UML nodes = 하드웨어 요소, artifacts = 배포되는 SW, execution environments = 런타임 컨테이너, communication path = 필요한 머신 간 연결, custom stereotype + tagged value = 하드웨어 특성

*Software systems architecture: Working with stakeholders using viewpoints and perspective (2012)*

## Communication Path (p.56)

- An association between two deployment targets, through which they can exchange signals and messages
  - Communication path between several application servers and database servers (multiplicity `1..3` — `1..2`)
  - Gigabit Ethernet as communication path between application and database servers (`«ethernet» 1000BASE-T`)
  - TCP/IP protocol as communication path between J2EE server and database system (`«protocol» TCP/IP`)

## Deployment Diagram (p.57)

- **QA에 중요한 정보 (multiplicity, 역할) 등을 기재하셔야 합니다** — 예: `Elevator 관리 서버 {2대(Primary 1대, Hot spare 1대)}`
- **노드의 역할이 이름으로 표현되어야 합니다** — 예: `Elevator 제어 서버 {N(Elevator 수)대}`

> 그림 구성: 관리자 PC(HTML5 Browser) —HTTP→ Elevator 관리 서버(Tomcat, JRE) —gRPC→ «external system» 원격관제시스템; 관리 서버 —TCP/IP→ Elevator DB 서버(MariaDB, RedHat); 관리 서버 —TCP/IP (*)→ Elevator 제어 서버(Ubuntu) —TCP/IP→ DB 서버; «external device» ArrivalSensor {N*F개} → 제어 서버 —Modbus TCP→ «external device» ElevatorMotor {N개}

---

# 3. Architectural Design Techniques

## Overview of the Architecture Design Activity (p.59)

> FIGURE 2.1 (1st Edition): **Architectural Drivers**(Design Purpose, Quality Attributes, Primary Functionality, Architectural Concerns, Constraints)를 Architect가 «uses»하고, **Design Concepts**를 «selects and instantiates»하여 Candidate design decisions를 만들고, **(Documented) Structures resulting from design decisions**를 «produces»한다.

## Design Concepts (p.60)

**Design concepts** are the **building blocks** for creating structures.

| Design Concept | 설명 | Examples |
|---|---|---|
| **Reference Architecture** | Blueprint for overall architecture; Logical structure for specific application types; Embodying architecture styles | Mobile applications, Rich client applications, Rich internet applications, Service applications, Web applications |
| **Deployment Pattern** | How to deploy logical into physical; Physical structure; Essential for many QAs (Performance, Security, Availability, …) | Nondistributed, Distributed, Performance, Reliability, Security |
| **Architecture Style** | General and reusable structural layout and its properties; Not domain-specific | MVC, MVP, MVVM, Layered; Client-Server, SOA, Microservices; Pipes and Filters, Blackboard |
| **Tactics** | Building blocks of arch. patterns; Widely-used techniques to manage QAs by architects; Quickly evolved | Availability, Interoperability, Modifiability, Performance, Security, Testability, Usability |
| **Externally Developed Components** | Generally called COTS software (Commercial Off-The-Shelf) | Technical family; Products (COTS); Application framework (Hibernate, Rest, Spring, Swing, etc.); Platform (Java, .Net, Google Cloud, etc.) |

## Design Process (p.61)

- In general, design encompasses three sub-processes.
  1. **Top Level Design** — 컴포넌트 구조
  2. **Component Level Design** — 컴포넌트 내부 구조
  3. Detailed Design — 클래스 수준

## Top Level Design (p.62)

- The first level of decomposition based on architectural drivers
- 결과물: Structure View, Behavior View, Deployment View

## Architectural Design Techniques (p.63)

| 단계 | 기법 |
|---|---|
| Top Level Design | Reference architecture, Deployment patterns, Architectural patterns, Tactics, Externally Developed Components |
| Component Level Design | Tactics, Design patterns |

## ADD (p.64)

- ADD (Attribute-Driven Design)
  - The Attribute Driven Design (ADD) process describes how quality attributes can be used to drive recursive design of components

1. Choose the system/component to decompose
2. Refine the system/component
   1. Choose the architecture drivers
   2. Choose or invent a suitable architecture pattern
   3. Create components and allocate **responsibilities**
   4. Define component interfaces
   5. Verify functionality scenarios and QA scenarios
3. Repeat for every component

## ADD 3.0 with Design Concepts (Green Field + Mature Domain Case) (p.65)

> FIGURE 3.2 Design concept selection roadmap for greenfield systems

| Iteration | Goal | Design concepts |
|---|---|---|
| 1 | Establishing an initial overall system structure | Reference architectures, Deployment patterns (tiers), (Externally developed components) |
| 2 | Identifying structures to support primary functionality | Architectural patterns (Domain objects / components), (Externally developed components) |
| 3..n | Refining previously created structures to fully address the remaining drivers | Tactics, Architectural patterns, Deployment patterns, Externally developed components |

- **Iteration 1**: 첫(초기) Iteration의 디자인 목적은 Overall Structure를 만드는 것입니다. Design Concepts 중 Reference Architecture와 Deployment Pattern을 활용하여 Big Picture를 그립니다.
- **Iteration 2**: Big Picture에 Primary Functionality를 가능하게 하는 디자인을 (그 다음 큰 수준인) Architecture Style/Pattern 등을 활용하여 추가합니다.
  보통 FR은 Architecture에 거의 영향을 미치지 않지만, Primary Functionality는 해당 Project가 시작된 동기로서, 각 Structure에 기능을 분배하고, 동작할 수 있도록 Structure들을 연결합니다.
- **Iteration 3..n**: Primary Functionality까지 잘 지원 가능한 Overall Architecture를 대상으로, 다른 AD (Architectural Driver)를 만족시킬 수 있는 Tactics를 선정하고, Architecture에 반영합니다.
  필요시, 기존의 Overall Architecture가 변형될 수도 있고, 다른 Design Concepts이 함께 적용될 수도 있습니다.
  모든 AD가 만족되는 Architecture Design이 나올 때까지 반복합니다.

## Decomposition (p.66)

- A single system is partitioned into a large number of smaller elements repeatedly.
  > 그림: Level 0(x —a→ System —b→ y) → Level 1(p1~p5) → Level 2(p4를 p41~p43으로 분해)
- The decomposition should be carried out to satisfy the ADs
  - Each AD has been satisfied
  - Each AD is delegated to one of the children
  - Each AD is distributed among the children

*Documenting software architecture: Views and beyond, 2nd edition (2010)*

## Decomposition Strategies (p.67–69)

- **Functionality**
  - Decomposing a system based on functionality is perhaps the most obvious strategy
- **Achievement of certain quality attributes**
  - To support modifiability, localize impact of each change
  - To support performance
    - Exploit potential parallelism by decomposing the work into cooperating or synchronizing processes.
    - Manage the interprocess and network communication volume and data access frequencies.
    - Be able to estimate expected latencies and throughputs.
    - Identify potential performance bottlenecks.
- **Archetypes**
  - Archetypes / core types are salient types from the domain, such as a Contact, Advertisement, User, or Email
  - Characteristics of an archetype include having an independent existence and having few mandatory associations to other types
- **Architecture pattern**
  - A system can be decomposed so that its components are elements defined by an architectural pattern
  - A system in the pipe-and-filter pattern would have components that were filters and connectors that were pipes
  - Choosing an architectural pattern is highly effective at achieving quality attribute goals because each style has known qualities that it promotes, such as modifiability with the pipe-and-filter style
- **Build-versus-buy decisions**
  - Some modules may be bought in the commercial marketplace, reused intact from a previous project, or obtained as open-source software
- **Product line implementation**
  - It is essential to distinguish between common components, used in every or most products, and variable components, which differ across products
- **Team allocation**
  - To allow implementation of different responsibilities in parallel, separate components that can be allocated to different teams should be defined

*Documenting software architecture: Views and beyond, 2nd edition (2010)*

## Design Principles (p.70)

| Principle | Description |
|---|---|
| Cohesion | To what extent are the functions provided by an element strongly related to each other? |
| Coupling | How strong are the element interrelationships. To what extent do changes in one element affect others? |
| Extensibility | Will the architecture be easy to extend to allow the system to perform new functions in the future? |
| Functional Flexibility | How amenable is the system to supporting changes to the functions already provided? |
| Separation of concerns | To what extent is common processing performed in only one place? |
| Consistency | Are mechanisms and design decisions applied consistently throughout the architecture? |

*Software systems architecture: Working with stakeholders using viewpoints and perspective (2012)*

---

# 4. Architectural Design Decision

## Documenting Design Decision (p.72)

- **Why we need to document design decisions?**
  - The process of developing a complex software architecture involves <u>making hundreds of big and small decisions</u>.
    - The results of these decisions are reflected in the views later: the structures with the elements and relations and properties, and the interfaces and behavior of those elements.
  - Understanding the design decisions (i.e., the rationales) is essential for us to acknowledge and improve the design.
    - Most decisions are made in a <u>complex context</u> and almost always <u>involve trade-offs</u>.
  - Just like documenting the architecture helps <u>you design the architecture</u>, documenting the decisions helps <u>you make decisions correctly</u>.

## Structure of Candidate Design and Design Decision (p.73)

- Articulate the Design Goals based on the Quality Attributes (QA).
- Formulate Candidate Design Approaches (CDA) to achieve the defined Design Goals.
  - Each Candidate Design Approach must include specific instantiation results applied to the target system, based on **appropriate Patterns and Tactics**.
  - Note: **Patterns and Tactics are generic concepts and lack domain-specific knowledge.**
- Compare and analyze each CDA properly from a Quality Attribute (QA) perspective.

> 구조: **Architectural Driver**(QAS-01) → **Candidate Designs per QA**(Design Goal → CDA-01, CDA-02, CDA-03) → **Design Decision per QA**(장단점 비교표에서 하나 선택)

## Design Goal (p.74)

- Provides a detailed goal of the design decision <u>to achieve a specific QA</u>
  - Stating the architectural design issue being addressed
  - Usually, it is a more elaborated description than the corresponding QAS

**Example**

> 입주민, 정기 방문자 등 스마트 홈 시스템의 사용자들은 모바일 앱 또는 월패드를 통해 조명, 난방 등 다양한 IoT 기기들을 제어하는 기능을 주로 사용한다. 이러한 제어는 대부분 실내 환경에서 수행되며, 사용자는 요청한 IoT 기기 조작이 즉시 발생하기를 기대한다. 특히 월패드의 경우 IoT Device 로 바로 요청을 전송하여 빠르게 처리가 가능하나, 모바일 기기의 경우는 크게 Application → 중앙 서버 → 단지 서버 → 월 패드 → IoT Device 를 거치는 다단계 경로를 통해 처리된다. 이러한 경로는 구조적으로 네트워크 지연 및 처리 병목이 발생할 수 있는 여지가 있다. 또한 기상시간, 취침 전 등 특정 시간대에는 많은 사용자들이 동시에 기기 제어를 수행할 수 있기 때문에, 과부하나 처리 지연 없이 빠르게 요청을 분산 및 처리할 수 있는 구조 설계가 필요하다.
>
> 이를 해결하기 위해, Edge-Based Processing 을 기반으로 여러 Architecture style 및 tactic 을 결합한 CDA 3 가지를 제안한다.

## Design Approach List (p.75)

- Illustrates **various design alternatives** that have been considered with the objective of **solving the problem** under consideration.
  - It is okay if some architecture problems have only one alternative and that is the one chosen as the solution (but it is rare.)
- **Design Approach 도출**
  - **제시된 문제(Design goal) 해결을 위한 approaches 제시/비교가 필요함.**
    ex) Design goal이 Application process의 liveness 분석일 때
    - 적절한 예: crash 탐지를 위한 방법들(ping/echo, heartbeat 등) 제시/비교
    - 부적절한 예: ping/echo(crash 탐지) vs exception handling(incorrect response 탐지) 비교
  - 외부 연동될 시스템/장치 및 사용자와의 인터페이스 방식 등은 요구사항이므로 Design decision에 해당되지 않음
- **학습한 설계 기법 위주로 설계 제시 필요**
  - **기존 플랫폼, 프레임워크에 대한 비교 및 선택이 아니라**, 학습한 패턴, 전술 등의 적용에 초점을 둠
  - 아키텍처 설계 즉 component 식별, 인터페이스 식별 등과 거리가 있는 **알고리즘의 선택은 다루지 않음**

## Design Approach (p.76)

- **Title**
  - Design goal을 달성하기 위한 핵심 기법이 무엇인지?
  - 다른 DA와의 차별성이 명확하게 나타나도록 한다
- **설명**
  - 이 Design Approach를 **적절한 View(Structure, Behavior, Deployment)을 통해서 명확하게 표현**
  - 적용한 설계 방법 즉 패턴, Tactics 등의 적용을 명시적으로 언급한다.
- **설계 구체성**
  - **일반적인 설명이 아니라 해당 approach를 목표하는 시스템에 적용할 때의 모습을 구체적으로 제시해야함!**
  - Design goal을 달성하기 위한 실질적이고 세부적인 design 제시 필요
- **설계 타당성**
  - Design goal을 달성할 수 있는 대안들 가운데 선택
  - 타당한 성격과 레벨의 비교
  - 설계 scope 준수

## Design Approach의 구체성 (예시) (p.77)

- **Data replication/caching tactic 적용 시**
  - Replication/cache의 위치: 각 노드의 In-memory, 공용 DBMS
  - 어떤 data를 replication/caching 할 것인지?
  - Data synchronization 언제/어떻게 할 것인지?
  - Cache의 구조(key + value), Cache Update 방법
- **Increase Concurrency tactic → multi-thread 적용시**
  - Thread 관리(pooling 등) 방안
  - Thread scheduling 방안
  - Thread간 data race에 대한 분석/해결(mutual exclusion) 방안
- **Maintain multiple copies of computation tactic 적용 시**
  - computation unit(예, process, thread 등) 관리(생성/제거) 방안
  - 통신/동기화 방안
  - 데이터 공유 방안
  - 공유 데이터 보호 (mutual exclusion) 방안

## Design Approach의 타당성 (p.78)

- **Design Goal에 대한 해결책**
  - Design Goal을 달성할 수 있는 설계 방안들 만을 비교
- **유사한 성격의 설계 방안 비교**
  - 목적이 상이한 설계의 비교가 타당할지?
  - 목적이 상이한 패턴의 비교가 타당할지?
  - 상이한 유형의 디자인 패턴 비교가 타당할지?
  - 상이한 Architecture View를 활용한 비교가 타당할지?
- **시스템 내부에 대해서만 설계 수행함**
  - External Entity/External Interface는 Design scope 에 해당되지 않음
- **학습한 설계 기법 위주로 설계 제시 필요**
  - 기존 플랫폼, 프레임워크에 대한 비교 및 선택이 아니라, 학습한 패턴, 전술 등의 적용에 초점을 둠
  - 아키텍처 설계 즉 node 설계, component 설계, 인터페이스 설계 등과 거리가 있는 세부 알고리즘 선택은 다루지 않음

## Decision (p.79)

- Describe any **design trade-offs** relevant to the design decisions in terms of ADs.
  - Describes the **rationale** behind choosing the solution among the various alternatives, substantiated by a list of <u>architecture design principles that the solution complies with</u>, along with a potential list of principles that may be in noncompliance (substantiated by an explanation for the deviations).
- Select **one** design approach for the QA.

| QA ID | QA Title | Analysis | Candidate Design Approach (CDA) #1 **(Selected)** | Candidate Design Approach #2 | Candidate Design Approach #3 |
|---|---|---|---|---|---|
| QAS-01 | | Pros | (+) Description | (++)<br>(+) | |
| | | Cons | (-) | (--)<br>(-) | |

## Trade-off Analysis 예시와 작성요령 (p.80)

**Trade-off Analysis 예시** (QAS-01 [Performance] Time Behavior — 지연 없는 스마트 홈 시스템 기능 사용)

| Analysis | CDA #1 Edge-Based Processing + Dispatcher + Reduce Overhead | CDA #2 Edge-Based Processing + Load balancing + Prioritize events **(Selected)** | CDA #3 Edge-Based Processing + Microservice + Broker |
|---|---|---|---|
| Pros | (+) 전체 단지 중 목표 단지를 찾는 overhead 를 줄일 수 있다.<br>(+) 새로운 단지가 추가되는 경우, Dispatcher 로직과 단지가 추가될 중앙 서버만 수정하면 된다.<br>(+) 특정 중앙 서버에 장애가 생겨도 해당 서버를 제외한 서버에 연결된 단지들은 중단 없이 사용이 가능하다.<br>(++) 단지별 정보, 설정 등이 담긴 DB 를 각 중앙서버 별로 나누어 관리할 수 있어 DB 접근에 대한 부하를 줄일 수 있다.<br>(++) 실질적인 IoT 제어는 월패드에서 모두 수행하므로, 중간 서버 및 단지 서버는 단순 요청 전달 기능만 수행하면 된다. | (+) IoT 요청에 대한 우선순위 보장으로, 시간에 민감한 요청을 신속하게 처리할 수 있다.<br>(++) 중앙 서버 자원 전체를 활용할 수 있어 부하 분산 및 탄력적 확장이 가능하다.<br>(++) 특정 중앙 서버에 장애가 발생하는 경우에도 서비스 중단 없이 운영될 수 있다.<br>(++) 실질적인 IoT 제어는 월패드에서 모두 수행하므로, 중간 서버 및 단지 서버는 단순 요청 전달 기능만 수행하면 된다. | (+) 기능 분리에 따른 자원 격리로, IoT 요청이 타 기능과의 간섭 없이 처리될 수 있다.<br>(+) 각 기능별로, 할당된 중앙 서버 자원 전체를 활용할 수 있어 Broker 로직 수정 만으로도 부하 분산 및 탄력적 확장이 가능하다.<br>(+) 특정 기능 담당 서버에 문제가 있더라도 나머지 기능은 중단 없이 운영될 수 있다.<br>(+) Microservice 구조를 통해 각 기능별 서비스 간의 성능 영향을 최소화한다.<br>(++) 실질적인 IoT 제어는 월패드에서 모두 수행하므로, 중간 서버 및 단지 서버는 단순 요청 전달 기능만 수행하면 된다. |
| Cons | (-) Dispatcher 가 단일 실패 지점이 될 수 있다.<br>(--) 중앙서버와 단지서버 간의 관계가 고정되어 있어 특정 … *(슬라이드에서 잘림)* | (-) 모든 중앙 서버가 모든 단지서버에 접근해야 하므로 연결 관리 복잡도가 증가한다.<br>(--) 단지 정보가 중앙 … *(슬라이드에서 잘림)* | (-) Broker 가 단일 분기점이자 병목/장애 지점이 될 수 있다.<br>(--) 기능별 중앙 서버 구성이므로, 동시 … *(슬라이드에서 잘림)* |

**작성요령**

- 타당하고 구체적인 장/단점 분석
- 목표 QA를 포함한 관련 AD 관점에서 장단점 제시 필요
- 해당 AD 측면에서 분석하였는가?
- DA가 해당 기준의 달성/실패에 어떤 이유로 어느 정도로 영향을 미치는 지 서술
  - ex) 오버헤드 존재 → 성능에 영향을 미치는지, 얼마나 영향을 미치는지?
- DA 간의 공통점이 아니라 차이점, 즉 상대 DA와 비교할 때의 장/단점을 서술
- 분석 결과를 바탕으로 올바른 DA를 선택하였는가?
- 선택된 DA의 단점에 대한 대책 설계
  - 관련 위험성 분석(문제 발생 가능성, 발생 시 피해 규모)
  - 수용할 수 없는 위험성이라면 위험성 관리 방안 제시 및 설계 반영
    - 발생 가능성 낮추기, 발생 시 피해 규모 줄이기

---

# 5. Writing Final Report

## 인증 과제 보고서 평가 범위 및 비중 (총점: 600) (p.82)

| Part | Chapter | Interim (30%, 180점) | Final (70%, 420점) |
|---|---|---|---|
| Architectural Requirement | 1장. Project overview | 10% | |
| | 2장. System overview | 10% | |
| | **3장. Architectural Drivers** | 70% | **15%** |
| Architectural Design | **4장. Architecture Design Decision** | | **40%** |
| | **5장. Architecture Design Description** | | **35%** |
| Conclusion | 6장. Epilogue | | |
| | Overall Traceability | 10% | **10%** |

- 5장 35%의 세부 배점: **Structure View [15]**, **Behavior View [10]**, **Deployment View [10]**

## Final 보고서 작성 가이드라인 (p.83)

- 강사가 코멘트한 화일에 Final 작업 요망
  - 단, 목차가 깨져있다면 목차 복구 필요 (ctrl-F를 눌러서 계층적 목차 표시 및 jump 동작 체크)
- Interim 리포트에 제출한 **3장의 변화된 부분이 있다면**
  - 메모 기능으로 변화된 내용을 요약
  - 본문에 해당하는 부분을 형광펜으로 마킹
- 그림을 가능한 **해상도 높게** 문서에 embed하고, **원본 화일도 제출**
  - **문서 내 그림들의 해상도를 꼭 점검해주시기 바랍니다!**
  - EA를 사용했을 경우: eap 혹은 qea file 함께 제출
  - 타 저작도구 사용: ppt, jpg, png 화일 등

## Final 보고서 작성시 Delta 표시 예시 (p.84)

> 그림: 3.1.1 Use Case Diagram 제목을 형광펜으로 표시하고, Word 메모에 변경 내용을 요약한 예시

메모 예시 내용:

- **[Pre-Final] Use Case Diagram 수정**
  1. **UC번호 추가** — Interim에 없던 UC번호를 추가하였습니다.
  2. **Actor 이름 수정** — Interim: [이용 내역 분석 서버], [행동 분석 서버] → Pre-Final: [이용 내역 분석 타이머], [행동 분석 타이머]
  3. **Actor와 UC 관계 수정 및 Actor 추가** — Interim: [UC-07 스마트키 획득], [UC-08 스마트키 반납], [UC-09 피트니스 기구 이용], [UC-10 피트니스 입장 요청], [UC-11 스쿼시 룸 입장 요청] UC들이 [피트니스 이용객]과 연결되어 있었습니다. → Pre-Final: 각 UC에 직접 연관되는 외부 Actor인 [스마트키 발급 및 회수 시스템], [스마트 피트니스 기구], [출입 단말기]와 관계를 갖도록 수정하였고, [출입 단말기] Actor는 추가되었습니다.
  4. **include, exclude 정리 및 UC 추가** — Interim: [UC-13 출입문 원격 제어]의 include 관계를 exclude 관계로 잘못 표현하였습니다. → Pre-Final: [UC-13 출입문 원격 제어]의 exclude를 include로 바꾸고, [UC-02 피트니스 목록 조회 – 회원], [UC-12 피트니스 목록 조회 – 직원]을 include로 추가하고, [UC-16 카메라 연결]을 exclude로 추가하였습니다.

## Selecting Quality Attributes Scenarios (p.85)

- **시나리오 선정**
  - 설계하고자 하는 서비스/시스템에서 정말로 중요한 시나리오인가? Top 5에 들만큼
  - 너무 협소한 시나리오는 아닌가?
- **적절한 response measure**
  - 합리적인 수준인가?
  - 근거가 있는가?
  - 충분히 유용할까?
    - False Positive Rate 만 평가 → Positive 추천을 적게 하면 달성 가능
- **설계의 재료이자 평가지의 역할**
  - 아키텍처 설계 결과가 QAS를 만족할 수 있는가?

## Where We are Now in AD — 보고서 목차 (p.86)

1. Project Overview
   - 1.1 Project Background
   - 1.2 Stakeholders
   - 1.3 Business Goals
2. System Overview
   - 2.1 System Context Model
   - 2.2 System Features
   - 2.3 Assumptions about the System
3. Architectural Drivers
   - 3.1 Primary Functionality
   - 3.2 Quality Attribute Scenario
4. **Architecture Design Decision**
   - **4.1 Design Decision for QA-1**
   - **4.2 Design Decision for QA-2**
   - **…**
5. Architectural Design Description
   - 5.1 Structure View
   - 5.2 Behavior View
   - 5.3 Deployment View
6. Epilogue

## 4. Architectural Design Decision 템플릿 (p.87–90)

### 4.1. Design Decision for QA-01 Title

#### 4.1.1. Design Goal (0.5 페이지 이내)

<작성 방법>

- 목표로 하는 QA를 달성하기 위하여 해결이 필요한 **<u>세부/구체적인 설계 이슈</u>**를 서술한다. 즉, QA를 다시 서술하지 않고, 해당 QA를 구체화해야 한다.
- 각 QA를 달성하는데 장애 요소를 바탕으로 Goal을 설정한다. 예를 들어
  - 성능: 무엇이 Bottle-neck인지? 대규모 입력인지? 빈번한 입력인지? 입력에 대한 처리의 복잡도인지?
  - 가용성: 어떤 상황에서 fault가 발생하는지? 얼마나 자주 발생하는지? Fault 탐지가 어렵거나, 빠르지 않을 수 있는 원인은 무엇인지?
  - 변경용이성: 어떤 상황에서 변경 요청이 발생하는지? 얼마나 자주 변경 요청이 발생하는지? 변경 요청을 수용하기 어렵거나, 빠르지 않을 수 있는 원인은 무엇인지?
  - 정확성: 정확성을 저해하는 요인은 무엇인지? 데이터 문제(데이터 부족, 데이터 부정확성(노이즈, 오차 등) 등)인지, 계산 로직 자체의 부정확성인지?
  - 사용성: 사용자를 불편하게 하는 입력은 무엇인지? 왜 반복적인 입력을 하거나, 입력 시 실수를 많이 하는지?
- 서술된 Design goal은 Design Approach을 통해서 접근/달성되어야 한다.

#### 4.1.2. Design Approach List (각 Approach 별 2 페이지 이내)

<작성 방법>

- **Design decision의 타당성**
  - <u>목표로 하는 QA를 달성할 수 있는 approaches들을 제시하고 비교해야 함</u>
  - 즉, 제시된 문제(Design goal) 해결을 위한 approaches 제시/비교가 필요함. 예를 들어, Design goal이 Application process의 liveness 분석일 때
    - 적절한 예: crash 탐지를 위한 방법들(ping/echo, heartbeat 등) 제시/비교
    - 부적절한 예: ping/echo(crash 탐지), exception handling(incorrect response 탐지) 비교
  - 외부 연동될 시스템/장치 및 사용자와의 인터페이스 방식 등은 요구사항이므로 Design decision에 해당되지 않음
- **학습한 설계 기법 위주로 설계 제시 필요**
  - 기존 플랫폼, 프레임워크에 대한 비교 및 선택이 아니라, 학습한 패턴, 전술 등의 적용에 초점을 둠
  - 아키텍처 설계 즉 component 식별, 인터페이스 식별 등과 거리가 있는 알고리즘의 선택은 다루지 않음

##### 4.1.2.1. Design Approach #1 Description: 주차장에서 번호 인식 수행

##### 4.1.2.2. Design Approach #2 Description: 1차적으로 주차장에서 처리, 불가이면 중앙서버에서 처리

<작성 방법>

- Design goal 달성하기 위한 주요/타당한 Design approach들이 식별되었는가?
- 각 Design approach의 설명이 목표로 하는 design goal과 일관성이 있어야 한다.
- **Title**
  - Design goal을 달성하기 위한 핵심 기법이 무엇인지?
  - 다른 DA와의 차별성이 명확하게 나타나도록 한다
- **설명**
  - 이 Design Approach를 <u>적절한 View(Structure, Behavior, Deployment)을 통해서 명확하게 표현</u>한다.
  - 적용한 설계 방법 즉 패턴, Tactics 등의 적용을 명시적으로 언급한다.
- **설계 구체성**
  - <u>적용 설계 approach에 대한 일반적인 설명이 아니라 해당 approach를 이 시스템에 적용할 때의 아키텍처 모습을 구체적으로 제시해야 한다.</u>
  - Design goal을 달성하기 위한 실질적이고 세부적인 design이 제시되어야 한다.
    - Layer pattern 적용의 경우: Layer의 수 및 각 layer의 역할, Layer interface 설계 등에 대한 decision이 제시될 필요가 있음
    - Ping/echo vs Heartbeat에 대한 단순 비교 보다는
      - Health check 수준: liveness, state consistency(invariant) 등에 대한 decision
    - Cache 적용의 경우: Cache에 보관할 데이터는? Cache Update 방법은?
    - Passive redundancy 적용의 경우: 동기화될 데이터는? 동기화 주기는? 동기화에 소요되는 비용은?

#### 4.1.3. Decision (1페이지 이내)

<작성 방법>

- 각 Design approach에 대한 장/단점 분석이 타당하고 구체적이어야 함
- **분석의 완전성**
  - 목표 QA를 포함한 관련 AD 관점에서 장단점 제시 필요
- **분석의 타당성**
  - 서술된 장/단점이 올바른 가?
  - 목표로 하는 QA측면에서 분석하였는가?
- **분석의 구체성**
  - 장/단점 서술 시 단순한 사실이 아니라 해당 기준(QA 등 AD)에 미치는 영향 분석 필요; DA가 해당 기준의 달성/실패에 어떤 이유로 어느 정도로 영향을 미치는 지 서술
    - 오버헤드 존재한다 → 성능에 영향을 미치는지? 얼마나 영향을 미치는지?
    - 복잡하다 → 유지보수성/비용 등에 영향을 미치는지? 얼마나 영향을 미치는지?
  - DA 간의 공통점이 아니라 차이점, 즉 상대 DA와 비교할 때의 장/단점을 서술
- **설계 선택의 타당성**
  - 장/단점 분석 결과를 바탕으로 올바른 DA를 선택하였는가?
- **선택된 DA의 단점에 대한 대책 설계**
  - 관련 위험성 분석(문제 발생 가능성과 발생 시 피해 규모 등)
  - 수용할 수 없는 위험성이라면 위험성 관리 방안 제시 및 설계 반영
    - 발생 가능성 낮추기
    - 발생 시 피해 규모 줄이기

**Decision 표 예시**

| QA ID | QA Title | Analysis | Approach #1 주차장에서 번호 인식 수행 **(Selected)** | Approach #2 1차적으로 주차장에서 처리, 불가이면 중앙서버에서 처리 |
|---|---|---|---|---|
| QA-01 | 입차 성능 | Pros | (+) 이미지 전송 오버헤드를 제거 | (+) |
| | | Cons | (-) 번호인식 장치 오작동 시 입차 처리 불가 | (-) |
| QA-02 | 출차 성능 | Pros | (+) | |
| | | Cons | (-) 번호인식 장치 오작동 시 출차 처리 불가 | |
| QA-03 | 번호판추가 유지보수성 | Pros | 없음 | (++) |
| | | Cons | (--) | |
| QA-04 | 번호인식 정확도 | Pros | 해당없음 | |
| | | Cons | (-) 임베디드 기기 특성상 번호 인식 정확도가 낮을 수 있음 | (--) |
| 구축 및 운영 비용 | | Pros | | |
| | | Cons | | |

## Where We are Now in AD (p.91)

(목차는 위와 동일. 이번 단계: **5. Architectural Design Description** — 5.1 Structure View, 5.2 Behavior View, 5.3 Deployment View)

## 5. Architectural Design Description 템플릿

### 5.1. Structure View (p.92–93)

> **Deployment model에서 표시된 각 노드 중에서 SW 컴포넌트가 배치되는 노드에 대하여 작성**

#### 5.1.1. Elevator 관리 서버

- 5.1.1.1. System Structure Model — 노드의 컴포넌트 다이어그램 (p.32 그림)
- 5.1.1.2. Component List

| Layer | Component | Component Responsibility | Provided Interfaces | Provided Interfaces 설명 |
|---|---|---|---|---|
| presentation | Elevator관리UI | … | N/A | |
| business logic | Elevator관리 | … | IElevator관리 | … |
| business logic | ElevatorScheduler | … | IElevator선택 | … |
| system access | Elevator제어GW | … | IElevator제어 | … |
| data access | Elevator상태관리 | … | IElevator상태갱신 | … |
| | | | IElevator상태조회 | … |

#### 5.1.2. Elevator 제어 서버

- 5.1.2.1. System Structure Model — 노드의 컴포넌트 다이어그램 (p.33 그림)
- 5.1.2.2. Component List — 5.1.1.2와 같은 형식

### 5.2. Behavior View (p.94)

> **Detailed UC 3개에 대해 작성 (QA 달성과 관련이 있을수록 좋음)**

- 5.2.1. UC-01 Elevator관리 — 노드 구획(`:Elevator 관리 서버`, `:Elevator 제어 서버`)을 포함한 시퀀스 다이어그램 (p.47 흐름과 동일)

### 5.3. Deployment View (p.95)

#### 5.3.1. Deployment Model

(p.57 Deployment Diagram과 동일)

#### 5.3.2. Deployment Specification

| Name | Description | Deployed BL Components |
|---|---|---|
| 관리자 PC | | 없음 |
| Elevator 관리 서버 | | Elevator관리, ElevatorScheduler |
| Elevator 제어 서버 | | Elevator이동, Elevator상태관리 |
| Elevator DB 서버 | | 없음 |

## Deployment Specification 작성 방법 (p.97)

- Describe each node shown in the infrastructure model
  - For each node, **specify its role in terms of both functionality and quality attributes (QA)**.
  - If there are **multiple instances**, **describe the role of each instance separately**.
- Deployed BL (Business Logic) Components
  - List the business logic components among those deployed to the node.

| Name | Description | Deployed BL Components |
|---|---|---|
| 관리자 PC | | 없음 |
| Elevator 관리 서버 | • Primary 1대의 역할<br>• Hot Spare 1대의 역할<br>• 왜 그와 같은 구성을 하였는지? | Elevator관리, ElevatorScheduler |
| Elevator 제어 서버 | • Specify its role in terms of both functionality and quality attributes<br>• Describe the role of each instance separately | Elevator이동, Elevator상태관리 |
| Elevator DB 서버 | | 없음 |

> 오른쪽 그림: Structure View: Elevator 제어 서버 — business logic layer의 Elevator 이동(초록)과 Elevator 상태관리(파랑)를 표에서 같은 색으로 대응시킴

---

## Q&A (p.98)
