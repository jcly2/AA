# Architectural Design Description <!-- (제시된 Diagram 및 표 양식만 작성) -->
<!-- docx 제외·숨김 시작: 5장은 양식상 "제시된 Diagram 및 표 양식만 작성"하므로, Structure View 앞의 구조 설명(범위, 4장 결정 반영표, 컴포넌트 식별 규칙, 4장 이름 대응표)은 근거 확인용으로 md 원문에만 두고 미리보기·docx에는 나오지 않게 주석으로 숨긴다. 기존 "작성 규칙" 주석과 겹치지 않도록 그 앞뒤에서 주석을 나눈다.
4장에서 고른 설계안을 세 View로 기술한다. 노드 구성은 4장 끝의 "노드 구성 종합" 표(현재 규모)를 따른다.

**범위**: 이 장은 상세 UC(UC-01~05)와 QA-01~05를 실현하는 컴포넌트만 그린다. 같은 노드가 맡는 다른 UC(UC-06~15)의 컴포넌트, 즉 대여·반납 노드의 예약·결제수단·미결제 결제·관제·정비 조치, 후속 처리 노드의 재배치 추천은 범위 밖이라 그리지 않는다. 다만 4장 노드 표·그림 4-1·그림 4-25에서 대여·반납 노드에 배치한 예약처리(ProcessReservation)는 4장과 블럭 구성을 맞추려고 컴포넌트와 IReservation만 그리고, 그 예약 기록·결제 연결은 그리지 않는다. 조회 노드는 UC-06~15의 조회만 맡지만 SW 컴포넌트가 배치되는 노드이므로, 작성 방법에 따라 Structure View를 두고 그 노드의 컴포넌트(QueryStation)만 그린다.

| 4장 결정 | 이 장에 반영한 곳 |
| --- | --- |
| QA-01 DA #1 처리 유형별 전용 자원 분리 | SW 컴포넌트가 배치되는 노드 4종(대여·반납, 후속 처리, 장비 감시, 조회)마다 Structure View를 둔다. 조회 노드는 조회용 복제본을 읽어 조회 급증이 반납·대여로 번지지 않게 한다. 장치 요청은 응답을 받을 노드의 Gateway가 보낸다. 거래·정산·장비 상태 DB와 조회용 복제본에는 노드별 DAC가 따로 붙는다 |
| QA-02 DA #1 다중 처리 노드와 DB lease 재배정 | 대여·반납 노드 3대가 Load Balancer [2] 뒤에서 모두 처리한다. RecoverInterrupted 컴포넌트가 있고, DB 서버는 원본과 동기 대기를 함께 둔다(그림 5-17). 장애 시 처리 인수는 그림 5-16 |
| QA-03 DA #1 정산 노드들이 대상을 나누어 가져감 | 후속 처리 노드 6대의 SettleFees가 정산 DB에서 대상을 가져간다. PayFee는 write-ahead 결제 기록을 쓴다(그림 5-14·5-15) |
| QA-04 DA #2 적응형 조회 주기 | MonitorEquipment는 안에 ScheduleCheck·RecheckDevice·JudgeFault를 둔 복합 컴포넌트다(그림 5-5·5-6·5-13) |
| QA-05 DA #1 복제된 메시지 큐와 판정 작업자 풀 | 후속 작업 큐 브로커 [3]을 둔다. 대여·반납 노드는 InspectionQueueGW로 적재하고, 후속 처리 노드는 InspectionFrontController로 받는다. RecheckInspection이 재투입한다(그림 5-9·5-10·5-11) |

**컴포넌트 식별 규칙**: 컴포넌트 유형은 입출력 위치로 정한다. 층은 위에서 아래로만 호출한다(Layer).

| 상황 | 컴포넌트 유형 | Layer |
| --- | --- | --- |
| 다른 노드·장치·앱에서 들어오는 입력 | Front Controller | presentation |
| 기능 처리 | 업무 컴포넌트 | business logic |
| 다른 노드·장치·외부 시스템으로 나가는 출력 | Gateway(GW) | system access |
| DB·저장소 접근 | Data Access Component(DAC) | data access |

이용자 앱은 개발 범위 밖이다(2장 가정 2). 그래서 presentation 층에는 UI가 없고, 앱 요청을 받는 Front Controller만 있다. Timer Actor(장비점검·결제처리)는 노드의 스케줄러가 주기마다 호출하는 제공 인터페이스(ICheckCycle·ISettlementCycle)로 나타낸다.
(docx 제외·숨김 1/2 끝) -->
<!-- 작성 규칙: **컴포넌트 명명**: 작성안내의 명명 지침을 따른다. 업무 컴포넌트는 유스케이스의 기능을 동사로(반납처리, 파손판정 등), Front Controller는 뒤에 오는 업무 컴포넌트를 대표하는 이름 + FrontController(ReturnFrontController, RentalFrontController, InspectionFrontController), Gateway는 접근하는 장치·외부 시스템 + GW(잠금 장치GW 등) 또는 여러 장치에 같은 목적으로 접근하면 목적 + GW(상태조회GW, 판정작업전달GW), DAC는 관리하는 데이터 + DAC(거래DAC, 정산DAC, 장비상태DAC, 반납영상DAC, 거래복제본DAC)로 짓는다. 인터페이스 이름은 호출하는 쪽이 아니라 동작 결과로 짓는다(I태그인식통보, I대여처리요청 등). -->

<!-- 작성 규칙: **인터페이스 명세**: 각 노드 Component List의 "Provided Interfaces 설명"에 기능 설명과 operation(· operation(인자: 타입): 반환)을 함께 적는다. Behavior View의 message는 이 operation과 이름·인자가 같다. 인자의 타입은 이름이 뜻하는 값(ID·시각·금액 등)이며, 반환 타입의 내용은 각 UC의 응답과 같다. 인터페이스 이름은 구현 방식이 아니라 기능으로 지었다. 예를 들어 I조회요청은 장치 종류나 프로토콜을 드러내지 않는다. 장치·외부 시스템의 인터페이스(2장)는 Gateway가 감싸므로, 장치 프로토콜이 바뀌어도 Gateway만 바뀐다. 다른 노드와 같은 컴포넌트의 인터페이스는 처음 나온 노드(대여·반납 노드 등)에만 operation을 적는다. -->

<!-- 작성 규칙: **4장과의 이름 일관성**: 컴포넌트·인터페이스·노드 이름은 4장 그림·표와 같다. 4장 컴포넌트는 "한글 (영문)"이고 이 장은 그 영문을 쓴다(예: ProcessReturn, RecoverInterrupted, SettleFees, ScheduleCheck·RecheckDevice·JudgeFault·StatusQueryGW, InspectionQueue, TransactionDAC, IReturnNotice, IRental, IStatusQuery). 4장에 없던 컴포넌트(FrontController, LockGW 같은 GW, PayFee 등)는 이 장에서 처음 식별한 것이며 Component List에 적는다. 4장 그림 4-1의 ITransactionRecord는 Client별로 나누었다(ISP): IReturnRecord, IRentalRecord, ITakeover, IRentalRestriction, IInspectionRecord, IDockService. 같은 이유로 SettlementDAC의 인터페이스는 ISettlementRecord·IPaymentRecord·IBillingKey로, EquipmentStatusDAC의 인터페이스는 IEquipmentStatusRecord·IDeviceFault로 나누었다. 4장에서 MonitorEquipment 안의 부품이던 StatusQueryGW는 장치로 나가는 출력이므로 이름은 그대로 두고 system access 층에 둔다. 4장의 InspectionQueue는 후속 작업 큐 브로커에 배포하는 큐(일반·재투입)이며, 대여·반납 노드는 InspectionQueueGW로 적재하고 후속 처리 노드는 InspectionFrontController로 받는다. -->

<!-- docx 제외·숨김 2/2 시작
**4장 이름과의 대응**: 3장은 기능을 한글로 적고, 4장은 컴포넌트를 "한글 (영문)"으로 적는다(예: 반납처리 (ProcessReturn)). 이 장은 그 영문 이름을 쓰고, 인터페이스·Port·operation은 4장과 같은 영문 이름을 쓴다. 노드 이름과 공유 데이터 이름(`[대여 정보]` 등), 2장 External Interface의 operation(Gateway와 장치·외부 시스템 사이의 message)은 한글 그대로 둔다. 4장 그림·표와 이름이 달라지거나 이 장에서 처음 나오는 것은 다음과 같다. 각 인터페이스의 operation은 Component List의 "Provided Interfaces 설명"에 `· operation(인자): 반환`으로 적었고, Behavior View의 message와 이름·인자가 같다.

| 4장 | 5장 | 이유 |
| --- | --- | --- |
| ITransactionRecord (그림 4-1) | IReturnRecord, IRentalRecord, ITakeover, IRentalRestriction, IInspectionRecord, IPendingInspection, IDockService | 쓰는 컴포넌트별로 나눔(ISP) |
| ISettlementRecord (그림 4-1) | ISettlementRecord, IPaymentRecord, IBillingKey | 쓰는 컴포넌트별로 나눔(ISP). 결제 기록·빌링키는 이 장에서 처음 식별한 PayFee가 씀. 4장 그림 4-12·4-14에서 한 트랜잭션으로 부르는 applyPaymentResult·applySettlementResult는, 대여 ID가 있는 결제이면 applySettlementResult 하나로 묶고(결과 반영 한 트랜잭션), 제한 표시를 커밋 전에 걸도록 commitSettlementResult·rollbackSettlementResult·releaseRestriction을 더함 |
| IEquipmentStatusRecord (그림 4-1·4-15) | ICheckAssignment, IEquipmentStatusRecord, IAbnormalDevice, IDeviceFault | 쓰는 컴포넌트(MonitorEquipment의 부품 셋, 대여·반납 노드의 업무 컴포넌트)별로 나눔(ISP). 판정 기록은 4장 이름을 그대로 씀 |
| IReplicaQuery (그림 4-1) | ISettlementSource | 후속 처리 노드가 쓰는 읽기(확정 대여, 시스템 귀책 취소 예약, 대여 제한 표시)만 남겨 기능 이름으로 바꿈 |
| IInspectionJob (그림 4-1, InspectionQueue가 제공) | IInspectionJob(적재), IInspectionRequeue(재적재), 둘 다 InspectionQueueGW가 제공. 브로커 쪽은 IInspectionDelivery | 쓰는 컴포넌트별로 나눔(ISP). 큐는 노드 밖 브로커에 있으므로 노드 안에서는 GW가 제공함 |
| IReturnNotice (그림 4-1, 장치가 직접 부름) | ITagNotice(ReturnFrontController) → IReturnNotice(ProcessReturn) | 장치 통보를 presentation 층 FrontController가 받음. 앱 요청도 같은 이유로 IRentalRequest(RentalFrontController) → IRental(ProcessRental) |
| ILockControl (그림 4-1) | ILock, IUnlock, ILockStatus | 쓰는 컴포넌트별로 나눔(ISP) |
| rDevice (그림 4-1의 장치 Port 하나) | GW마다 장치 인터페이스별 Port(rLockDevice, rKioskDevice 등) | 장치 통신을 system access 층 GW로 옮김 |
| StatusQueryGW (그림 4-15, MonitorEquipment의 부품) | StatusQueryGW (system access 층) | 장치 통신을 system access 층에 모음 |
| InspectionQueue (그림 4-1의 큐) | InspectionQueue (main·requeue), InspectionQueueGW | 큐는 브로커에 배포하고, 노드에서는 GW가 적재함 |
| – | ReturnFrontController, RentalFrontController, InspectionFrontController, LockGW, KioskGW, CameraGW, PaymentGW, PushGW, PayFee | 이 장에서 처음 식별 |
| – | ICheckCycle, ISettlementCycle(Timer 주기 호출), IFeePayment, IPaymentApproval | 이 장에서 처음 식별(Timer의 호출 경로, PayFee·PaymentGW의 인터페이스) |
| ILockControl·IDisplay·ICapture·IDeviceStatus 등 장치·외부 시스템과 맞닿은 인터페이스 (그림 4-1) | 노드 안: ILock·IDisplay·ICapture·IStatusQuery 등(GW가 제공). 노드 밖: ILockDevice, IKioskDevice, ICameraDevice, IDeviceStatus, IAppPush, IPaymentService, IImageArchive, ITransactionQuery, ITransactionData, ISettlementData, IEquipmentStatusData, IInspectionDelivery | 노드 밖 장치·외부 시스템·DB의 인터페이스는 Structure View 아래쪽 끝(socket)에만 그리는 경계 인터페이스로, 이 장에서 이름 붙였다. 제공 쪽의 구현(DB 제품·서버·큐)을 드러내지 않도록 2장 External Interface의 기능 이름이나 맡은 데이터로 지었다(예: 앱 푸시 인터페이스 → IAppPush, 거래 DB → ITransactionData). Component List에는 없다 |

docx 제외·숨김 끝 -->

## Structure View
Deployment Model(그림 5-17)의 노드 중 SW 컴포넌트가 배치되는 노드는 대여·반납 노드, 후속 처리 노드, 장비 감시 노드, 조회 노드의 4종이며, 노드마다 Structure View를 아래에 그린다. Load Balancer, DB 감시 노드, DB·브로커·저장소 서버에는 상용 소프트웨어만 두고 직접 만드는 컴포넌트가 없어 Structure View를 그리지 않는다. 여러 노드에 있는 같은 이름의 컴포넌트(GW, DAC)는 같은 배포 단위이며, 각 노드의 그림과 Component List에는 그 노드에서 쓰는 인터페이스만 나타낸다

<!-- docx 제외·숨김(Structure View 표기 규칙, 12-14): 표기: 노드 안의 메서드 호출 Port에는 stereotype을 달지 않고, 노드 밖과 통신하는 Port에만 통신 방식과 상대 수 [n]을 적는다(Load Balancer를 거쳐 들어오는 FrontController의 Port는 상대가 가상 IP 1개라 [1]). Port는 인터페이스마다 1개이며 컴포넌트 안에 "Port 이름: 인터페이스"로 적는다. system access와 data access는 business logic 아래의 같은 단계로 나란히 두며 서로 호출하지 않는다. Strict 버전에서 층이 다르면 ball을 아래 층 경계에 둔다. {…}는 노드 대수만큼의 인스턴스와 인스턴스마다의 동시 연결·주기 등 한도이며, 부품 컴포넌트는 큰 컴포넌트와 같아 생략한다. -->

## 대여·반납 노드
## System Structure Model
<Simplified version>

**그림 5-1. 대여·반납 노드 Structure View (Simplified)**
![대여·반납 노드 Structure View Simplified](../diagrams/draw_io/png/ch5_structure_rental_simple.png)
범례: 그림 5-2와 같다. 단, Simplified 버전이라 Port·use 의존 화살표를 그리지 않고, 노드 안의 제공·요구 연결은 맞물린 ball·socket 기호로만 나타낸다. 인터페이스의 operation은 Component List에 있다. ProcessReservation의 예약 기록·결제 연결은 UC-01~05 범위 밖이라 그리지 않았다.

<Strict version>

**그림 5-2. 대여·반납 노드 Structure View (Strict)**
![대여·반납 노드 Structure View Strict](../diagrams/draw_io/png/ch5_structure_rental_strict.png)
범례: «layer» 탭 묶음 = Layer, 층 사이 점선 화살표 = Layer 의존(위 → 아래), 아이콘이 있는 사각형 = Component, {…} = Component Multiplicity, 경계의 작은 사각형 = Port(p = 제공, r = 요구. «HTTP»·«TCP»·«AMQP»·«HTTPS»·«SQL» [n] = 노드 밖과의 통신 방식·상대 수), ○(ball) = 제공 인터페이스, 반원(socket) = 요구 인터페이스, ball과 socket이 맞물린 기호 = 노드 안의 제공·요구 연결(Simplified), socket → ball 점선 화살표 = use 의존(Strict), 선 위 검은 점 = 갈림·합류(점 없는 교차는 연결 아님), 위쪽 끝 ball·socket = 노드 밖에서 오는 요청·주기 호출, 아래쪽 끝 socket = 노드 밖 장치·외부 시스템·DB의 인터페이스, 그림 제목 [n] = 노드 대수. ProcessReservation의 예약 기록·결제 연결은 UC-01~05 범위 밖이라 그리지 않았다.<!-- 원본: `../diagrams/tools/gen_ch5_structure.py`(실행하면 `../diagrams/draw_io/ch5_structure_rental_{simple,strict}.drawio` 생성), PNG: `../diagrams/draw_io/png/ch5_structure_rental_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **Layer**: 층은 아래로만 호출한다. 앱 요청과 장치 통보는 Front Controller가 받아 업무 컴포넌트를 부른다.
- **Gateway와 DAC**: 장치·외부 시스템·브로커는 Gateway로, DB는 DAC로만 접근한다.
- **대여·반납 경로 격리 (QA-01)**: 반납·대여 처리에 전용 노드를 두고(Increase Resources), TransactionDAC은 이 노드에서 반납 전용 연결 70과 대여·예약 연결 80을 따로 쓴다(반납이 다른 처리와 연결을 다투지 않게 계정을 나눔). 같은 거래 DB를 쓰는 후속 처리·장비 감시 노드의 TransactionDAC에는 그룹 연결 상한(판정 20·정산 5, 장비 감시 10)을 두어 반납·대여 쓰기를 밀어내지 않게 한다(Limit Event Response). ProcessReturn·ProcessRental은 다른 노드를 동기로 호출하지 않고, 판정 작업은 InspectionQueueGW로 비동기 적재만 한다(그림 5-9).
- **노드 장애 정리 (QA-02)**: RecoverInterrupted가 lease가 지난 처리 행을 소유 노드가 멈춘 것으로 보고(Exception detection: Timeout), ITakeover로 넘겨받아(Reconfiguration), 잠금 상태를 조회한 뒤 처리를 이어 간다(Retry). TransactionDAC은 처리 행 버전으로 늦은 확정을 거부한다(Time stamp). ProcessReturn은 중복·재전송 통보에 기존 결과를 돌려주고(Increase competence set), 잠금 장치가 응답하지 않으면 "확인 필요"로 두고 EquipmentStatusDAC으로 그 장치의 "응답 없음"을 기록한다(Exception handling). 노드는 처리 상태를 메모리에 두지 않는다.
- **DB 이중화 (QA-02)**: TransactionDAC은 원본에만 쓴다. 원본 1대가 모든 쓰기를 받고 동기 대기 2대가 커밋 로그를 받아 두다가 원본이 멈추면 1대가 승격되는 Active-Standby 구성이다(Passive Redundancy). 구성은 그림 5-17에 있다.

**Multiplicity**: 그림 제목의 [3]처럼 컴포넌트마다 인스턴스 3개(노드마다 1개)를 둔다. 처리량만 보면 1대로 충분하지만(4장: 약 2.3 core), 노드 장애에도 처리를 이어 가도록 3대가 모두 처리한다(QA-02). 노드 안에서는 동시 처리 약 360건을 받고, TransactionDAC 연결 상한(반납 전용 70, 대여·예약 80)이면 연결을 기다리지 않는다(QA-01). ReturnFrontController는 인식 리더기의 상시 TCP 연결을 Load Balancer를 거쳐 3대가 나누어 받고, 1대가 멈추면 리더기가 남은 노드로 다시 연결한다.

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| presentation | RentalFrontController | 이용자 앱의 대여·예약 요청(HTTP, Load Balancer 경유)을 받아 인증을 확인하고 대여는 ProcessRental에, 예약은 ProcessReservation에 넘긴다. 같은 요청 ID의 재요청은 대여는 ProcessRental이(UC-02 E3), 예약은 ProcessReservation이 걸러낸다 | IRentalRequest | 이용자 앱의 대여·예약 요청. ProcessRental의 IRental, ProcessReservation의 IReservation과 operation이 같고, FrontController가 인증 확인을 더한다<br>· rentBike(userId: UserId, bikeId: BikeId, requestId: RequestId): RentalResult<br>· reserveBike(userId: UserId, bikeId: BikeId, requestId: RequestId): ReservationResult |
| presentation | ReturnFrontController | 인식 리더기의 상시 TCP 연결에서 태그 인식 통보를 받아 ProcessReturn에 넘기고, 처리 결과가 나오면 수신 확인을 보낸다. 수신 확인을 받지 못한 리더기는 다른 노드로 다시 보낸다(QA-02) | ITagNotice | 태그 인식 통보(거치대 ID, 자전거 ID, 인식 시각, 통보 일련번호)<br>· notifyTag(dockId: DockId, bikeId: BikeId, tagTime: DateTime, noticeSeq: long): Ack |
| business logic | ProcessReturn | UC-01 단계 1~5(반납 확정·키오스크 표시)와 6~7(이용자 알림), A1·A2·E1~E5: 반납 처리 행 시작, 잠금, 반납 확정 커밋([판정 작업] 함께 기록), 키오스크 표시, 이용자 알림, 판정 작업 적재. 잠금 결과를 끝내 모르면 잠금 장치를 "응답 없음"으로 기록(E3). 표시·알림 실패는 노드 운영 로그에 남기고 알림을 한 번 다시 요청한다(E4. 공유 데이터가 아니므로 DAC를 거치지 않는다) | IReturnNotice | 반납 접수. 같은 자전거의 중복·지연 통보는 기존 결과를 돌려준다<br>· acceptReturn(dockId: DockId, bikeId: BikeId, tagTime: DateTime, noticeSeq: long): ReturnResult |
| business logic | ProcessRental | UC-02: 대여 제한·자전거 상태·거치대 서비스 상태 확인, 선점(본인 예약 자전거는 예약을 "대여 전환", A1), 잠금 해제, 대여 확정. 해제 실패·결과 불명이면 대여를 취소하고 잠금 장치 이상을 기록한다(E1·E2). 예약 자전거였다면 cancelRental이 예약을 시스템 귀책 취소로 바꾸고, 환불 대기는 후속 처리 노드의 SettleFees가 등록한다. 키오스크 표시 실패는 노드 운영 로그에 남긴다(E4. 공유 데이터가 아니므로 DAC를 거치지 않는다) | IRental | 대여 요청. 같은 요청 ID는 한 번만 처리한다<br>· rentBike(userId: UserId, bikeId: BikeId, requestId: RequestId): RentalResult |
| business logic | ProcessReservation | UC-09 자전거 예약 관리·수수료 결제(UC-01~05 밖이지만 4장 QA-01 노드 표에서 이 노드에 배치). 예약 수수료 결제 요청을 포함하지만, 예약 기록·결제 연결은 이 장의 UC 범위(UC-01~05) 밖이라 Structure View에 그리지 않는다. 예약 자전거의 대여 전환은 ProcessRental이 한다(UC-02 A1) | IReservation | 자전거 예약. 같은 요청 ID는 한 번만 처리한다<br>· reserveBike(userId: UserId, bikeId: BikeId, requestId: RequestId): ReservationResult |
| business logic | RecoverInterrupted | 2초마다 lease가 지난 "반납 처리 중"·"대여 처리 중" 행을 넘겨받아, 잠금 상태 조회로 확정·취소·"확인 필요"로 정리한다(QA-02). 정리 결과에 따라 키오스크 표시와 이용자·관제 관리자 알림을 요청하고, 상태 조회에도 응답이 없으면 잠금 장치를 "응답 없음"으로 기록한다. 정리를 커밋하고 3초 뒤 잠금 상태를 한 번 더 조회해, 정리에 쓴 값과 다르면(1초 가정을 넘어 늦게 도착한 옛 노드의 명령) 그 자전거와 대여를 "확인 필요"로 바꾸고 관제 관리자에게 알린다. 그 사이 그 자전거에 새 처리가 시작되었으면 재확인하지 않고, 재확인에 응답이 없으면 정리 결과를 그대로 둔다(QA-02). 판정 작업은 적재하지 않는다: confirmReturn이 [판정 작업]을 "대기"로 함께 기록하므로 후속 처리 노드의 RecheckInspection이 40초 뒤 재투입한다(QA-05). 노드 안 스케줄러가 2초마다 부른다. 2장의 Timer Actor가 아닌 시스템 내부 주기 동작이라 제공 인터페이스를 두지 않는다 | N/A | |
| system access | LockGW | 잠금 장치 인터페이스(TCP)로 잠금·해제 명령과 상태 조회를 보낸다. 응답 시간 초과 1초 | ILock | 잠금 명령 (ProcessReturn이 씀)<br>· lock(dockId: DockId): LockResult |
|  |  |  | IUnlock | 해제 명령 (ProcessRental이 씀)<br>· unlock(dockId: DockId): UnlockResult |
|  |  |  | ILockStatus | 결과를 모르는 명령 뒤의 상태 확인 (ProcessReturn·ProcessRental·RecoverInterrupted가 씀). 쓰는 컴포넌트마다 필요한 operation만 보도록 4장의 I잠금제어를 셋으로 나누었다(ISP)<br>· queryLockStatus(deviceId: DeviceId): LockStatus |
| system access | KioskGW | 키오스크 인터페이스(TCP)로 표시 요청을 보낸다 | IDisplay | 거치대 표시 요청(반납 확정, 재거치 안내, 대여 가능, 정비 필요 등)<br>· requestDisplay(dockId: DockId, content: DisplayContent): DisplayResult |
| system access | InspectionQueueGW | 후속 작업 큐 브로커(AMQP)에 판정 작업을 적재한다. 브로커 2대 이상에 기록된 뒤 성공을 응답한다 | IInspectionJob | 판정 작업을 일반 큐에 등록 (ProcessReturn이 씀)<br>· enqueueJob(jobId: JobId, rentalId: RentalId?, bikeId: BikeId, dockId: DockId): EnqueueResult (rentalId?: 재배치 거치(UC-01 A1)는 대여가 없어 비워 둔다. requeueJob·runInspection도 같다) |
| system access | PushGW | 앱 푸시 인터페이스(HTTPS)로 알림 발송을 요청한다. 알림 키로 중복을 거른다 | INotification | 수신자·알림 유형·알림 키로 발송 요청. 같은 알림 키는 한 번만 발송한다(장비 감시의 통신 단절 관제 알림은 키 = 대여소 ID·첫 판정 시각)<br>· sendNotification(recipient: RecipientId, notificationType: NotificationType, notificationKey: NotificationKey): AcceptResult |
| data access | TransactionDAC | 거래 DB 접근. 처리 행 lease·버전 조건부 갱신, 부분 고유 제약, 연결 상한(반납 전용 70, 대여·예약 80, 후속 처리 노드의 판정 20·정산 5, 장비 감시 10) | IReturnRecord | 반납 처리 행 시작·확정·해제, lease 연장 (ProcessReturn이 씀). startReturn은 같은 자전거가 "반납 처리 중"이거나 이미 처리한 통보면 새 행을 만들지 않고 기존 결과를 담아 돌려준다(A2). extendLease는 잠금 명령을 다시 보내기 전에 lease를 연장한다(4장 QA-02). recordAbnormalTag는 [확인 필요 목록]에 이상 태그를 기록한다. E1.2(등록됐지만 반납 대상 아님)에서만 [자전거 상태]를 "확인 필요"로 바꾸고, A2 지연 통보는 그 대여를 바꾸지 않고 목록에만 기록한다.<br>· startReturn(bikeId: BikeId, dockId: DockId, tagTime: DateTime, noticeSeq: long, nodeId: NodeId): WorkItem (새 처리 행, 또는 기존 결과. 이미 처리한 통보이거나 인식 시각이 진행 중인 대여의 대여 시각보다 이른 지연 통보(UC-01 A2)면 새 처리를 시작하지 않는다)<br>· confirmReturn(rentalId: RentalId, version: int, lockedAt: DateTime, returnDockId: DockId): ConfirmResult (판정 작업 jobId 포함)<br>· confirmRedeployDocking(bikeId: BikeId, version: int, dockId: DockId): ConfirmResult (판정 작업 jobId 포함)<br>· releaseReturn(rentalId: RentalId, version: int): WorkResult<br>· markReturnNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult<br>· recordAbnormalTag(dockId: DockId, bikeId: BikeId, reason: Reason): void<br>· extendLease(rentalId: RentalId, version: int): ExpiresAt |
|  |  |  | IRentalRecord | 대여 처리 행 시작·확정·취소, lease 연장 (ProcessRental이 씀). extendLease는 해제 명령을 다시 보내기 전에 lease를 연장한다(4장 QA-02). 반납·대여 처리 행마다 쓰는 컴포넌트가 달라 IReturnRecord와 같은 이름의 operation을 각각 둔다. startRental은 한 트랜잭션에서 이용자의 대여 제한 표시(거래 DB. 미결제 요금·결제 확인 중은 정산 처리가, 결제수단 미등록은 결제수단 관리(UC-07)가 갱신)와 진행 중인 대여·예약, [자전거 상태], 거치대 서비스 상태를 확인한다. 대여할 수 있으면 본인 예약 자전거(예약 만료 시각 이전)의 예약을 "대여 전환"하고 [대여 정보]에 예약 ID를 남겨, 그 예약의 수수료 [결제 기록](결제 대상 = 예약 ID)과 이어지게 한다(A1). 그리고 자전거를 선점하고, 대여 시작 시점의 [요금 정책] 버전으로 [대여 정보]와 처리 행을 만든다. 대여할 수 없으면 행을 만들지 않고 거절 사유·해결 방법과 같은 대여소의 대여 가능 자전거 수를 돌려준다(A2·A3). 처리 행의 고유 키는 요청 ID이며, 같은 요청 ID면 진행 중인 처리는 그 결과를 기다려, 완료된 처리는 기존 결과를 돌려준다(E3, 4장 QA-02). cancelRental은 [대여 정보]를 취소하고 [자전거 상태]를 "정비 필요" 또는 "확인 필요"(이때 [확인 필요 목록]에도 기록)로 바꾸며, 예약 자전거면 예약을 "취소(시스템 귀책)"로 바꾼다(E1·E2). 다만 넘겨받은 뒤 "잠김"으로 확인한 취소(QA-02)는 장치 이상이 아니므로 [자전거 상태]를 "대여 가능"으로 되돌린다(이용자 앱에 다시 시도 안내).<br>· startRental(userId: UserId, bikeId: BikeId, requestId: RequestId, nodeId: NodeId): StartResult (처리행, 또는 거절 사유·해결 방법·대여 가능 자전거 수)<br>· confirmRental(rentalId: RentalId, version: int, unlockedAt: DateTime): ConfirmResult<br>· cancelRental(rentalId: RentalId, version: int, reason: Reason): WorkResult<br>· extendLease(rentalId: RentalId, version: int): ExpiresAt |
|  |  |  | ITakeover | lease가 지난 반납·대여 처리 행 넘겨받기와 정리 (RecoverInterrupted가 씀). 정리 operation은 IReturnRecord·IRentalRecord의 같은 이름 operation과 같은 lease·버전 조건부 갱신이다. 처음 처리하는 쪽과 넘겨받아 정리하는 쪽이 쓰는 operation이 달라 나누었다(ISP)<br>· takeOverExpired(nodeId: NodeId, maxCount: int): WorkItemList (반납·대여 처리 행)<br>· confirmReturn(rentalId: RentalId, version: int, lockedAt: DateTime, returnDockId: DockId): ConfirmResult (판정 작업 jobId 포함)<br>· releaseReturn(rentalId: RentalId, version: int): WorkResult<br>· markReturnNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult (정리 뒤 재확인에서 잠금 상태가 정리에 쓴 값과 다를 때도 쓴다. 그 자전거에 새 처리가 시작되었으면 바꾸지 않는다)<br>· confirmRental(rentalId: RentalId, version: int, unlockedAt: DateTime): ConfirmResult<br>· cancelRental(rentalId: RentalId, version: int, reason: Reason): WorkResult<br>· markRentalNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult (대여 처리 행을 정리한 뒤 재확인에서 잠금 상태가 정리에 쓴 값과 다를 때 그 대여와 자전거를 "확인 필요"로 바꾸고 [확인 필요 목록]에 기록. 그 자전거에 새 처리가 시작되었으면 바꾸지 않는다) |
| data access | EquipmentStatusDAC | 장비 상태 DB 접근 (장비 감시 노드에도 같은 컴포넌트를 둔다) | IDeviceFault | 잠금 장치의 실패·무응답 기록 (드묾)<br>· recordDeviceFault(deviceId: DeviceId, fault: FaultType, recordedAt: DateTime): void |

## 후속 처리 노드
## System Structure Model
<Simplified version>

**그림 5-3. 후속 처리 노드 Structure View (Simplified)**
![후속 처리 노드 Structure View Simplified](../diagrams/draw_io/png/ch5_structure_followup_simple.png)
범례: 그림 5-4와 같다. 단, Simplified 버전이라 Port·use 의존 화살표를 그리지 않고, 노드 안의 제공·요구 연결은 맞물린 ball·socket 기호로만 나타낸다. 인터페이스의 operation은 Component List에 있다.

<Strict version>

**그림 5-4. 후속 처리 노드 Structure View (Strict)**
![후속 처리 노드 Structure View Strict](../diagrams/draw_io/png/ch5_structure_followup_strict.png)
범례: 그림 5-2와 같다. SettleFees와 PayFee는 같은 층의 이웃이라 결합 기호를 옆으로 눕혀 이었다(IFeePayment). ISettlementCycle는 결제처리 Timer가 부르는 주기 호출이다. IInspectionDelivery(후속 작업 큐 브로커의 InspectionQueue)는 구독 연결을 맺어 작업을 받는 쪽(위, InspectionFrontController)과 적재하는 쪽(아래, InspectionQueueGW)에 나누어 그렸다.<!-- 원본: `../diagrams/tools/gen_ch5_structure.py`(→ `../diagrams/draw_io/ch5_structure_followup_{simple,strict}.drawio`), PNG: `../diagrams/draw_io/png/ch5_structure_followup_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **판정 작업자 풀 (QA-05)**: InspectionFrontController가 브로커에서 작업을 받는다(4장 QA-05의 Point-to-Point Messaging 스타일). 노드당 미리 받는 작업은 150건(촬영 대기 포함, 쥐고 있는 메시지는 모두 10초마다 연장), CPU를 쓰는 판정 단계의 동시 실행은 32건이다. InspectDamage는 결과 커밋과 알림 요청을 마친 뒤 처리 완료를 돌려주고, 그때 FrontController가 ack를 보낸다. RecheckInspection은 5초마다 미완료 작업을 재투입 큐에 다시 넣는다(Retry).
- **정산 (QA-03)**: SettleFees는 정산 DB에서 대상을 lease로 가져간다(4장 QA-03의 Repository Style). 결제와 환불은 PayFee에 맡긴다(UC-04 «include»). PayFee는 승인 요청 전에 결제 기록을 커밋하고 그 기록에서 이어 간다(write-ahead, Rollback). SettlementDAC의 부분 고유 제약이 같은 대상의 진행 중 결제를 하나로 막는다(Interlock).
- **읽기 분리 (QA-01)**: 확정된 대여와 시스템 귀책 취소 예약은 TransactionReplicaDAC(조회용 복제본)로 읽는다. 거래 DB에는 판정 결과와 대여 제한 표시만 쓴다.

**Multiplicity**: 그림 제목의 [6]처럼 컴포넌트마다 인스턴스 6개(노드마다 1개)를 둔다. 판정이 필요한 용량은 약 51 core로 5대분이고(4장), 1대가 멈춰도 처리량을 지키도록 예비 1대를 더해 6대가 모두 처리한다(N+1, QA-05). 1대가 멈추면 남은 5대의 판정 처리량은 초당 약 110건이고, 초당 150건 쏠림이 1분 이어져도 추가 대기는 약 22초다(4장 QA-05 ① 행). RecheckInspection의 재투입 기준 40초는 이 최대 대기(처리 최대 약 15초 + 큐 대기 약 22초 = 약 37초)보다 길어 처리 중인 작업을 다시 넣지 않으며, 다시 전달되더라도 결과는 조건부 갱신으로 한 번만 반영되고 촬영이 1회 늘 뿐이다(4장 QA-05). 노드 안에서는 InspectionFrontController가 작업을 150건까지 미리 받고 InspectDamage가 32건을 동시에 판정한다. SettleFees는 대상을 100건씩 가져가고, 정산 대상 등록과 매시간 대사는 등록 lease를 가진 1대만 한다(QA-03). PaymentGW는 노드당 초당 50건(6대 합계 300건)으로 결제 대행 시스템의 허용량 500건 아래에 머문다. TransactionDAC은 판정 연결 상한 20과 정산 연결 상한 5를 넘지 않는다(처리마다 DB 접속 계정을 나눔, QA-01).

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| presentation | InspectionFrontController | 후속 작업 큐 브로커의 후속 작업 큐(재투입 큐 먼저)에서 작업을 받아 InspectDamage에 넘긴다. 처리 중에는 10초마다 보이지 않음 시간을 연장하고, 끝나면 ack를 보낸다. 브로커와는 노드 밖 경계 인터페이스 IInspectionDelivery(AMQP)로 주고받는다: 이 노드가 브로커에 구독 연결을 맺고(Client), 브로커는 그 연결 위로 작업을 전달하며, 이 노드는 같은 연결로 보이지 않음 연장과 처리 완료(ack)를 보낸다. 적재(일반 큐·재투입 큐)는 InspectionQueueGW가 같은 인터페이스로 보낸다. 이 메시지들은 브로커 프로토콜의 메시지라 이 장의 operation으로 정의하지 않는다 | N/A (브로커에서 받음) | |
| business logic | InspectDamage | UC-01 단계 8~11과 A3·E4·E5: 촬영(대기 3초, 재요청·재촬영 1회), 판정, 영상 저장(실패 시 한 번 다시 저장, 다시 실패하면 영상 없는 판정 불가), 결과 조건부 반영, 키오스크 표시, 정비 담당자 알림. 키오스크 표시를 다시 보낼 때(재전달·재투입된 작업, E4 재요청)는 작업 결과를 그대로 보내지 않고, 그 자전거의 현재 [자전거 상태]와 거치 위치를 읽어 자전거가 아직 그 거치대에 있고 상태가 작업 결과와 같을 때만 보낸다(QA-05) | IInspection | 판정 작업 1건 실행. 이미 "완료"인 작업은 촬영 없이 남은 표시·알림만 한다<br>· runInspection(jobId: JobId, rentalId: RentalId?, bikeId: BikeId, dockId: DockId): WorkResult |
| business logic | RecheckInspection | 5초마다 투입 시각 기준 시간(처음 40초, 재투입 뒤 60초)이 지난 작업, 곧 "대기" 작업과 알림 상태 "요청 전"인 "완료" 작업(결과 커밋 뒤 10초가 지난 것)을 최대 175건 가져가(잠긴 행은 건너뛰고 투입 시각을 함께 갱신) 재투입 큐에 넣는다(노드당 초당 약 35건, 그림 5-11). 노드 안 스케줄러가 5초마다 부른다. 2장의 Timer Actor가 아닌 시스템 내부 주기 동작이라 제공 인터페이스를 두지 않는다 | N/A | |
| business logic | SettleFees | UC-05: 등록 lease(10초)를 가진 노드 1대가 정산 대상·환불 대기를 등록하고 매시간 대사한다. 등록 lease 갱신은 노드 안 스케줄러가 3초마다 부른다(1분 주기 Timer와 별개). 각 노드는 대상을 100건씩 가져가 요금을 계산하고 결제·환불·결과 확인을 PayFee에 맡긴다. 대여 ID가 있는 결제(이용 요금·미결제 재결제)의 결과는 SettleFees가 applySettlementResult로 [결제 기록] 결과·정산 상태·[미결제 요금]과 한 트랜잭션에 반영하고, 그 커밋을 확인한 뒤에만 결제 실패 알림을 보낸다(알림 키 = 대여 ID). 대여 제한 표시는 "거는 쪽은 먼저, 푸는 쪽은 나중에" 갱신한다: 제한이 새로 생기면 커밋 전에 표시를 걸고(updateRestriction, 올린 제한 버전) 커밋하며, 제한이 풀리면 커밋한 뒤 releaseRestriction으로 버전을 받아 표시를 지운다. 등록 노드는 주기마다 제한 표시를, 매시간 정산 대상·환불 기록을 정산 DB 기준으로 대사한다. 대사에서 찾은 불일치와 처리 결과(재등록, 5분 목표 위반 경보, 수기 확인 분리)는 [확인 필요 목록]에 남긴다(QA-03) | ISettlementCycle | 결제처리 Timer의 1분 주기 실행<br>· runSettlementCycle(cycleTime: DateTime): void |
| business logic | PayFee | UC-04 요금 결제: write-ahead 결제 기록, 승인 요청, 결과 조회. 넘겨받은 대상의 "승인 요청" 결제는 같은 거래 고유번호로 결과 조회만 한다. 대여 ID가 있는 결제(이용 요금·미결제 재결제)는 결과를 커밋하지 않고 돌려주며, 호출자 SettleFees가 정산 상태와 한 트랜잭션에 반영한다. 대여 ID가 없는 결제(예약 수수료)는 PayFee가 결과를 반영한다. 환불(취소 기록)도 같은 규칙으로 처리하고 환불 완료 알림을 보낸다(QA-03) | IFeePayment | 결제, 결제 결과 확인, 환불, 환불 결과 확인. pay·checkPayment가 돌려주는 PaymentResult는 결제 ID·결과(승인·실패·결제 확인 중·수기 확인 대상)다<br>· pay(requestId: RequestId, targetId: TargetId, userId: UserId, amount: Money, type: PaymentType): PaymentResult<br>· checkPayment(paymentId: PaymentId): PaymentResult<br>· refund(cancelId: CancelId): CancelResult<br>· checkRefund(cancelId: CancelId): CancelResult |
| system access | CameraGW | 카메라 인터페이스(TCP)로 촬영을 요청하고 영상(JPEG)을 받는다. 영상 수신 대역 합계 500Mbps 상한(QA-01) | ICapture | 거치대 촬영 요청<br>· requestCapture(dockId: DockId): Image |
| system access | KioskGW | 대여·반납 노드와 같음 | IDisplay | 대여·반납 노드와 같음 |
| system access | InspectionQueueGW | 대여·반납 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 미완료 판정 작업을 재투입 큐에 적재한다 | IInspectionRequeue | 미완료 판정 작업을 재투입 큐에 다시 등록 (RecheckInspection이 씀). 처음 등록(IInspectionJob, ProcessReturn이 씀)과 쓰는 컴포넌트가 달라 나누었다(ISP)<br>· requeueJob(jobId: JobId, rentalId: RentalId?, bikeId: BikeId, dockId: DockId): EnqueueResult |
| system access | PaymentGW | 결제 인터페이스(HTTPS)로 승인, 거래 결과 조회, 취소를 비동기로 요청한다. 결과(응답 또는 시간 초과 10초)는 비동기 완료로 PayFee에 돌려주므로, 기다리는 동안 작업자를 붙잡지 않는다. 노드당 초당 50건 상한(승인·결과 조회·취소 합계). 동시 대기 상한은 노드당 500건(초당 50건 × 10초)이며, 상한에 닿으면 새 요청은 다음 토큰을 기다린다. 처리량 초과 응답 시 절반으로 감속(QA-03) | IPaymentApproval | 결제 승인, 거래 결과 조회, 결제 취소<br>· requestApproval(billingKey: BillingKey, amount: Money, txNo: TxNo): ApprovalResult<br>· queryTransaction(txNo: TxNo): TransactionResult<br>· requestCancel(originalTxNo: TxNo, cancelTxId: CancelId, cancelAmount: Money): CancelResult |
| system access | PushGW | 대여·반납 노드와 같음 | INotification | 대여·반납 노드와 같음 |
| data access | ReturnImageDAC | 영상 저장소(HTTPS 객체 접근)에 반납 영상을 30일 보관한다. 결과 커밋 전에 저장한다 | IImageRecord | 판정 작업 영상 저장<br>· saveImage(jobId: JobId, image: Image): ImageLocation |
| data access | TransactionDAC | 대여·반납 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 연결 상한은 판정(IInspectionRecord·IPendingInspection) 20, 정산(IRentalRestriction) 5이며 계정을 나누어 건다 | IInspectionRecord | 판정 작업 1건의 처리 (InspectDamage가 씀): 거치대 서비스 상태 조회, 판정 결과 조건부 반영, 알림 상태 갱신<br>· getDockServiceStatus(jobId: JobId, dockId: DockId): ServiceStatus (거치대 서비스 상태와 함께 그 [판정 작업]의 상태·알림 상태, 그 자전거의 현재 [자전거 상태]·거치 위치를 돌려줘, 이미 "완료"인 작업과 다시 보낼 표시가 맞는지를 가려낸다. E4 재요청 전에도 다시 부른다)<br>· applyInspectionResult(jobId: JobId, result: InspectionResult, reason: Reason, imageLocation: ImageLocation): ApplyResult (imageLocation은 영상 없이 "판정 불가"로 처리할 때만 비워 둔다: 촬영 응답 없음, 카메라 고장, 영상 저장 2회 실패. reason에 "영상 없음"·"카메라 고장"·"영상 저장 실패"를 적는다)<br>· updateNotificationState(jobId: JobId, notificationState: NotificationState): void |
|  |  |  | IPendingInspection | 미완료 판정 작업 가져가기(조회와 투입 시각 갱신을 한 번에)와 되돌리기 (RecheckInspection이 씀). 판정 처리(IInspectionRecord)와 쓰는 컴포넌트가 달라 나누었다(ISP)<br>· claimIncompleteJobs(now: DateTime, maxCount: int): JobList (기준 시간이 지난 작업("완료" 작업은 결과 커밋 뒤 10초도 지난 것)을 다른 노드가 잠근 행은 건너뛰고 최대 maxCount건 골라 투입 시각을 갱신하고, 갱신한 행과 직전 투입 시각을 돌려줌. 6대가 서로 다른 행을 가져간다)<br>· revertEnqueuedAt(jobId: JobId, prevEnqueuedAt: DateTime): void (재투입 큐 적재에 실패하면 투입 시각을 되돌려 다음 주기 5초 뒤 다시 고르게 함) |
|  |  |  | IRentalRestriction | 이용자 대여 제한 표시 갱신. 표시를 제한 버전과 함께 저장하고, 지금보다 큰 버전의 갱신만 받는다(오래된 쓰기 거부, QA-03). 같은 버전·같은 값이면 이미 반영된 것으로 보고 성공을 돌려준다(응답을 잃은 뒤의 재요청). 버전은 정산 DB의 시퀀스에서 받은 값이라 롤백되어도 다시 쓰이지 않는다<br>· updateRestriction(userId: UserId, reason: Reason, restricted: boolean, restrictionVersion: long): UpdateResult (반영 여부) |
| data access | TransactionReplicaDAC | 조회용 복제본 접근(읽기 전용) | ISettlementSource | 확정 대여, 시스템 귀책 취소 예약(UC-03 A2, UC-02 E1, UC-01 E1), 대여 제한 표시 읽기 (겹쳐 읽기)<br>· readConfirmedRentals(from: DateTime, to: DateTime): RentalList<br>· readFaultCancelledReservations(from: DateTime, to: DateTime): ReservationList<br>· readRestrictionFlags(): RestrictionFlagList (표시가 걸린 이용자와 제한 버전) |
| data access | SettlementDAC | 정산 DB 접근. [결제 기록]·[취소 기록]의 write-ahead와 부분 고유 제약, [결제 토큰], [확인 필요 목록](대사 불일치·수기 확인 대상), 등록 lease, 정산 대상 lease·버전 | ISettlementRecord | 등록 lease 갱신, 정산 대상·환불 대기 등록, 대사, 대상 가져가기, 정산 결과 반영, 대여 제한 버전, 정산 보류. 등록 노드의 쓰기(등록·대사)는 등록 lease 세대를 함께 보내, 현재 세대보다 오래된 세대의 쓰기는 같은 트랜잭션에서 거부된다(멈췄다 되살아난 옛 등록 노드의 늦은 쓰기, QA-03)<br>· renewRegistrationLease(nodeId: NodeId): RegistrationLease (보유 여부·만료 시각·세대. 10초 lease를 보유 노드만 갱신하고, 만료되면 다른 노드가 얻으며 세대를 1 올린다)<br>· registerSettlements(rentals: RentalList, leaseEpoch: long): Count (직전 읽기 시각도 함께 갱신)<br>· registerRefunds(reservations: ReservationList, leaseEpoch: long): Count<br>· reconcileSettlements(rentals: RentalList, reservations: ReservationList, checkedAt: DateTime, leaseEpoch: long): ReconcileResult (매시간. 확정 대여마다 [정산] 행·이용 요금 [결제 기록] 또는 허용된 상태를, 시스템 귀책 취소 예약마다 예약 수수료 [취소 기록]을 대조해, 빠진 대상은 다시 등록하고 5분 목표 위반·수기 확인 대상은 [확인 필요 목록]에 기록. 불일치 건수·재등록 건수를 돌려줌)<br>· reconcileRestrictions(flags: RestrictionFlagList, leaseEpoch: long): RestrictionFixList (주기마다. 정산 DB의 이용자별 제한 사유와 거래 DB 표시가 다른 이용자마다 그 이용자의 제한 행을 잠그고 정산 DB 기준으로 다시 판정해, 여전히 다르면 시퀀스에서 새 제한 버전을 받아 다시 쓸 값(제한·해제)과 버전을 돌려줌. 대상은 표시가 걸린 이용자(복제본)와 정산 DB에 제한 사유가 있는 이용자의 합집합이고, 한 주기에 최대 1,000명(가정값)씩 이용자 ID 순으로 나누어 본다. 복제본이 늦어 생긴 차이는 잠근 뒤 다시 판정하면서 걸러지거나, 같은 값을 더 큰 버전으로 한 번 더 쓰는 데 그친다. 행 잠금으로 진행 중인 제한 변경을 덮어쓰지 않는다)<br>· claimTargets(nodeId: NodeId, maxCount: int, lease: Duration): TargetList<br>· applySettlementResult(rentalId: RentalId, version: int, paymentResult: PaymentResult): ApplyResult (대여 ID가 있는 결제의 결과를 [결제 기록]과 정산 상태(정산 완료·미결제 전환·결제 확인 중·수기 확인 대상)에 한 트랜잭션으로 반영하고, 실패면 [미결제 요금]을 등록, 미결제 재결제 승인이면 대상 [미결제 요금]을 해소한다(4장의 applyPaymentResult·applySettlementResult를 한 트랜잭션으로 묶은 것). 이 결과로 그 이용자의 제한 사유(미결제, "결제 확인 중" 2건 이상·24시간 초과)가 새로 생기면 그 이용자의 제한 행을 잠근 채 시퀀스에서 새 제한 버전을 받아, 커밋하지 않고 "제한 걸기 대기"와 버전을 돌려준다. 사유가 풀릴 수 있으면 커밋하고 "해제 후보"를 돌려준다. 버전 불일치면 거부.<br>트랜잭션 계약: "제한 걸기 대기"의 트랜잭션은 그 호출을 한 SettleFees 작업자의 정산 DB 연결에 묶이고, 같은 작업자가 같은 rentalId로 commitSettlementResult·rollbackSettlementResult를 불러 끝낸다. 작업자 1개는 한 번에 한 건만 열어 둔다. 작업자나 노드가 멈춰 연결이 끊기거나, 열린 채 5초(가정값, DB의 유휴 트랜잭션 시간 제한)가 지나면 DB가 롤백한다. 커밋 응답을 잃으면 결과를 추측하지 않는다: 대상 lease가 끝난 뒤 다음 처리가 버전으로 다시 판정한다(커밋됐으면 상태가 이미 바뀌어 다시 반영하지 않음))<br>· commitSettlementResult(rentalId: RentalId): ApplyResult (제한 표시를 건 뒤 커밋. 커밋 성공 여부를 돌려줌)<br>· rollbackSettlementResult(rentalId: RentalId): void (표시를 걸지 못하면 커밋하지 않고 되돌림. 대상은 다음 주기에 다시 처리)<br>· releaseRestriction(userId: UserId): RestrictionRelease (그 이용자의 제한 행을 잠그고 제한 사유가 정말 없을 때만 시퀀스에서 새 제한 버전을 받아 커밋하고 해제 여부·버전을 돌려줌. 진행 중인 제한 걸기가 있으면 그 커밋을 기다린 뒤 판단한다)<br>· holdSettlement(rentalId: RentalId, version: int, reason: Reason): void |
|  |  |  | IPaymentRecord | 결제 기록 생성·결과 반영, 취소 기록 전환·결과 반영 (PayFee가 씀)<br>· createPayment(requestId: RequestId, targetId: TargetId, type: PaymentType, amount: Money): Payment (write-ahead. 같은 대상·유형의 기록이 이미 있으면 그 기록을 돌려줌)<br>· applyPaymentResult(paymentId: PaymentId, result: PaymentStatus): Payment (대여 ID가 없는 결제(예약 수수료)의 결과 반영. 예약을 만들지 못한 예약 수수료가 승인이면 같은 트랜잭션에서 "환불 대기" 취소 기록 생성, UC-05 A3. 대여 ID가 있는 결제는 SettleFees가 applySettlementResult로 반영한다)<br>· startCancel(cancelId: CancelId): Cancellation<br>· applyCancelResult(cancelId: CancelId, result: CancelStatus): Cancellation (취소 완료이면 원 [결제 기록]에 취소됨 표시, 원 결제 이력은 보존, UC-05 A4 단계 3. 결과 조회가 실패이면 "환불 대기"로 되돌려 다음 주기에 같은 취소 거래 ID로 다시 요청, UC-05 A5) |
|  |  |  | IBillingKey | 빌링키 조회<br>· getBillingKey(userId: UserId): BillingKey |

## 장비 감시 노드
## System Structure Model
<Simplified version>

**그림 5-5. 장비 감시 노드 Structure View (Simplified)**
![장비 감시 노드 Structure View Simplified](../diagrams/draw_io/png/ch5_structure_monitor_simple.png)
범례: 그림 5-6과 같다. 단, Simplified 버전이라 Port·use 의존 화살표를 그리지 않고, 노드 안의 제공·요구 연결은 맞물린 ball·socket 기호로만 나타낸다. 인터페이스의 operation은 Component List에 있다.

<Strict version>

**그림 5-6. 장비 감시 노드 Structure View (Strict)**
![장비 감시 노드 Structure View Strict](../diagrams/draw_io/png/ch5_structure_monitor_strict.png)
범례: 그림 5-2와 같다. 큰 컴포넌트 안의 사각형 = MonitorEquipment의 부품, 큰 컴포넌트 경계의 Port와 같은 이름의 부품 Port를 잇는 실선 = Delegation.<!-- 원본: `../diagrams/tools/gen_ch5_structure.py`(→ `../diagrams/draw_io/ch5_structure_monitor_{simple,strict}.drawio`), PNG: `../diagrams/draw_io/png/ch5_structure_monitor_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **적응형 조회 (QA-04)**: ScheduleCheck가 200초에 맡은 구간의 장치를 고르게 배치한다(Ping/Echo). 무응답 장치는 RecheckDevice가 30초 간격으로 2회 다시 조회한다(Manage Sampling Rate, Retry).
- **비동기 조회**: StatusQueryGW는 응답을 기다리는 동안 작업자를 붙잡지 않는다. 상태 응답과 시간 초과(2초)는 queryStatus의 비동기 완료로 요청한 부품에 돌려주고, 그 부품이 JudgeFault에 넘긴다(Introduce Concurrency, Exception detection).
- **장비 상태 DB 호출 줄이기**: ScheduleCheck·RecheckDevice가 점검 목록을 읽을 때 장치별 직전 상태와 연속 횟수를 함께 받아 두고, JudgeFault는 이 값으로 판정한다. 상태나 연속 횟수가 바뀔 때만 recordCheckResult를 불러, 정상 응답(초당 약 1만 건)마다 DB를 부르지 않는다. 모든 쓰기는 구간 lease의 세대(leaseEpoch)를 함께 보내, 소유 노드·세대가 맞을 때만 커밋된다(QA-04).
- **서비스 조정**: JudgeFault가 서비스 조정(Removal from service)과 알림 마무리를 맡는다. ScheduleCheck·RecheckDevice·JudgeFault는 함께 바뀌는 탐지 규칙이므로 MonitorEquipment 하나로 묶었다(CCP).

**Multiplicity**: 그림 제목의 [3]처럼 컴포넌트마다 인스턴스 3개(노드마다 1개)를 둔다. 적응형 조회 주기(200초)에서 필요한 용량은 약 20 core로 2대분이고, 예비 1대를 더해 3대가 모두 처리한다(QA-04). 인스턴스는 대여소 해시 구간을 lease(10초)로 나누어 맡아 같은 장치를 두 노드가 조회하지 않는다. 1대가 멈추면 남은 노드가 lease 만료 뒤 그 구간을 넘겨받는다. 지역 단절(2만 대)과 1대 장애가 겹치면 약 22.1 core(보수적 상한)로 남은 2대의 상한 22.4 core 안이지만 여유가 약 1.5%라, 부하 시험에서 여유가 5%에 못 미치면 4대로 늘린다(4장 QA-04). MonitorEquipment의 부품(ScheduleCheck·RecheckDevice·JudgeFault)은 인스턴스마다 1개씩이다.

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| business logic | MonitorEquipment | UC-03 전체. 대여소 해시 구간을 lease(10초, 3초마다 갱신)로 맡는다. 부품은 셋이다.<br>· ScheduleCheck: 200초 정기 조회 배치, 구간 lease 갱신(3초마다), 주기 완료·미완료 기록, 새로 넘겨받은 구간의 재조회 재구성 요청<br>· RecheckDevice: 의심·복구 확인 30초, 복구 감시 60초 재조회, 넘겨받은 구간의 재조회 대상 재구성<br>· JudgeFault: 메모리의 직전 상태·연속 횟수로 고장 응답·연속 3회 무응답 판정, 거치대 서비스 조정(예약 취소 포함), 관제·이용자 알림(통신 단절 관제 알림은 대여소 단위로 묶음. 키: 대여소 ID, 첫 판정 시각. 1분 안의 같은 대여소 판정은 다시 푸시하지 않고 대상 목록에 더한 뒤 "요청함"으로 바꿈), 후속 처리 상태 "요청 전"→"요청함"(고장·단절 판정과 복구 판정 모두, 알림 접수 응답을 받은 뒤에만). 노드 안 스케줄러가 5초마다 불러 10초 넘게 "요청 전"인 장치의 서비스 조정·알림을 다시 요청한다(QA-04)<br>ScheduleCheck의 3초 구간 lease 갱신(새로 넘겨받은 구간이 있으면 바로 재조회 재구성), RecheckDevice의 30·60초 재조회, JudgeFault의 5초 후속 처리 재처리는 노드 안 스케줄러가 부른다. 세대를 검증하는 쓰기에는 이 노드가 renewZoneLease로 받은 현재 세대를 쓰며, 커밋되지 않으면(lease를 잃음) 그 장치의 서비스 조정·알림을 하지 않는다. 장치 응답은 조회를 보낸 노드로만 돌아오므로 응답마다 세대를 싣지 않는다 | ICheckCycle | 장비점검 Timer의 주기 실행<br>· runCheckCycle(cycleTime: DateTime): void |
|  |  |  | IQueryResult | (부품 JudgeFault가 제공, MonitorEquipment 안에서만 씀) ScheduleCheck·RecheckDevice가 받은 조회 결과를 JudgeFault에 넘긴다<br>· notifyStatus(deviceId: DeviceId, status: DeviceStatus, respondedAt: DateTime): void<br>· notifyTimeout(deviceId: DeviceId, queriedAt: DateTime): void |
|  |  |  | IRecheck | (부품 RecheckDevice가 제공, MonitorEquipment 안에서만 씀) JudgeFault가 의심·고장 장치의 재조회를 등록·해제하고, ScheduleCheck가 새로 넘겨받은 구간의 재구성을 요청한다<br>· registerRecheck(deviceId: DeviceId, interval: Duration, count: int): void (count 0 = 해제할 때까지)<br>· cancelRecheck(deviceId: DeviceId): void<br>· rebuildRecheck(zones: ZoneId[]): void (RecheckDevice가 IAbnormalDevice로 그 구간의 대상을 다시 읽음) |
| system access | StatusQueryGW | 장치 4종에 각 장치 인터페이스(TCP)로 상태 조회를 비동기로 보내고, 응답 대기 제한(2초)을 잰다. 상태 조회 대역 합계 300Mbps 상한(QA-01) | IStatusQuery | 장치 ID·장치 종류·대기 제한으로 상태 조회. 결과(상태 응답 또는 시간 초과)는 비동기 완료로 요청한 부품에 돌려준다<br>· queryStatus(deviceId: DeviceId, deviceType: DeviceType, timeout: Duration): QueryResult (비동기 완료: 상태 응답 또는 시간 초과) |
| system access | PushGW | 대여·반납 노드와 같음 | INotification | 대여·반납 노드와 같음 |
| data access | EquipmentStatusDAC | 대여·반납 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 구간 lease, 무응답 횟수의 부분 인덱스(QA-04) | ICheckAssignment | 구간 lease 갱신, 점검 대상 조회, 주기 완료·미완료 표시 (ScheduleCheck가 씀). renewZoneLease 한 번으로 보유 구간을 갱신(3초마다, 10초 만료)하고 만료된 구간은 조건부로 가져가 세대 번호를 올린다(QA-04)<br>· renewZoneLease(nodeId: NodeId, zones: ZoneId[]): OwnedZones (구간, 세대)<br>· listCheckTargets(zone: ZoneId, cycleTime: DateTime): DeviceList (장치별 직전 상태·연속 정상·무응답 횟수 포함)<br>· completeCycle(zone: ZoneId, cycleTime: DateTime, leaseEpoch: long): CommitResult (정상 장치의 점검 시각·완료를 구간 단위로 기록)<br>· markIncomplete(devices: DeviceId[], leaseEpoch: long): CommitResult |
|  |  |  | IEquipmentStatusRecord | 점검 결과·판정 기록, 후속 처리 상태 갱신·재처리 대상 조회 (JudgeFault가 씀). JudgeFault는 상태나 연속 무응답·정상 횟수가 바뀔 때만 부르고(정상 → 정상은 부르지 않음), 모든 쓰기는 그 구간 lease의 소유 노드·세대가 맞을 때만 커밋된다(QA-04)<br>· recordCheckResult(deviceId: DeviceId, result: CheckResult, counts: CheckCounts, checkedAt: DateTime, leaseEpoch: long): CommitResult<br>· recordJudgement(deviceId: DeviceId, judgement: Judgement, judgedAt: DateTime, leaseEpoch: long): CommitResult (후속 처리 상태 "요청 전"을 함께 기록. 커밋 여부를 돌려준다)<br>· updateFollowUpState(deviceId: DeviceId, followUpState: FollowUpState, leaseEpoch: long): CommitResult<br>· listPendingFollowUps(zone: ZoneId, olderThan: Duration): DeviceList (후속 처리 상태가 olderThan 넘게 "요청 전"인 장치와 판정·판정 시각) |
|  |  |  | IAbnormalDevice | 재조회가 필요한 장치(무응답 1~2회·고장·단절) 조회 (RecheckDevice가 씀)<br>· listRecheckTargets(zone: ZoneId): DeviceList (장치별 직전 상태·연속 횟수 포함) |
| data access | TransactionDAC | 대여·반납 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 그룹 연결 상한 10 | IDockService | 거치대 서비스 상태 조건부 변경과 그 거치대 예약의 시스템 귀책 취소. 거치대의 마지막 판정 시각보다 새로운 판정(judgedAt)일 때만 반영하고(지난 판정이 복구를 덮어쓰지 않음), 이미 같은 상태인 거치대는 건너뛰며, 같은 시점의 통신 단절 판정은 대여소별로 dockIds를 묶어 대여소당 1건으로 쓴다(지역 단절 최악 500건, 4장 QA-04)<br>· changeServiceStatus(dockIds: DockId[], serviceStatus: ServiceStatus, judgedAt: DateTime): CancelledReservations (이번 판정으로 취소한 예약 ID·이용자 ID. 같은 판정 시각으로 다시 부르면 그 판정 때 취소한 목록을 다시 돌려준다) |

## 조회 노드
## System Structure Model
<Simplified version>

**그림 5-7. 조회 노드 Structure View (Simplified)**
![조회 노드 Structure View Simplified](../diagrams/draw_io/png/ch5_structure_query_simple.png)
범례: 그림 5-8과 같다. 단, Simplified 버전이라 Port·use 의존 화살표를 그리지 않고, 노드 안의 제공·요구 연결은 맞물린 ball·socket 기호로만 나타낸다. 인터페이스의 operation은 Component List에 있다.

<Strict version>

**그림 5-8. 조회 노드 Structure View (Strict)**
![조회 노드 Structure View Strict](../diagrams/draw_io/png/ch5_structure_query_strict.png)
범례: 그림 5-2와 같다. 장치·외부 시스템을 쓰지 않아 system access 층이 없고, business logic 층은 data access 층만 호출한다.

설계 기법은 다음과 같이 적용했다.
- **조회 분리 (QA-01, QA-11)**: 조회 요청은 Load Balancer가 조회 노드로만 보내(Increase Resources), 조회 급증의 CPU 사용(약 15 core)이 대여·반납 노드로 번지지 않는다. 대여소 현황·이용 이력은 거래 DB 원본이 아니라 TransactionReplicaDAC로 조회용 복제본에서 읽어(Maintain Multiple Copies of Data) 반납·대여 쓰기와 DB I/O를 다투지 않는다. 복제 지연 목표는 1초로 QA-11의 10초 안 현황을 지킨다.
- **읽기 전용**: 조회 노드의 DAC는 읽기 operation만 쓴다(이 장에서 그린 범위. UC-14의 조회 이력 기록·대량 조회 차단은 범위 밖). 쓰기는 다른 노드가 맡으므로 조회 노드는 lease·조건부 갱신이 필요 없다.

**Multiplicity**: 그림 제목의 [3]처럼 컴포넌트마다 인스턴스 3개(노드마다 1개)를 둔다. 필요한 용량은 약 15 core로 2대분이고, 예비 1대를 더해 3대가 모두 처리한다(4장). 처리 상태를 두지 않아 Load Balancer가 아무 노드로 보내도 된다.

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| presentation | QueryFrontController | 이용자 앱·관리자 앱의 조회 요청(HTTP, Load Balancer 경유)을 받아 인증을 확인하고 QueryStation에 넘긴다 | IQueryRequest | 이용자 앱·관리자 앱의 조회 요청. QueryStation의 IStationQuery와 operation이 같고, FrontController가 인증 확인을 더한다<br>· queryNearbyStations(location: GeoPoint, radius: int): StationList<br>· queryStationStatus(stationIds: StationId[]): StationStatusList<br>· queryRedeployRecommendations(region: RegionId): RecommendationList<br>· queryMaintenanceBikes(region: RegionId): BikeList<br>· queryUsageHistory(userId: UserId, from: DateTime, to: DateTime): UsageHistory |
| business logic | QueryStation | UC-06 주변 대여소 조회, UC-10 재배치 추천 목록 조회, UC-11 대여소 현황 관제, UC-13 정비 자전거 조회, UC-14 이용 이력 조회. 대여소 현황·이력은 조회용 복제본에서, 장비 상태·재배치 추천은 장비 상태 DB에서, 결제 이력은 정산 DB에서 읽어 합친다. 같은 시점의 스냅숏이 아니라 원천별 최신값을 합친다(조회용 복제본의 복제 지연 목표 1초, QA-11 ② 예산 안) | IStationQuery | 조회 처리 (괄호 안은 읽는 DAC)<br>· queryNearbyStations(location: GeoPoint, radius: int): StationList (TransactionReplicaDAC)<br>· queryStationStatus(stationIds: StationId[]): StationStatusList (TransactionReplicaDAC, EquipmentStatusDAC)<br>· queryRedeployRecommendations(region: RegionId): RecommendationList (EquipmentStatusDAC)<br>· queryMaintenanceBikes(region: RegionId): BikeList (TransactionReplicaDAC)<br>· queryUsageHistory(userId: UserId, from: DateTime, to: DateTime): UsageHistory (TransactionReplicaDAC, SettlementDAC) |
| data access | TransactionReplicaDAC | 후속 처리 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 조회용 복제본 2대에 번갈아 연결(읽기 전용) | IStationView | 주변 대여소, 대여소 현황, 자전거 상태, 이용 이력 읽기<br>· readNearbyStations(location: GeoPoint, radius: int): StationStatusList<br>· readStationStatus(stationIds: StationId[]): StationStatusList<br>· readBikesByStatus(region: RegionId, status: BikeStatus): BikeList<br>· readRentalHistory(userId: UserId, from: DateTime, to: DateTime): RentalList |
| data access | SettlementDAC | 후속 처리 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 읽기만 한다 | IPaymentHistory | 이용자의 결제·취소 이력 읽기<br>· readPaymentHistory(userId: UserId, from: DateTime, to: DateTime): PaymentList |
| data access | EquipmentStatusDAC | 대여·반납 노드와 같은 컴포넌트(이 노드가 쓰는 인터페이스만 표시). 읽기만 한다 | IEquipmentView | 거치대 장비 상태와 재배치 추천 목록 읽기<br>· readEquipmentStatus(stationIds: StationId[]): EquipmentStatusList<br>· readRedeployRecommendations(region: RegionId): RecommendationList |

## Behavior View
Architectural driver로 식별한 UC 가운데, QA 달성과 직접 관련된 UC 3개의 realization을 Sequence Diagram으로 정의했다. 세 UC로 QA-01~05가 모두 덮인다.

- **UC-01 자전거 반납** (QA-01·02·05): 그림 5-9(반납 확정), 그림 5-10(파손 점검), 그림 5-11(판정 재투입)
- **UC-03 장비 고장 감지** (QA-04): 그림 5-13
- **UC-05 요금 정산·결제 후속 처리** (QA-03): 그림 5-14

이어서 3장에서 상세 명세한 나머지 UC 2개도 그렸다. UC-02 자전거 대여(QA-02·06)는 그림 5-12다. UC-04 요금 결제는 UC-05가 포함(«include»)하므로 그림 5-14에서 Interaction Use(ref)로 부르고, 기본·대안·예외 흐름은 그림 5-15에 그렸다.

UC 흐름에 드러나지 않는 품질 시나리오도 함께 정의했다. QA-02의 노드 장애 처리는 그림 5-16에 따로 그렸다. QA-03의 정산 노드 장애 인계(승인 요청 뒤 노드 중단 → lease 만료 → 다른 노드가 같은 거래 고유번호로 결과 조회)는 4장 그림 4-12와 같아, 그림 5-14 끝의 노트로 요약했다.

표기: lifeline은 Structure View 컴포넌트의 인스턴스이며, 한 그림에 인스턴스가 하나뿐이라 ":컴포넌트"로 적는다(MonitorEquipment의 부품은 "MonitorEquipment/부품"). 노드 구획(box)은 Deployment View의 노드이며, 그림 5-16의 두 노드 인스턴스도 노드 구획으로 구분한다. 각 노드의 DB·저장소는 DAC 뒤에 있어 lifeline으로 그리지 않는다. Gateway와 장치 사이의 message는 2장 External Interface의 operation이다. 브로커와 주고받는 message(적재, 작업 전달, 보이지 않음 연장, 처리 완료)는 AMQP 메시지라 operation이 아니며, 인자는 실어 보내는 판정 작업 내용이다. Timer(장비점검·결제처리)는 3장의 Timer Actor라 노드 밖에 그렸고 실제 호출은 그 노드의 스케줄러가 한다. 리더기 통보는 Load Balancer를 L4로 그대로 지나가므로 Load Balancer는 장애 처리를 그린 그림 5-16에만 그렸다.

## UC-01 자전거 반납
UC-01은 반납 확정·키오스크 표시(단계 1~5)와 이용자 알림(단계 6~7)을 대여·반납 노드에서, 파손 점검(단계 8~11)을 후속 처리 노드에서 처리한다. 그래서 두 그림으로 나누었다. 그림 5-9는 잠금에 성공해 반납이 확정된 경우에만, 판정 작업을 적재한 바로 뒤에서 Interaction Use(ref)로 파손 점검(그림 5-10)을 가리킨다. 적재에 실패했거나 판정 중 작업자가 멈춘 작업을 다시 넣는 재투입(QA-05)은 그림 5-11에 따로 그렸다.

**그림 5-9. UC-01 자전거 반납 Sequence Diagram (반납 확정)**
![UC-01 반납 확정 Sequence](../diagrams/puml/png/behavior_uc01_return.png)
범례: 메시지 앞 숫자 = 메시지 순서, 세로선 = 컴포넌트 인스턴스(«external» = 노드 밖 장치·외부 시스템, «timer» = 3장 Timer Actor), 회색 묶음(box) = 배치된 노드, 실선·채워진 화살촉 = 동기 요청, 실선·열린 화살촉 = 비동기 메시지, 점선 = 응답, alt·opt = 조건 분기, loop = 반복, ref = Interaction Use, 노트 = 상태·조건 설명.<!-- 원본: `../diagrams/puml/ch5/behavior_uc01_return.puml`, `behavior_uc01_inspect.puml`, `behavior_uc01_recheck.puml`, PNG: `../diagrams/puml/png/behavior_uc01_*.png` -->

**그림 5-10. UC-01 자전거 반납 Sequence Diagram (파손 점검)**
![UC-01 파손 점검 Sequence](../diagrams/puml/png/behavior_uc01_inspect.png)
범례: 그림 5-9와 같다.

**그림 5-11. UC-01 자전거 반납 Sequence Diagram (미완료 판정 작업 재투입)**
![UC-01 미완료 판정 작업 재투입 Sequence](../diagrams/puml/png/behavior_uc01_recheck.png)
범례: 그림 5-9와 같다.

4장 결정은 다음 위치에 나타난다.
- **QA-01**: ProcessReturn은 반납 확정 표시를 마치면 결과를 돌려주고, ReturnFrontController가 곧바로 수신 확인을 보낸다. 이용자 알림과 판정 작업 적재는 그 뒤에 이어서 하므로 반납 응답 시간에 들지 않는다(그림 5-9). 촬영과 판정은 후속 처리 노드가 한다.
- **QA-02**: startReturn이 lease와 버전을 기록한다. confirmReturn은 버전이 같을 때만 성공하고, 잠금 명령 직전에 lease를 확인한다.
- **QA-05**: 적재 실패나 작업자 장애는 RecheckInspection과 큐 재전달이 처리한다. RecheckInspection은 5초마다 기준 시간(처음 40초, 재투입 뒤 60초)이 지난 미완료 작업을 claimIncompleteJobs로 가져가 재투입 큐에 넣는다(그림 5-11). 잠긴 행은 건너뛰고 투입 시각을 함께 갱신하므로 6대가 서로 다른 행을 가져간다. 적재에 실패하면 투입 시각을 되돌리고 그 주기를 멈춰, 큐 장애 중에도 복구 뒤 5초 안에 다시 넣는다. 결과는 조건부 갱신이라 한 번만 반영된다. 거래 DB의 [판정 작업]이 작업의 원장(상태·투입 시각·알림 상태)이고 큐는 전달 수단이라, 큐에서 잃은 작업도 [판정 작업]으로 다시 찾는다. 정상 판정 뒤의 "대여 가능" 표시는 재시도하지 않는 부수 효과다(E4대로 한 번 다시 요청, [대여소 현황]에는 이미 반영). 표시를 다시 보낼 때는 getDockServiceStatus로 그 자전거의 현재 상태·거치 위치를 다시 읽어, 자전거가 떠났거나 상태가 바뀌었으면 보내지 않는다(그림 5-10).

## UC-02 자전거 대여
UC-02는 대여·반납 노드 안에서 끝난다. 대여 승인 응답 뒤의 키오스크 표시까지 한 그림에 그렸다.

**그림 5-12. UC-02 자전거 대여 Sequence Diagram**
![UC-02 자전거 대여 Sequence](../diagrams/puml/png/behavior_uc02_rental.png)
범례: 그림 5-9와 같다.
<!-- 원본: `../diagrams/puml/ch5/behavior_uc02_rental.puml`, PNG: `../diagrams/puml/png/behavior_uc02_rental.png` -->

4장 결정과 3장 QA는 다음 위치에 나타난다.
- **QA-02**: startRental이 처리 행에 lease와 버전을 기록하고, confirmRental·cancelRental은 버전이 같을 때만 성공한다. 해제 명령 직전에 lease를 확인하고, 다시 보내기 전에 extendLease로 연장한다. 처리 중에 노드가 멈추면 RecoverInterrupted가 lease 만료 뒤 행을 넘겨받는다(반납의 예: 그림 5-16).
- **QA-06**: 대여 승인 응답에는 대여 제한 확인·선점(startRental), 잠금 해제, 대여 확정(confirmRental)만 든다. 키오스크 표시는 승인 응답 뒤에 이어서 하므로 응답 시간에 들지 않는다. 대여 제한·자전거 상태·거치대 서비스 상태는 한 트랜잭션에서 확인해 이용자당 진행 중인 대여·예약이 1건을 넘지 않는다(UC-02 사후 조건 4).
- **E1 환불**: 예약 수수료 환불 대기 등록은 대여 경로에서 하지 않고, 후속 처리 노드의 SettleFees가 취소된 예약을 읽어 등록한다(그림 5-14).

## UC-03 장비 고장 감지

**그림 5-13. UC-03 장비 고장 감지 Sequence Diagram**
![UC-03 장비 고장 감지 Sequence](../diagrams/puml/png/behavior_uc03_monitor.png)
범례: 그림 5-9와 같다. loop = 반복. 장치 4종은 같은 순서로 조회하므로 :대여소장치 하나로 그렸고, StatusQueryGW가 장치 종류에 맞는 인터페이스(리더기 상태조회·잠금 장치·카메라·키오스크)로 보낸다.<!-- 원본: `../diagrams/puml/ch5/behavior_uc03_monitor.puml`, PNG: `../diagrams/puml/png/behavior_uc03_monitor.png` -->

QA-04 DA #2는 다음 위치에 나타난다.
- **적응형 조회 주기**: 정기 조회는 200초, 의심 장치의 재조회는 30초 간격 2회다.
- **서비스 조정과 예약 취소**: changeServiceStatus가 대여·반납 중지와 그 거치대 예약의 취소를 한 트랜잭션에 쓴다.
- **알림 마무리**: recordJudgement가 "요청 전"을 남기고, 알림이 끝나면 "요청함"으로 바꾼다.

## UC-05 요금 정산·결제 후속 처리
UC-05는 UC-04 요금 결제를 «include»한다. 그림 5-14는 이를 Interaction Use(ref)로 표현하고, 참조하는 UC-04는 그림 5-15에 그린다.

**그림 5-14. UC-05 요금 정산·결제 후속 처리 Sequence Diagram**
![UC-05 요금 정산 Sequence](../diagrams/puml/png/behavior_uc05_settle.png)

**그림 5-15. UC-04 요금 결제 Sequence Diagram (그림 5-14의 ref)**
![UC-04 요금 결제 Sequence](../diagrams/puml/png/behavior_uc04_payment.png)
범례: 그림 5-9와 같다. 그림 5-15의 "호출자"는 Interaction Use를 부르는 쪽(SettleFees)이다.<!-- 원본: `../diagrams/puml/ch5/behavior_uc05_settle.puml`, `behavior_uc04_payment.puml`, PNG: `../diagrams/puml/png/behavior_uc05_settle.png`, `behavior_uc04_payment.png` -->

QA-03 DA #1은 다음 위치에 나타난다.
- **대상 가져가기**: claimTargets가 lease 30초로 100건씩 가져간다. 노드가 멈추면 lease가 지난 행을 다른 노드가 먼저 가져간다.
- **write-ahead**: createPayment가 승인 요청보다 먼저 커밋된다.
- **결과 조회만**: 결과를 모르는 결제는 같은 거래 고유번호로 queryTransaction만 한다. 응답이 없으면 다음 주기에 다시 조회하고, 24시간이 지나면 "수기 확인 대상"으로 바꾼다(E1).
- **A3 환불 대기**: 예약을 만들지 못한 예약 수수료가 승인으로 확인되면, applyPaymentResult가 같은 트랜잭션에서 [취소 기록]을 "환불 대기"로 만든다. 환불은 다음 주기의 A4가 한다.
- **결과 반영 한 트랜잭션**: 대여 ID가 있는 결제의 결과는 applySettlementResult가 [결제 기록]·정산 상태·[미결제 요금]과 한 트랜잭션에 반영한다. 넘겨받은 "승인 요청" 결제는 pay가 같은 거래 고유번호로 결과 조회만 한다(그림 5-15 A1).
- **대여 제한 표시 순서**: 제한이 새로 생기면 applySettlementResult가 제한 버전을 올린 채 커밋을 멈추고, SettleFees가 updateRestriction으로 표시를 건 뒤 commitSettlementResult로 커밋한다. 제한이 풀리면 커밋한 뒤 releaseRestriction으로 버전을 받아 표시를 지운다. 그래서 미결제가 있는데 표시가 없는 순간은 생기지 않는다. 표시만 남는 경우(커밋 전 중단)는 다음 주기의 reconcileRestrictions가 더 큰 버전으로 바로잡는다.
- **등록 세대**: 등록·대사 쓰기는 등록 lease 세대(leaseEpoch)를 함께 보내 옛 등록 노드의 늦은 쓰기를 거부한다.

## QA-02 대여·반납 노드 장애 시 처리 인수
반납 처리 중(잠금 명령을 보낸 직후) 대여·반납 노드 1이 멈춘 경우다. 4장 그림 4-8(QA-02 DA #1 Behavior)과 같은 흐름을 5장 컴포넌트 인스턴스와 Interface operation으로 그렸다.

**그림 5-16. QA-02 대여·반납 노드 장애 시 처리 인수 Sequence Diagram**
![QA-02 장애 인수 Sequence](../diagrams/puml/png/behavior_qa02_failover.png)
범례: 그림 5-9와 같다. × = 노드 중단으로 끝난 인스턴스, loop = 반복, «load balancer» = 노드 앞의 부하 분산 장비.<!-- 원본: `../diagrams/puml/ch5/behavior_qa02_failover.puml`, PNG: `../diagrams/puml/png/behavior_qa02_failover.png` -->

QA-02 DA #1은 다음 위치에 나타난다.
- **Ping/Echo**: Load Balancer가 각 노드의 처리 프로세스에 1초마다 health check 요청을 보내, 3회 연속 응답이 없으면(멈춘 뒤 3초) 노드 1을 경로에서 뺀다. 이것은 새 요청의 경로 전환이며, 처리 행의 소유권은 바꾸지 않는다. 인식 리더기는 다른 노드로 재연결해 같은 통보를 다시 보낸다.
- **lease와 조건부 갱신 (Timeout)**: 노드 2의 ProcessReturn은 lease가 남은 행을 보고 새 처리를 시작하지 않는다. 소유권은 lease가 거래 DB 시각으로 지난 뒤에만(멈춘 뒤 최대 10초) 옮겨진다. lease가 지나면 RecoverInterrupted가 takeOverExpired로 행을 넘겨받고, 조건부 갱신이라 한 노드만 넘겨받는다. 넘겨받은 뒤에는 queryLockStatus를 먼저 하고 결과대로 정리한다.
- **버전 펜싱**: 넘겨받을 때 버전이 2로 오르므로, 되살아난 노드 1이 버전 1로 보내는 confirmReturn은 거부된다.
- **정리 뒤 재확인**: RecoverInterrupted는 정리를 커밋하고 3초 뒤 잠금 상태를 다시 조회한다. 정리에 쓴 값과 다르면(1초 가정을 넘어 늦게 도착한 옛 명령) markReturnNeedsCheck(대여 처리 행이면 markRentalNeedsCheck)로 "확인 필요"로 두고 관제 관리자에게 알린다. 이 재확인은 정리 커밋 뒤라 정리 시간(약 15초)에 더해지지 않는다.

그림 5-16은 대여·반납 노드 장애를 대표로 그렸다. 거래 DB 원본 장애는 DB 고가용성 관리 소프트웨어가 승격하고, TransactionDAC이 세대 번호를 확인해 새 원본에 다시 연결한 뒤 RecoverInterrupted가 같은 방식으로 정리한다(약 25초). Load Balancer 장애는 keepalived가 가상 IP를 넘기고 인식 리더기가 재연결해 재전송한다(약 6초). 시간 근거는 4장 QA-02 Design Approach #1 Description의 설계 세부 결정(탐지와 경로 전환, 소요 시간)에 있다.

## Deployment View
## Deployment Model

그림 5-17은 이용자·관리자 단말과 대여소 장치망 – Load Balancer – 기능별 애플리케이션 노드 – 메시지 브로커·DB·객체 저장소로 이루어진 분산 계층 배치에, 4장 QA-01~05의 설계 결정(처리 유형별 노드 분리, 다중 처리 노드와 DB 이중화·lease, 정산 대상 분배, 적응형 조회, 복제 큐와 작업자 풀)을 반영한 최종 배치다.

**그림 5-17. Deployment Model**
![Deployment Model](../diagrams/draw_io/png/ch5_deployment.png)
범례: 입체 상자 = Node(«application server»·«database server» 등 = 노드 역할), 노드 안의 입체 상자 = 실행 환경(stereotype = 종류), 실행 환경 사이 점선 화살표 = 위 층이 아래 층 위에서 동작, [n] = 노드·장치 수, {…} = 사양·인스턴스 역할(모두 처리(N+k) = 필요한 N대에 예비 k대를 더해 모두 처리, Primary = 모든 쓰기를 받는 원본, warm spare = 로그를 받아 두다가 승격되는 대기, Active·Standby, 리더·복제 = 큐마다 적재·전달을 맡는 1대와 기록을 받아 두는 2대), 원통 = DB·저장소, «artifact» = 실행 환경에 배포한 business logic 컴포넌트(FrontController·GW·DAC는 생략, Structure View와 같음)·큐 정의, 실선 화살표 = 통신 경로(Client → Server, 라벨 = 번호·Protocol·{상대 선택}, 양끝 숫자 = 그 경로에 참여하는 노드·장치 수), 점선 화살표 = 복제·감시, 선이 교차하는 곳의 반원 = 선 넘기(연결 아님). 한 경로가 갈라진 선은 대상 장치마다 그린 것(C6, C7), 장치망 테두리에 닿는 선은 장치 4종 모두(C8)다.<!-- 원본: `../diagrams/tools/gen_ch5_deployment.py`(실행하면 `../diagrams/draw_io/ch5_deployment.drawio` 생성), PNG: `../diagrams/draw_io/png/ch5_deployment.png` -->

| 경로 | Client → Server | Protocol | Multiplicity | 상대 선택 | 주고받는 것 | 2장 External Interface |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | 이용자 단말 → Load Balancer | HTTPS (TLS 1.3, 가정값) | * → 1 | 가상 IP | 대여·예약·결제·조회 요청 | 이용자 앱 인터페이스 |
| C2 | 관리자 단말 → Load Balancer | HTTPS | * → 1 | 가상 IP | 관제·정비·상담 요청 | 관리자 앱 인터페이스 |
| C3 | 인식 리더기 → Load Balancer | TCP (상시 연결) | * → 1 | 가상 IP | 태그 인식 통보 | 리더기 통보 인터페이스 |
| C4 | Load Balancer → 조회 노드 | HTTP | 1 → 3 | health check(1초, 3회 실패 시 제외) | 조회 요청 | |
| C5 | Load Balancer → 대여·반납 노드 | HTTP, TCP | 1 → 3 | health check(C4와 같음) | 대여·예약·결제·관리자 조치, 리더기 연결(IPVS) | |
| C6 | 대여·반납 노드 → 잠금 장치·키오스크 | TCP | 3 → * | 요청을 처리하는 노드 | 잠금·해제·잠금 상태, 표시 | 잠금 장치·키오스크 인터페이스 |
| C7 | 후속 처리 노드 → 거치대 카메라·키오스크 | TCP | 6 → * | 판정 작업을 받은 노드 | 촬영 요청·영상, 판정 결과 표시 | 카메라·키오스크 인터페이스 |
| C8 | 장비 감시 노드 → 장치 4종 | TCP | 3 → * | 대여소 구간 lease를 가진 노드 | 상태 조회 | 리더기 상태조회·잠금 장치·카메라·키오스크 인터페이스 |
| C9 | 대여·반납·후속 처리 노드 → 결제 대행 시스템 | HTTPS | 3 → 1, 6 → 1 | - | 빌링키, 결제 승인·결과 조회·취소 | 결제 인터페이스 |
| C10 | 대여·반납·후속 처리·장비 감시 노드 → 앱 푸시 서버 | HTTPS | 3·6·3 → 1 | - | 알림 발송 요청 | 앱 푸시 인터페이스 |
| C11a | 대여·반납·후속 처리 노드 → 후속 작업 큐 브로커 | AMQP | 3 → 3, 6 → 3 | 응답하는 아무 브로커, 브로커가 큐 리더로 넘김 | 판정 작업 적재(일반 큐, 재투입 큐) | |
| C11b | 후속 처리 노드 → 후속 작업 큐 브로커 | AMQP (구독) | 6 → 3 | C11a와 같음 | 구독 연결로 판정 작업을 받고(재투입 큐 먼저) 보이지 않음 연장·ack를 보낸다. 후속 처리 노드가 연결을 여는 쪽(Client)이라 Client → Server로 그렸고, 작업은 이 연결 위로 브로커가 보낸다 | |
| C12 | 대여·반납·후속 처리·장비 감시 노드 → 거래 DB 서버 | SQL (JDBC) | 3·6·3 → 1 | 원본만(JDBC 다중 호스트, 승격 뒤 세대 번호 확인) | 반납·대여·예약 커밋, 판정 결과, 거치대 서비스 상태 | |
| C13 | 대여·반납·후속 처리·조회 노드 → 정산 DB 서버 | SQL (JDBC) | 3·6·3 → 1 | C12와 같음 | 결제·정산·취소 기록, 결제 이력 읽기 | |
| C14 | 대여·반납·후속 처리·장비 감시·조회 노드 → 장비 상태 DB 서버 | SQL (JDBC) | 3·6·3·3 → 1 | C12와 같음 | 장비 상태·점검 결과·구간 lease, 재배치 추천 | |
| C15 | 조회·후속 처리 노드 → 조회용 복제본 서버 | SQL (JDBC) | 3 → 2, 6 → 2 | 2대에 번갈아(클라이언트 측 부하 분산) | 대여소 현황·이력, 확정 대여 읽기 | |
| C16 | 후속 처리 노드 → 영상 저장소 | HTTPS (S3 API) | 6 → 1 | - | 반납 영상 저장 | |
| C17 | 조회용 복제본 서버 → 거래 DB 서버 | DB 복제 | 2 → 1 | 원본 | 커밋 로그 받기(비동기, 지연 목표 1초) | |
| C18 | DB 감시 노드 → 거래·정산·장비 상태 DB 서버 | SQL | 3 → 3, 3 → 2 | 모든 DB 서버 | 1초 상태 확인, 원본 lease, 승격 | |

연결 수: 리더기 상시 연결은 대여·반납 노드당 약 17만 개이고, 1대가 멈추면 약 25만 개, 2대가 멈추면 남은 1대가 약 50만 개를 받는다(확대 시 2배, 부하 시험으로 상한 확인). 장치를 부르는 C6~C8은 요청마다 연결해 동시 연결이 약 400·200·5,000개다(C8은 노드당 약 1,700개, 응답 대기 시 최대 약 2만 개). C7·C8의 대역 상한 500·300Mbps는 장치망 수신 회선 1Gbps 안의 몫이다. 초당 건수와 DB 연결 풀 상한(반납 전용 70·대여·예약 80 등)은 4장 노드 구성 종합과 각 QA Design Decision에 있다. 장치 연결(C3, C6~C8)은 운영기관 전용 사설망(2장 가정 9) 안이라 TLS 없이 TCP로 연결하고, 단말로 가는 알림은 앱 푸시 서버가 전달한다(2장).

실행 환경은 노드가 받는 Protocol과 QA에 맞춰 골랐다.
- **대여·반납·조회 노드**: HTTP를 받으므로 Tomcat 10. 대여·반납 노드는 리더기 상시 TCP 연결(노드당 약 17만 개)을 적은 스레드로 받도록 비동기 I/O의 Netty를 함께 둔다(QA-01). 대여·반납 노드에서 ProcessRental·ProcessReservation은 Tomcat, ProcessReturn은 Netty, 2초 주기로 정리하는 RecoverInterrupted는 JRE 위에서 돈다.
- **단말**: 이용자 앱(Android·iOS)과 관리자 앱(웹 브라우저·모바일)이 C1·C2의 Client로 HTTPS를 보낸다(개발 범위 밖).
- **후속 처리·장비 감시 노드**: 들어오는 연결을 받지 않아(브로커의 작업 전달도 노드가 맺은 구독 연결 위로 받음) JRE 17만 둔다. 장치·결제 대행 응답 대기는 비동기 I/O로 처리한다(QA-03, QA-04).
- **Load Balancer**: HAProxy가 HTTPS를 받아 TLS를 끝내고, 리더기 TCP는 keepalived의 IPVS가 패킷 단위로 넘긴다. 대기 Load Balancer가 3초 무응답(1초 × 3회)을 감지하면 VRRP 가상 IP를 약 1초 안에 넘겨받는다(QA-02).
- **DB·브로커·저장소**: PostgreSQL 16(동기 대기 기록 후 커밋, RPO 0), AMQP 메시지 브로커(3중 복제 큐, QA-05), Ceph RGW(S3 API, 3중 복제, 가정값). 모든 노드의 OS는 RHEL 9(가정값)다.

각 경로의 Protocol은 Structure View에서 그 경로를 쓰는 Port의 stereotype과 같다(예: C6은 LockGW의 rLockDevice «TCP»). 조회 노드의 C4·C13·C14·C15는 QueryFrontController의 pQueryRequest «HTTP»와 DAC의 rSettlementData·rEquipmentStatusData·rTransactionQuery «SQL»이다. 그 밖에 범위 밖 기능(UC-06~15)만 쓰는 경로(C2, 대여·반납 노드의 C9·C13, 후속 처리 노드의 C14)는 대응하는 Port가 없다.

## Deployment Specification

| Name | Description | Deployed BL Components |
| --- | --- | --- |
| 이용자 단말 | 자전거 이용자의 이용자 앱(개발 범위 밖). 동시 접속 최대 10만 | 없음 |
| 관리자 단말 | 관제 관리자·정비 담당자·고객센터 상담원의 관리자 앱(개발 범위 밖) | 없음 |
| 대여소 장치망 (인식 리더기, 잠금 장치, 거치대 카메라, 키오스크 [각 50만..100만]) | 거치대마다 1대씩. 리더기만 먼저 통보하고 나머지는 요청에 응답한다. 응답 시간(잠금 1초, 촬영 2초, 상태 0.5초)은 QA-01·QA-05의 전제이고, 4종 모두 QA-04 고장 탐지 대상이다 | 없음 |
| Load Balancer [2] | Active 1대가 가상 IP로 받아 노드로 나누고, Standby 1대가 3초 무응답(1초 × 3회)을 감지하면 약 1초 안에 가상 IP를 넘겨받는다. 처리 상태가 없다(QA-02) | 없음 |
| 대여·반납 노드 [3] | 반납·대여·예약·결제수단·관리자 조치. 지연에 민감한 처리만 모았다(QA-01). 필요 1대분, 교체 전 추가 장애까지 견디도록 예비 2대(QA-02). 예비도 평소 처리에 참여한다(모두 처리 N+k). 멈춘 노드의 요청은 lease 만료(10초) 뒤 다른 노드가 넘겨받는다 | ProcessReturn<br>ProcessRental<br>ProcessReservation<br>RecoverInterrupted |
| 후속 처리 노드 [6] | 파손 판정, 정산·결제·환불. 필요 5대분 + 예비 1대. 예비도 평소 처리에 참여한다(모두 처리 N+k). 멈춘 노드의 판정은 큐 재전달, 정산은 대상 lease(30초)와 등록 lease(10초)가 만료된 뒤 이어받는다. 등록 lease를 가진 1대가 정산 대상 등록과 매시간 대사를 맡는다(QA-03, QA-05) | InspectDamage<br>RecheckInspection<br>SettleFees<br>PayFee |
| 장비 감시 노드 [3] | 장치 상태 조회(UC-03). 필요 2대분 + 예비 1대. 예비도 평소 처리에 참여한다(모두 처리 N+k). 대여소 구간을 lease로 나누어 맡고, 멈춘 노드의 구간은 10초 뒤 넘겨받는다(QA-04). 부하 시험 여유가 5% 미만이면 4대로 늘린다 | MonitorEquipment |
| 조회 노드 [3] | 대여소·관제·이력 조회. 조회용 복제본을 읽는다. 필요 2대분 + 예비 1대(QA-01, QA-11). 예비도 평소 처리에 참여한다(모두 처리 N+k) | QueryStation |
| 후속 작업 큐 브로커 [3] | 판정 작업 전달(QA-05). 큐마다 리더 1대와 복제 2대, 2대 이상 기록되면 적재 확인. 리더가 멈추면 복제가 수 초 안에 넘겨받는다. 큐 정의 InspectionQueue(main, requeue)를 배포한다 | 없음 |
| DB 감시 노드 [3] | 거래·정산·장비 상태 DB 원본을 1초마다 확인하고 10초 lease를 준다. 2대 이상이 3회 무응답을 확인하면 가장 앞선 대기 DB를 승격한다(Voting, QA-02) | 없음 |
| 거래 DB 서버 [3] | [대여 정보], [자전거 상태], [대여소 현황], [예약 정보], [판정 작업], [정비 대상 목록], [확인 필요 목록](반납·자전거·태그·보안 항목), [요금 정책]. 원본 1대 + 동기 대기 2대(다른 랙), 대기 1대 이상 기록 후 커밋(RPO 0, QA-02) | 없음 |
| 조회용 복제본 서버 [2] | 거래 DB 비동기 복제본. 2대가 읽기를 나누어 받고, 1대가 멈춰도 조회를 계속한다(QA-01, QA-11) | 없음 |
| 정산 DB 서버 [3] | [정산], [결제 기록], [취소 기록], [미결제 요금], [결제 토큰], [확인 필요 목록](수기 확인 대상 결제·취소, 정산 보류, 대사 불일치). 거래 DB와 같은 구성이라 "승인 요청" 기록을 잃지 않는다(QA-02, QA-03) | 없음 |
| 장비 상태 DB 서버 [2] | [장비 상태], 조회 이력, [재배치 추천 목록], 구간 lease. 원본 1대 + 비동기 대기 1대. 승격 때 빠진 최근 결과는 다음 조회로 회복된다(QA-02, QA-04) | 없음 |
| 영상 저장소 [1식] | 반납 영상 30일 보관(약 130TB, 확대 시 약 260TB), 3중 복제(QA-05) | 없음 |
| 결제 대행 시스템 [1] | 외부 PG. 빌링키·승인·결과 조회·취소, 허용량 초당 500건. 응답 지연이 QA-03의 Stimulus다 | 없음 |
| 앱 푸시 서버 [1] | 외부 알림 서비스. 판정 불가 확인 요청(QA-05)과 고장·단절 알림(QA-04)을 관리자에게, 반납 확정·예약 취소·결제 실패·환불 완료 알림을 이용자에게 전달한다 | 없음 |

Deployed BL Components는 Structure View의 business logic 층 컴포넌트이고 그림 5-17의 «artifact»와 같다(대여·반납 4개, 후속 처리 4개, 장비 감시 1개, 조회 1개). 같은 노드에는 Structure View의 FrontController·GW·DAC도 함께 배치된다.
