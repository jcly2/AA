# Architectural Design Description (제시된 Diagram 및 표 양식만 작성)
4장에서 고른 설계안을 세 View로 기술한다. 노드 구성은 4장 끝의 "노드 구성 종합" 표(현재 규모, 애플리케이션 노드 18대)를 따른다.

| 4장 결정 | 이 장에 반영한 곳 |
| --- | --- |
| QA-01 DA #1 처리 유형별 전용 자원 분리 | 노드 4종(대여·반납, 후속 처리, 장비 감시, 조회)마다 Structure View를 둔다. 장치 요청은 응답을 받을 노드의 Gateway가 보낸다. 거래·정산·장비 상태 DB와 조회용 복제본에는 노드별 DAC가 따로 붙는다 |
| QA-02 DA #1 다중 처리 노드와 DB lease 재배정 | 대여·반납 노드 3대가 부하 분산기 [2] 뒤에서 모두 처리한다. 중단처리정리 컴포넌트가 있고, DB 서버는 원본과 동기 대기를 함께 둔다(그림 5-19). 장애 시 처리 인수는 그림 5-18 |
| QA-03 DA #1 정산 노드들이 대상을 나누어 가져감 | 후속 처리 노드 6대의 정산결제가 정산 DB에서 대상을 가져간다. 요금결제는 write-ahead 결제 기록을 쓴다(그림 5-16·5-17) |
| QA-04 DA #2 적응형 조회 주기 | 장비상태조회는 안에 주기스케줄러·재조회·판정을 둔 복합 컴포넌트다(그림 5-5·5-6·5-15) |
| QA-05 DA #1 복제된 메시지 큐와 판정 작업자 풀 | 후속 작업 큐 브로커 [3]을 둔다. 대여·반납 노드는 판정작업전달GW로 적재하고, 후속 처리 노드는 파손판정FC로 받는다. 판정재확인이 재투입한다(그림 5-13·5-14) |

**컴포넌트 식별 규칙**: 컴포넌트 유형은 입출력 위치로 정한다. 층은 위에서 아래로만 호출한다(Layer).

| 상황 | 컴포넌트 유형 | Layer |
| --- | --- | --- |
| 다른 노드·장치·앱에서 들어오는 입력 | Front Controller(FC) | presentation |
| 기능 처리 | 업무 컴포넌트 | business logic |
| 다른 노드·장치·외부 시스템으로 나가는 출력 | Gateway(GW) | system access |
| DB·저장소 접근 | Data Access Component(DAC) | data access |

이용자 앱과 관리자 앱은 개발 범위 밖이다(2장 가정 2). 그래서 presentation 층에는 UI가 없고, 앱 요청을 받는 Front Controller만 있다. Timer Actor(장비점검·결제처리·예약만료·재배치추천)는 노드의 스케줄러가 주기마다 호출하는 제공 인터페이스(I예약만료·I정산주기·I추천주기·I점검주기)로 나타낸다.

**컴포넌트 명명**: 작성안내의 명명 지침을 따른다. 업무 컴포넌트는 유스케이스의 기능을 동사로(반납처리, 파손판정 등), Front Controller는 뒤에 오는 업무 컴포넌트를 대표하는 이름 + FC(반납처리FC, 대여예약결제FC, 운영조치FC, 파손판정FC, 현황이력조회FC), Gateway는 접근하는 장치·외부 시스템 + GW(잠금장치GW 등) 또는 여러 장치에 같은 목적으로 접근하면 목적 + GW(상태조회GW, 판정작업전달GW), DAC는 관리하는 데이터 + DAC(거래DAC, 정산DAC, 장비상태DAC, 반납영상DAC, 거래복제본DAC)로 짓는다. 인터페이스 이름은 호출하는 쪽이 아니라 동작 결과로 짓는다(I태그인식통보, I대여예약결제요청 등).

**4장과의 이름 일관성**: 컴포넌트·인터페이스·노드 이름은 4장 그림·표와 같다(예: 반납처리, 중단처리정리, 정산결제, 주기스케줄러·재조회·판정·상태조회GW, 판정작업전달, 거래DAC, I반납통보, I대여요청, I현황조회, I조회요청). 4장에 없던 컴포넌트(FC, 잠금장치GW 같은 GW, 요금결제, 관제조치처리, 관제현황조회 등)는 이 장에서 처음 식별한 것이며 Component List에 적는다. 4장 그림 4-1의 I거래기록은 Client별로 나누었다(ISP): I반납기록, I대여기록, I처리행인수, I예약기록, I관제조치기록, I정비완료기록, I대여제한기록, I판정결과기록, I거치대서비스기록. 같은 이유로 정산DAC의 인터페이스는 I결제기록·I미결제조회·I결제토큰조회·I결제토큰저장으로, 결제대행GW의 인터페이스는 I빌링키발급·I결제승인으로 나누었다. 4장에서 장비상태조회 안의 부품이던 상태조회GW는 장치로 나가는 출력이므로 이름은 그대로 두고 system access 층에 둔다. 4장의 판정작업전달은 후속 작업 큐 브로커에 배포하는 큐(일반·재투입)이며, 대여·반납 노드는 판정작업전달GW로 적재하고 후속 처리 노드는 파손판정FC로 받는다.

## Structure View
Structure View는 작성안내의 기준대로 SEI의 Module View에 대응한다. 컴포넌트는 구현 단위(module)이고, Layer는 «layer» package, 업무 묶음은 «package»(Is-part-of), Layer 사이의 허용된 호출은 점선 의존 화살표(Depends-on)로 그린다. 노드 밖의 앱·장치·외부 시스템·DB는 상자로 그리지 않고, 노드 경계의 인터페이스(FC가 제공하는 요청 인터페이스, GW·DAC가 요구하는 장치·외부 시스템·DB 인터페이스)로만 나타낸다.

SW 컴포넌트가 배치되는 노드는 대여·반납, 후속 처리, 장비 감시, 조회 노드이며, 이 4개 노드의 구조를 아래에 그린다. DB 감시 노드에는 상용 DB 고가용성 관리 소프트웨어(다수결 감시·자동 승격, 4장 QA-02)만 두고 직접 만드는 컴포넌트가 없으므로 Structure View를 그리지 않는다. 여러 노드에 같은 이름으로 있는 컴포넌트(요금결제, GW, DAC)는 같은 컴포넌트의 복사본이다. 제공 인터페이스도 같다.

**Multiplicity**: 컴포넌트는 노드마다 1개씩 배치하므로, 인스턴스 수는 그 노드 그룹의 대수와 같다. 대여·반납 3, 후속 처리 6, 장비 감시 3, 조회 3이다. 인스턴스끼리는 상태를 나누지 않고 DB의 lease·조건부 갱신으로 일을 나눈다(QA-02·QA-03·QA-04). 그래서 몇 대가 함께 떠 있어도 처리가 둘로 갈라지지 않는다.

## 대여·반납 노드
## System Structure Model
<Simplified version>

**그림 5-1. 대여·반납 노드 Structure View (Simplified)**
![대여·반납 노드 Structure View Simplified](../diagrams/puml/png/structure_rental_simple.png)

<Strict version>

**그림 5-2. 대여·반납 노드 Structure View (Strict)**
![대여·반납 노드 Structure View Strict](../diagrams/puml/png/structure_rental_strict.png)
범례: «layer» 탭 묶음 = Layer, Layer 안의 «package» 묶음 = 업무 묶음, 점선 화살표 = Layer 의존(위 층이 아래 층을 호출), 아이콘이 있는 사각형 = Component, 원(ball) = 제공 인터페이스, 반원(socket) = 요구 인터페이스(아래쪽 끝의 I잠금장치·I거래DB 등 = 노드 밖 장치·외부 시스템·DB의 인터페이스), 경계의 작은 사각형 = Port(Strict. p로 시작 = 제공 Port, r로 시작 = 요구 Port, 인터페이스마다 1개. «HTTP»·«TCP»·«AMQP»·«HTTPS»·«SQL» = 노드 밖과의 통신 방식, [n] = 상대 노드·장치 수. «call» = 노드 안의 메서드 호출). 그림 제목 = 노드 이름과 대수 [n].<!-- 원본: Simplified `../diagrams/puml/ch5/structure_rental.iuml`·`structure_rental_simple.puml`, Strict `gen_structure_strict.py`(실행하면 `structure_rental_strict.puml` 생성), PNG: `../diagrams/puml/png/structure_rental_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **Layer**: 층은 아래로만 호출한다. 앱 요청과 장치 통보는 Front Controller가 받아 업무 컴포넌트를 부른다.
- **Gateway와 DAC**: 장치·외부 시스템·브로커는 Gateway로, DB는 DAC로만 접근한다.
- **업무 묶음**: business logic 층 8개를 «package» 3개로 묶었다. 반납·대여(반납처리·대여처리·중단처리정리)는 QA-01·02의 핵심 경로로 lease·버전으로 처리 행을 함께 다룬다. 예약·결제(예약처리·이용자결제관리·요금결제)는 결제 기록과 요금 결제를 함께 쓴다. 운영 조치(관제조치처리·정비완료처리)는 관리자 앱의 상태 변경 요청이다. 묶음은 읽기 위한 구분이고 호출 규칙은 Layer와 같다.
- **대여·반납 경로 격리 (QA-01)**: 반납·대여 처리에 전용 노드를 두고(Increase Resources), 함께 쓰는 거래 DB 쓰기에는 다른 처리의 상한을 둔다(Limit Event Response). 반납처리·대여처리는 다른 노드를 동기로 호출하지 않고, 판정 작업은 판정작업전달GW로 비동기 적재만 한다(그림 5-13).
- **노드 장애 정리 (QA-02)**: 중단처리정리가 lease가 지난 처리 행을 소유 노드가 멈춘 것으로 보고(Exception detection: Timeout), I처리행인수로 넘겨받아(Reconfiguration), 잠금 상태를 조회한 뒤 처리를 이어 간다(Retry). 거래DAC는 처리 행 버전으로 늦은 확정을 거부한다(Time stamp). 반납처리는 중복·재전송 통보에 기존 결과를 돌려주고(Increase competence set), 잠금 장치가 응답하지 않으면 "확인 필요"로 둔다(Exception handling). 노드는 처리 상태를 메모리에 두지 않는다.
- **DB 이중화 (QA-02)**: 거래DAC·정산DAC는 원본에만 쓴다. 원본과 동기 대기(Master-Slave, Passive Redundancy)는 그림 5-19에 있다.
- **예약 수수료 결제 (QA-03)**: 요금결제가 승인 요청 전에 결제 기록을 커밋하고 그 기록에서 이어 간다(write-ahead, Rollback). 정산DAC의 부분 고유 제약이 같은 대상의 진행 중 결제를 하나로 막는다(Interlock).

**Multiplicity**: 그림 제목의 [3]처럼 컴포넌트마다 인스턴스 3개(노드마다 1개)를 둔다. 처리량만 보면 1대로 충분하지만(4장: 약 2.3 core), 노드 장애에도 처리를 이어 가도록 3대가 모두 처리한다(QA-02). 노드 안에서는 동시 처리 약 360건을 받고, 거래DAC 연결 풀 100이면 연결을 기다리지 않는다(QA-01). 반납처리FC는 인식 리더기의 상시 TCP 연결을 3대가 나누어 받고, 1대가 멈추면 리더기가 남은 노드로 다시 연결한다.

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| presentation | 대여예약결제FC | 이용자 앱의 HTTP 요청(부하 분산기 경유)을 받아 인증을 확인하고 대여처리·예약처리·이용자결제관리에 넘긴다. 같은 요청 ID의 재요청은 업무 컴포넌트가 걸러낸다(UC-02 E3) | I대여예약결제요청 | 대여·예약·예약 취소, 결제수단 등록, 미결제 요금 결제 요청 |
| presentation | 운영조치FC | 관리자 앱의 HTTP 요청(부하 분산기 경유)을 받아 인증·역할(관제 관리자 / 정비 담당자)을 확인하고 관제조치처리·정비완료처리에 넘긴다 | I운영조치요청 | 원격 잠금·해제, 확인 필요 건 처리, 기준값 설정, 장비 복구 확인, 정비 완료 요청 (상태를 바꾸는 관리자 요청. 조회는 조회 노드) |
| presentation | 반납처리FC | 인식 리더기의 상시 TCP 연결에서 태그 인식 통보를 받아 반납처리에 넘기고, 처리 결과가 나오면 수신 확인을 보낸다. 수신 확인을 받지 못한 리더기는 다른 노드로 다시 보낸다(QA-02) | I태그인식통보 | 태그 인식 통보(거치대 ID, 자전거 ID, 인식 시각, 통보 일련번호) |
| business logic | 반납처리 | UC-01 단계 1~9와 A1·A2·E1~E4: 반납 처리 행 시작, 잠금, 반납 확정 커밋([판정 작업] 함께 기록), 키오스크 표시, 이용자 알림, 판정 작업 적재 | I반납통보 | 반납 접수. 같은 자전거의 중복·지연 통보는 기존 결과를 돌려준다 |
| business logic | 대여처리 | UC-02: 대여 제한·자전거 상태·거치대 서비스 상태 확인, 선점, 잠금 해제, 대여 확정 | I대여요청 | 대여 요청. 같은 요청 ID는 한 번만 처리한다 |
| business logic | 예약처리 | UC-09 예약·예약 취소와 예약 수수료 결제 요청, UC-08 만료 예약 자동 취소 | I예약요청 | 예약, 예약 취소 |
|  |  |  | I예약만료 | 예약만료 Timer 주기마다 만료 예약을 취소 |
| business logic | 이용자결제관리 | UC-07 결제수단 등록(빌링키 발급·저장), UC-15 미결제 요금 결제와 대여 제한 해제. 둘 다 이용자의 결제수단(빌링키)과 미결제 해소를 다루며, 변경 요인은 결제수단·미결제 정책 하나다 | I이용자결제 | 결제수단 등록, 미결제 요금 결제 |
| business logic | 요금결제 | UC-04 요금 결제: write-ahead 결제 기록, 승인 요청, 결과 조회, 실패 시 미결제 등록과 알림. 환불(취소 기록)도 같은 규칙으로 처리(QA-03). 후속 처리 노드에도 같은 컴포넌트를 둔다 | I요금결제 | 결제, 결제 결과 확인, 환불, 환불 결과 확인 |
| business logic | 관제조치처리 | UC-11 확인 필요 건 처리·기준값 설정·장비 복구 확인, UC-12 원격 잠금 제어(재배치 중 지정). 관제 관리자의 조치만 맡는다 | I관제조치 | 원격 잠금·해제, 확인 필요 건 처리, 기준값 설정, 장비 복구 확인 |
| business logic | 정비완료처리 | UC-13 정비 완료 처리(정비 필요 자전거를 대여 가능으로 복귀). 정비 담당자의 조치만 맡는다 | I정비조치 | 정비를 마친 자전거를 대여 가능으로 복귀 |
| business logic | 중단처리정리 | 2초마다 lease가 지난 "반납 처리 중"·"대여 처리 중" 행을 넘겨받아, 잠금 상태 조회로 확정·취소·"확인 필요"로 정리한다(QA-02). 노드 안 스케줄러로 동작한다 | 없음 | |
| system access | 잠금장치GW | 잠금 장치 인터페이스(TCP)로 잠금·해제 명령과 상태 조회를 보낸다. 응답 시간 초과 1초 | I잠금제어 | 잠금, 해제, 잠금 상태 조회. 잠금 장치 한 종류의 명령 묶음이고, 반납처리·대여처리·중단처리정리가 모두 잠금 상태 조회를 쓰므로 나누지 않는다 |
| system access | 키오스크GW | 키오스크 인터페이스(TCP)로 표시 요청을 보낸다 | I표시 | 거치대 표시 요청(반납 확정, 재거치 안내, 대여 가능, 정비 필요 등) |
| system access | 판정작업전달GW | 후속 작업 큐 브로커(AMQP)에 판정 작업을 적재한다. 브로커 2대 이상에 기록된 뒤 성공을 응답한다 | I판정작업등록 | 판정 작업 등록, 미완료 판정 작업 재등록 |
| system access | 결제대행GW | 결제 인터페이스(HTTPS)로 빌링키 발급, 승인, 거래 결과 조회, 취소를 요청한다. 응답 시간 초과 10초 | I빌링키발급 | 카드 인증 정보로 정기 결제용 키 발급 |
|  |  |  | I결제승인 | 결제 승인, 거래 결과 조회, 결제 취소 |
| system access | 앱푸시GW | 앱 푸시 인터페이스(HTTPS)로 알림 발송을 요청한다. 알림 키로 중복을 거른다 | I알림발송 | 수신자·알림 유형·알림 키로 발송 요청 |
| data access | 거래DAC | 거래 DB 접근. 처리 행 lease·버전 조건부 갱신, 부분 고유 제약, 연결 풀(대여·반납 100, 후속 처리 20, 장비 감시 10) | I반납기록 | 반납 처리 행 시작·확정·해제, lease 연장 |
|  |  |  | I대여기록 | 대여 처리 행 시작·확정·취소, lease 연장 |
|  |  |  | I처리행인수 | lease가 지난 반납·대여 처리 행 넘겨받기 |
|  |  |  | I예약기록 | 예약 생성·취소, 만료 예약 취소 |
|  |  |  | I관제조치기록 | 원격 조치, 확인 필요 처리, 기준값 기록 |
|  |  |  | I정비완료기록 | 정비 완료 기록 |
|  |  |  | I대여제한기록 | 이용자 대여 제한 표시 갱신 |
| data access | 정산DAC | 정산 DB 접근. [결제 기록]·[취소 기록]의 write-ahead와 부분 고유 제약, [결제 토큰] | I결제기록 | 결제 기록 생성·결과 반영, 취소 기록 전환·결과 반영 |
|  |  |  | I미결제조회 | 이용자의 미결제 목록 조회 |
|  |  |  | I결제토큰조회 | 빌링키 조회 |
|  |  |  | I결제토큰저장 | 빌링키 저장 |
| data access | 장비상태DAC | 장비 상태 DB 접근 | I장비복구기록 | 관제 관리자의 장비 복구 확인 기록 (드묾) |

## 후속 처리 노드
## System Structure Model
<Simplified version>

**그림 5-3. 후속 처리 노드 Structure View (Simplified)**
![후속 처리 노드 Structure View Simplified](../diagrams/puml/png/structure_followup_simple.png)

<Strict version>

**그림 5-4. 후속 처리 노드 Structure View (Strict)**
![후속 처리 노드 Structure View Strict](../diagrams/puml/png/structure_followup_strict.png)
범례: 그림 5-2와 같다. I판정작업큐(후속 작업 큐 브로커의 판정작업전달 큐)는 받는 쪽(위, 파손판정FC)과 보내는 쪽(아래, 판정작업전달GW)에 나누어 그렸다.<!-- 원본: Simplified `../diagrams/puml/ch5/structure_followup.iuml`·`structure_followup_simple.puml`, Strict `gen_structure_strict.py`(→ `structure_followup_strict.puml`), PNG: `../diagrams/puml/png/structure_followup_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **판정 작업자 풀 (QA-05)**: 파손판정FC가 브로커에서 작업을 받는다(Point-to-Point Messaging). 노드당 미리 받는 작업은 150건, 판정 동시 실행은 32건이다. 파손판정은 결과 커밋과 알림 요청을 마친 뒤 처리 완료를 돌려주고, 그때 FC가 ack를 보낸다. 판정재확인은 5초마다 미완료 작업을 재투입 큐에 다시 넣는다(Retry).
- **정산 (QA-03)**: 정산결제는 정산 DB에서 대상을 lease로 가져간다(Repository Style). 결제와 환불은 요금결제에 맡긴다(UC-04 «include»).
- **읽기 분리 (QA-01)**: 확정된 대여와 대여소 현황은 거래복제본DAC(조회용 복제본)로 읽는다. 거래 DB에는 판정 결과와 대여 제한 표시만 쓴다.

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| presentation | 파손판정FC | 후속 작업 큐 브로커의 후속 작업 큐(재투입 큐 먼저)에서 작업을 받아 파손판정에 넘긴다. 처리 중에는 10초마다 보이지 않음 시간을 연장하고, 끝나면 ack를 보낸다 | 없음 (브로커에서 받음) | |
| business logic | 파손판정 | UC-01 단계 10~13과 A3: 촬영(대기 3초, 재요청·재촬영 1회), 판정, 영상 저장, 결과 조건부 반영, 키오스크 표시, 정비 담당자 알림 | I판정실행 | 판정 작업 1건 실행. 이미 "완료"인 작업은 촬영 없이 남은 표시·알림만 한다 |
| business logic | 판정재확인 | 5초마다 기준 시간(처음 40초, 재투입 뒤 60초)이 지난 "대기" 작업과 알림 상태 "요청 전" 작업을, 투입 시각 조건부 갱신에 성공한 것만 재투입 큐에 넣는다(노드당 초당 약 35건). 노드 안 스케줄러로 동작한다 | 없음 | |
| business logic | 정산결제 | UC-05: 등록 lease를 가진 노드 1대가 정산 대상·환불 대기를 등록하고 매시간 대사한다. 각 노드는 대상을 100건씩 가져가 요금을 계산하고 결제·환불·결과 확인을 요금결제에 맡긴다. 대여 제한 표시를 갱신한다(QA-03) | I정산주기 | 결제처리 Timer의 1분 주기 실행 |
| business logic | 요금결제 | 대여·반납 노드와 같음 | I요금결제 | 대여·반납 노드와 같음 |
| business logic | 재배치추천 | UC-10: 10분 주기로 대여소 현황을 읽어 부족·과잉 대여소를 [재배치 추천 목록]에 쓰고 관제 관리자에게 알린다 | I추천주기 | 재배치추천 Timer의 주기 실행 |
| system access | 거치대카메라GW | 카메라 인터페이스(TCP)로 촬영을 요청하고 영상(JPEG)을 받는다. 영상 수신 대역 합계 500Mbps 상한(QA-01) | I촬영 | 거치대 촬영 요청 |
| system access | 키오스크GW | 대여·반납 노드와 같음 | I표시 | 대여·반납 노드와 같음 |
| system access | 판정작업전달GW | 대여·반납 노드와 같음 (판정재확인의 재투입) | I판정작업등록 | 대여·반납 노드와 같음 |
| system access | 결제대행GW | 대여·반납 노드와 같음. 노드당 초당 50건 상한, 처리량 초과 응답 시 절반으로 감속(QA-03) | I결제승인 | 대여·반납 노드와 같음 |
| system access | 앱푸시GW | 대여·반납 노드와 같음 | I알림발송 | 대여·반납 노드와 같음 |
| data access | 반납영상DAC | 영상 저장소(HTTPS 객체 접근)에 반납 영상을 30일 보관한다. 결과 커밋 전에 저장한다 | I영상기록 | 판정 작업 영상 저장 |
| data access | 거래DAC | 대여·반납 노드와 같음 (그룹 연결 상한 20) | I판정결과기록 | 거치대 서비스 상태 조회, 판정 결과 조건부 반영, 알림 상태 갱신, 미완료 작업 조회, 투입 시각 조건부 갱신 |
|  |  |  | I대여제한기록 | 대여·반납 노드와 같음 |
| data access | 거래복제본DAC | 조회용 복제본 접근(읽기 전용) | I정산대상읽기 | 확정 대여, 시스템 귀책 취소 예약 읽기 (겹쳐 읽기) |
|  |  |  | I현황조회 | 대여소 현황, 정비 대상, 확인 필요 목록 읽기 |
| data access | 정산DAC | 대여·반납 노드와 같음. 정산 대상 lease·버전 | I정산기록 | 정산 대상·환불 대기 등록, 대상 가져가기, 정산 결과 반영, 정산 보류 |
|  |  |  | I결제기록 | 대여·반납 노드와 같음 |
|  |  |  | I결제토큰조회 | 대여·반납 노드와 같음 |
| data access | 장비상태DAC | 장비 상태 DB 접근 | I재배치추천기록 | 재배치 추천 목록 기록 |

## 장비 감시 노드
## System Structure Model
<Simplified version>

**그림 5-5. 장비 감시 노드 Structure View (Simplified)**
![장비 감시 노드 Structure View Simplified](../diagrams/puml/png/structure_monitor_simple.png)

<Strict version>

**그림 5-6. 장비 감시 노드 Structure View (Strict)**
![장비 감시 노드 Structure View Strict](../diagrams/puml/png/structure_monitor_strict.png)
범례: 그림 5-2와 같다. 큰 컴포넌트 안의 컴포넌트는 장비상태조회의 부품이며, Strict 버전에서는 장비상태조회의 바깥 Port(p점검주기·r조회요청·r장비상태기록·r거치대서비스기록·r알림)가 같은 이름의 부품 Port와 외부 인터페이스를 잇는다(Delegation). 판정은 r재조회등록으로 재조회의 I재조회등록을 부른다. 상태조회GW는 조회 결과를 요청한 부품(주기스케줄러·재조회)에 비동기로 돌려주고, 그 부품이 r조회결과로 판정의 I조회결과에 넘긴다. 그래서 상태조회GW는 위 층을 부르지 않는다(Layer 단방향).<!-- 원본: Simplified `../diagrams/puml/ch5/structure_monitor.iuml`·`structure_monitor_simple.puml`, Strict `structure_monitor_strict.puml`, PNG: `../diagrams/puml/png/structure_monitor_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **적응형 조회 (QA-04)**: 주기스케줄러가 200초에 맡은 구간의 장치를 고르게 배치한다(Ping/Echo). 무응답 장치는 재조회가 30초 간격으로 2회 다시 조회한다(Manage Sampling Rate, Retry).
- **비동기 조회**: 상태조회GW는 응답을 기다리는 동안 작업자를 붙잡지 않는다. 상태 응답과 시간 초과(2초)는 상태조회의 비동기 완료로 요청한 부품에 돌려주고, 그 부품이 판정에 넘긴다(Introduce Concurrency, Exception detection).
- **서비스 조정**: 판정이 서비스 조정(Removal from service)과 알림 마무리를 맡는다. 주기스케줄러·재조회·판정은 함께 바뀌는 탐지 규칙이므로 장비상태조회 하나로 묶었다(CCP).

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| business logic | 장비상태조회 | UC-03 전체. 대여소 해시 구간을 lease(10초, 3초마다 갱신)로 맡는다. 부품은 셋이다.<br>· 주기스케줄러: 200초 정기 조회 배치, 미완료 표시<br>· 재조회: 의심·복구 확인 30초, 복구 감시 60초 재조회<br>· 판정: 고장 응답·연속 3회 무응답 판정, 거치대 서비스 조정(예약 취소 포함), 관제·이용자 알림, 후속 처리 상태 "요청 전"→"요청함" | I점검주기 | 장비점검 Timer의 주기 실행 |
| system access | 상태조회GW | 장치 4종에 각 장치 인터페이스(TCP)로 상태 조회를 비동기로 보내고, 응답 대기 제한(2초)을 잰다. 상태 조회 대역 합계 300Mbps 상한(QA-01) | I조회요청 | 장치 ID·장치 종류·대기 제한으로 상태 조회. 결과(상태 응답 또는 시간 초과)는 비동기 완료로 요청한 부품에 돌려준다 |
| system access | 앱푸시GW | 대여·반납 노드와 같음 | I알림발송 | 대여·반납 노드와 같음 |
| data access | 장비상태DAC | 장비 상태 DB 접근. 구간 lease, 무응답 횟수의 부분 인덱스(QA-04) | I장비상태기록 | 구간 lease 갱신, 점검 목록 조회, 점검 결과·판정 기록, 후속 처리 상태 갱신, 재조회 대상 조회, 미완료 표시 |
| data access | 거래DAC | 대여·반납 노드와 같음 (그룹 연결 상한 10) | I거치대서비스기록 | 거치대 서비스 상태 조건부 변경과 그 거치대 예약의 시스템 귀책 취소 |

## 조회 노드
## System Structure Model
<Simplified version>

**그림 5-7. 조회 노드 Structure View (Simplified)**
![조회 노드 Structure View Simplified](../diagrams/puml/png/structure_query_simple.png)

<Strict version>

**그림 5-8. 조회 노드 Structure View (Strict)**
![조회 노드 Structure View Strict](../diagrams/puml/png/structure_query_strict.png)
범례: 그림 5-2와 같다.<!-- 원본: Simplified `../diagrams/puml/ch5/structure_query.iuml`·`structure_query_simple.puml`, Strict `gen_structure_strict.py`(→ `structure_query_strict.puml`), PNG: `../diagrams/puml/png/structure_query_*.png` -->

설계 기법은 다음과 같이 적용했다.
- **조회 격리 (QA-01, QA-11)**: 읽기 위주 요청만 받는 노드라 상태가 없고, 거래 DB 대신 조회용 복제본을 읽는다(Maintain Multiple Copies of Data).
- **노드 장애**: 노드 1대가 멈추면 부하 분산기가 경로에서 빼기만 하면 된다(QA-02).
- **Client별 인터페이스**: 이용자 앱과 관리자 앱의 조회를 다른 인터페이스로 받는다(ISP). 관리자 조회는 역할(관제·정비·상담)에 따라 범위를 제한한다.

## Component List

| Layer | Component | Component<br>Responsibility | Provided<br>Interfaces | Provided Interfaces 설명 |
| --- | --- | --- | --- | --- |
| presentation | 현황이력조회FC | 이용자 앱·관리자 앱의 조회 HTTP 요청(부하 분산기 경유)을 받아 인증·역할·조회 범위를 확인하고 대여소조회·관제현황조회·이력조회에 넘긴다 | I대여소조회요청 | 주변 대여소 조회 (이용자 앱) |
|  |  |  | I관제현황조회요청 | 대여소·장비 현황, 재배치 추천, 확인 필요 목록, 정비 대상 조회 (관리자 앱) |
|  |  |  | I이력조회요청 | 이용자 본인 이용 이력, 상담원의 이용·결제 이력 조회 |
| business logic | 대여소조회 | UC-06: 위치·반경으로 주변 대여소와 대여 가능 자전거·빈 거치대 수를 돌려준다(1초 응답, 10초 안 현황, QA-11) | I대여소조회 | 주변 대여소 조회 |
| business logic | 관제현황조회 | UC-11 현황·확인 필요 목록 조회, UC-10 재배치 추천 조회, UC-13 정비 대상 조회. 담당 범위(전국 / 시·도)로 거른다. 모두 관리자 앱의 현황 목록을 복제본·장비 상태 DB에서 읽는 조회로, 변경 요인은 조회 항목과 담당 범위 규칙 하나다 | I관제현황 | 대여소 현황, 장비 고장, 재배치 추천, 확인 필요 목록, 정비 대상 조회 |
| business logic | 이력조회 | UC-14 상담원의 이용·결제 이력 조회와 이용자 본인 이력 조회 | I이력조회 | 이용 이력, 이용·결제 이력 조회 |
| data access | 거래복제본DAC | 후속 처리 노드와 같음 | I현황조회 | 후속 처리 노드와 같음 |
|  |  |  | I이력읽기 | 이용자별 대여 이력 읽기 |
| data access | 장비상태DAC | 장비 상태 DB 읽기 | I장비현황읽기 | 장비 고장, 재배치 추천 읽기 |
| data access | 정산DAC | 정산 DB 읽기 | I결제이력읽기 | 결제 이력, 수기 확인 대상 읽기 |

## Interface Specification
제공 인터페이스의 operation은 다음과 같다. Behavior View의 message는 이 operation과 이름·인자가 같다. 인자의 타입은 이름이 뜻하는 값(ID·시각·금액 등)이며, 반환 타입의 내용은 각 UC의 응답과 같다.

**그림 5-9. Interface Specification: presentation·business logic (대여·반납 노드)**
![Interface Specification presentation business logic rental](../diagrams/puml/png/interfaces_presentation.png)

**그림 5-10. Interface Specification: presentation·business logic (후속 처리·장비 감시·조회 노드)**
![Interface Specification presentation business logic others](../diagrams/puml/png/interfaces_business.png)

**그림 5-11. Interface Specification: system access**
![Interface Specification system access](../diagrams/puml/png/interfaces_gateway.png)

**그림 5-12. Interface Specification: data access**
![Interface Specification data access](../diagrams/puml/png/interfaces_data.png)
범례: «interface» 상자 = 인터페이스(Class Diagram), 점선 구분 아래 "제공:" = 제공 컴포넌트, + = operation(인자): 반환 타입.<!-- 원본: `../diagrams/puml/ch5/gen_interfaces.py`(인터페이스 정의, 실행하면 `interfaces_*.puml` 생성), PNG: `../diagrams/puml/png/interfaces_*.png` -->

인터페이스 이름은 구현 방식이 아니라 기능으로 지었다. 예를 들어 I조회요청은 장치 종류나 프로토콜을 드러내지 않는다. 장치·외부 시스템의 인터페이스(2장)는 Gateway가 감싸므로, 장치 프로토콜이 바뀌어도 Gateway만 바뀐다.

## Behavior View
상세 UC 5개 중 QA와 가장 많이 이어지는 UC 3개를 그린다. UC-01은 QA-01·02·05, UC-03은 QA-04, UC-05는 QA-03이다. QA-02의 노드 장애 처리는 UC 흐름 안에서 보이지 않으므로 장애 시나리오를 따로 그린다(그림 5-18). lifeline은 Structure View 컴포넌트의 인스턴스(인스턴스 이름: 컴포넌트)다. 노드 구획(box)은 Deployment View의 노드와 같다. 장비상태조회의 부품은 "장비상태조회/부품"으로 적었다. 각 노드의 DB·저장소는 DAC 뒤에 있어 lifeline으로 그리지 않는다.

## UC-01 자전거 반납
UC-01은 반납 확정(단계 1~9)과 파손 점검(단계 10~13)을 다른 노드에서 처리한다. 그래서 두 그림으로 나누었다. 그림 5-13은 잠금에 성공해 반납이 확정된 경우에만, 판정 작업을 적재한 바로 뒤에서 Interaction Use(ref)로 파손 점검(그림 5-14)을 가리킨다.

**그림 5-13. UC-01 자전거 반납 Sequence Diagram (반납 확정)**
![UC-01 반납 확정 Sequence](../diagrams/puml/png/behavior_uc01_return.png)

**그림 5-14. UC-01 자전거 반납 Sequence Diagram (파손 점검)**
![UC-01 파손 점검 Sequence](../diagrams/puml/png/behavior_uc01_inspect.png)
범례: 세로선 = 컴포넌트 인스턴스(«external» = 노드 밖의 장치·외부 시스템), 회색 묶음(box) = 배치된 노드, 실선·채워진 화살촉 = 동기 요청, 실선·열린 화살촉 = 비동기 메시지, 점선 = 응답, alt·opt = 조건 분기, ref = Interaction Use, 노트 = 상태·조건 설명. Gateway와 장치 사이의 message는 2장 External Interface의 operation이다.<!-- 원본: `../diagrams/puml/ch5/behavior_uc01_return.puml`, `behavior_uc01_inspect.puml`, PNG: `../diagrams/puml/png/behavior_uc01_*.png` -->

4장 결정은 다음 위치에 나타난다.
- **QA-01**: 반납처리는 반납 확정 표시와 수신 확인을 먼저 보낸 뒤 판정 작업을 비동기로 적재한다. 촬영과 판정은 후속 처리 노드가 한다.
- **QA-02**: 반납처리시작이 lease와 버전을 기록한다. 반납확정은 버전이 같을 때만 성공하고, 잠금 명령 직전에 lease를 확인한다.
- **QA-05**: 적재 실패나 작업자 장애는 판정재확인과 큐 재전달이 처리한다. 결과는 조건부 갱신이라 한 번만 반영된다.

## UC-03 장비 고장 감지

**그림 5-15. UC-03 장비 고장 감지 Sequence Diagram**
![UC-03 장비 고장 감지 Sequence](../diagrams/puml/png/behavior_uc03_monitor.png)
범례: 그림 5-13과 같다. loop = 반복. 장치 4종은 같은 순서로 조회하므로 :대여소장치 하나로 그렸고, 상태조회GW가 장치 종류에 맞는 인터페이스(리더기 상태조회·잠금 장치·카메라·키오스크)로 보낸다.<!-- 원본: `../diagrams/puml/ch5/behavior_uc03_monitor.puml`, PNG: `../diagrams/puml/png/behavior_uc03_monitor.png` -->

QA-04 DA #2는 다음 위치에 나타난다.
- **적응형 조회 주기**: 정기 조회는 200초, 의심 장치의 재조회는 30초 간격 2회다.
- **서비스 조정과 예약 취소**: 서비스상태변경이 대여·반납 중지와 그 거치대 예약의 취소를 한 트랜잭션에 쓴다.
- **알림 마무리**: 판정기록이 "요청 전"을 남기고, 알림이 끝나면 "요청함"으로 바꾼다.

## UC-05 요금 정산·결제 후속 처리
UC-05는 UC-04 요금 결제를 «include»한다. 그림 5-16은 이를 Interaction Use(ref)로 표현하고, 참조하는 UC-04는 그림 5-17에 그린다. UC-04는 예약처리(UC-09)와 이용자결제관리(UC-15)도 같은 요금결제 컴포넌트로 쓴다.

**그림 5-16. UC-05 요금 정산·결제 후속 처리 Sequence Diagram**
![UC-05 요금 정산 Sequence](../diagrams/puml/png/behavior_uc05_settle.png)

**그림 5-17. UC-04 요금 결제 Sequence Diagram (그림 5-16의 ref)**
![UC-04 요금 결제 Sequence](../diagrams/puml/png/behavior_uc04_payment.png)
범례: 그림 5-13과 같다. 그림 5-17의 "호출자"는 Interaction Use를 부르는 쪽(정산결제·예약처리·이용자결제관리)이고, 노드 구획은 호출자가 있는 노드다.<!-- 원본: `../diagrams/puml/ch5/behavior_uc05_settle.puml`, `behavior_uc04_payment.puml`, PNG: `../diagrams/puml/png/behavior_uc05_settle.png`, `behavior_uc04_payment.png` -->

QA-03 DA #1은 다음 위치에 나타난다.
- **대상 가져가기**: 대상가져가기가 lease 30초로 100건씩 가져간다. 노드가 멈추면 lease가 지난 행을 다른 노드가 먼저 가져간다.
- **write-ahead**: 결제기록생성이 승인 요청보다 먼저 커밋된다.
- **결과 조회만**: 결과를 모르는 결제는 같은 거래 고유번호로 거래결과조회만 한다.

## QA-02 대여·반납 노드 장애 시 처리 인수
반납 처리 중(잠금 명령을 보낸 직후) 대여·반납 노드 1이 멈춘 경우다. 4장 그림 4-8(QA-02 DA #1 Behavior)과 같은 흐름을 5장 컴포넌트 인스턴스와 Interface operation으로 그렸다.

**그림 5-18. QA-02 대여·반납 노드 장애 시 처리 인수 Sequence Diagram**
![QA-02 장애 인수 Sequence](../diagrams/puml/png/behavior_qa02_failover.png)
범례: 그림 5-13과 같다. × = 노드 중단으로 끝난 인스턴스, loop = 반복.<!-- 원본: `../diagrams/puml/ch5/behavior_qa02_failover.puml`, PNG: `../diagrams/puml/png/behavior_qa02_failover.png` -->

QA-02 DA #1은 다음 위치에 나타난다.
- **Timeout**: 부하 분산기가 health check 3회 연속 실패(3초)로 노드 1을 경로에서 뺀다. 인식 리더기는 다른 노드로 재연결해 같은 통보를 다시 보낸다.
- **lease와 조건부 갱신**: 노드 2의 반납처리는 lease가 남은 행을 보고 새 처리를 시작하지 않는다. lease가 지나면 중단처리정리가 만료처리행인수로 행을 넘겨받고, 조건부 갱신이라 한 노드만 넘겨받는다. 넘겨받은 뒤에는 잠금상태조회를 먼저 하고 결과대로 정리한다.
- **버전 펜싱**: 넘겨받을 때 버전이 2로 오르므로, 되살아난 노드 1이 버전 1로 보내는 반납확정은 거부된다.

## Deployment View
## Deployment Model

**그림 5-19. Deployment Model**
![Deployment Model](../diagrams/draw_io/png/ch5_deployment.png)
범례: 입체 상자 = Node(«application server» = 애플리케이션 서버, «database server» = DB 서버, «load balancer» = 부하 분산기, «message server» = 메시지 브로커 서버, «storage server» = 영상 저장소, «external device» = 시스템 밖 장치·이용자 단말, «external system» = 외부 시스템, «executionEnvironment» = 노드 안의 실행 환경(SW 플랫폼 / OS), [n] = 노드·장치 수, {…} = 사양·역할), «artifact» = 배포 단위(컴포넌트 1개 = 아티팩트 1개. 같은 이름은 같은 컴포넌트의 복사본. 후속 작업 큐 브로커의 판정작업전달은 브로커에 배포하는 큐 정의), 원통 = DB·큐·저장소, 실선 화살표 = 통신 경로(화살표 = Client → Server 방향, 라벨 = 경로 번호·Protocol·Multiplicity(Client 쪽 수 → Server 쪽 수)), 점선 화살표 = 복제·감시. 경로 내용은 아래 표에 있다.<!-- 원본: `../diagrams/tools/gen_ch5_deployment.py`(실행하면 `../diagrams/draw_io/ch5_deployment.drawio` 생성), PNG: `../diagrams/draw_io/png/ch5_deployment.png` -->

| 경로 | Client → Server | Protocol | Multiplicity | 내용 (피크 양) | 2장 External Interface |
| --- | --- | --- | --- | --- | --- |
| C1 | 이용자 단말 → 부하 분산기 | HTTPS | * → 1 (가상 IP) | 대여·예약·결제·조회 요청 (대여 초당 100건, 예약 30건, 조회 3,000건) | 이용자 앱 인터페이스 |
| C2 | 관리자 단말 → 부하 분산기 | HTTPS | * → 1 (가상 IP) | 관제·정비·상담 요청 | 관리자 앱 인터페이스 |
| C3 | 인식리더기 → 부하 분산기 | TCP (상시 연결) | * → 1 (가상 IP) | 태그 인식 통보 (초당 100건). 끊기면 1초 간격 재연결 | 리더기 통보 인터페이스 |
| C4 | 부하 분산기 → 조회 노드 | HTTP | 1 → 3 | 조회 요청을 경로로 나눔. health check 1초, 3회 실패 시 제외 | |
| C5 | 부하 분산기 → 대여·반납 노드 | HTTP, TCP | 1 → 3 | 대여·예약·결제·관리자 조치 요청과 태그 통보 연결. health check 같음 | |
| C6 | 대여·반납 노드 → 잠금장치·키오스크 | TCP | 3 → * | 잠금·해제·잠금 상태 조회, 표시 요청 (초당 약 400건 왕복) | 잠금 장치·키오스크 인터페이스 |
| C7 | 후속 처리 노드 → 거치대카메라·키오스크 | TCP | 6 → * | 촬영 요청·영상(초당 100건, 약 400Mbps, 상한 500Mbps), 판정 결과 표시 | 카메라·키오스크 인터페이스 |
| C8 | 장비 감시 노드 → 장치 4종 | TCP | 3 → * | 상태 조회 (초당 약 1만 건, 상한 300Mbps) | 리더기 상태조회·잠금 장치·카메라·키오스크 인터페이스 |
| C9 | 대여·반납·후속 처리 노드 → 결제 대행 시스템 | HTTPS | 3 → 1, 6 → 1 | 예약 수수료·미결제 결제와 빌링키(대여·반납), 이용 요금 결제·결과 조회·취소(후속 처리, 초당 300건 상한) | 결제 인터페이스 |
| C10 | 대여·반납·후속 처리·장비 감시 노드 → 앱 푸시 서버 | HTTPS | 3·6·3 → 1 | 반납 확정·확인 필요, 정비 필요·결제 실패·환불·재배치 추천, 고장·단절·복구 알림 | 앱 푸시 인터페이스 |
| C11 | 대여·반납·후속 처리 노드 → 후속 작업 큐 브로커 | AMQP | 3 → 3, 6 → 3 | 판정 작업 적재(초당 100건), 작업 수신·연장·ack·재투입 | |
| C12 | 대여·반납·후속 처리·장비 감시 노드 → 거래 DB 서버 | SQL (TCP) | 3·6·3 → 1 (원본) | 반납·대여·예약 커밋(연결 풀 100), 판정 결과(그룹 20), 거치대 서비스 상태(그룹 10) | |
| C13 | 대여·반납·후속 처리·조회 노드 → 정산 DB 서버 | SQL (TCP) | 3·6·3 → 1 (원본) | 예약 수수료 결제 기록, 정산·결제·취소 기록(초당 약 260건), 결제 이력 읽기 | |
| C14 | 대여·반납·후속 처리·장비 감시·조회 노드 → 장비 상태 DB 서버 | SQL (TCP) | 3·6·3·3 → 1 (원본) | 장비 복구 확인, 재배치 추천, 점검 결과·구간 lease, 장비 현황 읽기 | |
| C15 | 조회·후속 처리 노드 → 조회용 복제본 서버 | SQL (TCP) | 3 → 2, 6 → 2 | 대여소 현황·이력 읽기(초당 약 3,000건), 확정 대여 읽기 | |
| C16 | 후속 처리 노드 → 영상 저장소 | HTTPS (객체 저장) | 6 → 1 | 반납 영상 저장 (약 400Mbps) | |
| C17 | 거래 DB 서버 → 조회용 복제본 서버 | DB 복제 (커밋 로그) | 1 → 2 | 비동기 복제, 지연 목표 1초 | |
| C18 | DB 감시 노드 → 거래·정산 DB 서버 | TCP | 3 → 3 | 1초 확인, 원본 lease 10초 갱신, 장애 시 승격 | |

통신 경로는 다음 규칙을 지킨다.
- **방향**: 모든 경로는 요청을 먼저 보내는 쪽에서 받는 쪽으로 향한다. 시스템에서 이용자·관리자 단말로 가는 경로는 없다. 단말 알림은 앱 푸시 서버가 전달한다(2장).
- **Multiplicity와 선택 장치**: 상대가 여러 대인 경로는 상대를 고르는 방식을 정했다.
  - 단말·리더기 → 애플리케이션 노드: 부하 분산기 [2]가 고른다(Active-Standby, 가상 IP).
  - 브로커 [3]: 브로커 클라이언트가 고른다.
  - DB: 노드는 원본에만 쓰고, 승격 뒤 세대 번호를 확인해 새 원본으로 다시 연결한다(QA-02). 조회용 복제본 [2]는 DAC가 연결 풀에서 나누어 읽는다.
- **장치 쪽 경로**: 응답은 요청을 보낸 노드로 돌아온다(QA-01 메시지 경로 분리). 장치마다 고정된 서버가 없어 부하 분산기가 필요 없다.
- **실행 환경과 Protocol**: 실행 환경은 그 노드가 받는 Protocol에 맞춘 SW 플랫폼이다.
  - 대여·반납·조회 노드: HTTP 요청을 받으므로 JRE 17 위의 Tomcat 10을 둔다. 대여·반납 노드는 리더기의 상시 TCP 연결도 받으므로 Netty를 함께 둔다.
  - 후속 처리·장비 감시 노드: 받는 요청이 없고 브로커·DB·장치로 먼저 연결하므로 JRE 17만 둔다.
  - DB 서버 4종: PostgreSQL 16. 4장의 부분 고유 제약·부분 인덱스와 "동기 대기 1대 이상 기록 후 커밋"(RPO 0)을 그대로 쓴다.
  - 부하 분산기: HAProxy(L4/L7)와 keepalived(VRRP 가상 IP)로 Active-Standby를 구성한다.
  - 후속 작업 큐 브로커는 AMQP 메시지 브로커(3중 복제 큐), 영상 저장소는 S3 호환 객체 저장소, DB 감시 노드는 상용 DB 고가용성 관리 소프트웨어다. 모든 노드의 OS는 Linux다.
- **Gateway Port와의 일관성**: 각 경로의 Protocol은 Structure View에서 그 경로를 쓰는 Port의 stereotype과 같다. 예를 들어 C6은 잠금장치GW의 pLock «TCP», C11은 판정작업전달GW·FC의 pQueue «AMQP»다.

## Deployment Specification

| Name | Description | Deployed BL Components |
| --- | --- | --- |
| 이용자 단말 | 이용자 앱(개발 범위 밖)이 설치된 스마트폰. 대여·예약·결제·조회를 요청한다. 동시 접속 최대 10만 | 없음 |
| 관리자 단말 | 관리자 앱(개발 범위 밖)이 설치된 관제 PC·태블릿·현장 스마트폰. 관제·정비·상담 요청 | 없음 |
| 대여소 장치 (인식리더기, 잠금장치, 거치대카메라, 키오스크) | 거치대마다 1대씩, 종류별 50만 대(확대 시 100만 대). 리더기만 시스템에 먼저 통보하고, 나머지는 시스템의 요청에 응답한다 | 없음 |
| 부하 분산기 [2] | 이용자 단말·관리자 단말·인식 리더기의 연결을 받아 대여·반납 노드와 조회 노드로 나눈다(요청 경로 기준).<br>· Active 1대: 가상 IP로 요청을 받고, 1초 health check 3회 실패한 노드를 경로에서 뺀다.<br>· Standby 1대: Active를 1초마다 확인해 3회 응답이 없으면 약 1초 안에 가상 IP를 넘겨받는다.<br>처리 상태가 없어 넘겨받아도 처리가 갈라지지 않는다(QA-02) | 없음 |
| 대여·반납 노드 [3] | 반납·대여·예약·결제수단·미결제 결제와 관리자 조치를 처리한다. 지연에 민감한 처리만 모아 다른 처리의 CPU·연결·영상 대역과 나눈다(QA-01).<br>· 필요 용량은 약 2.3 core로 1대분이지만 3대가 모두 처리한다.<br>· 교체 전에 1대가 더 멈춰도 처리하도록 예비를 2대 둔다(QA-02).<br>· 노드가 멈추면 다른 노드의 중단처리정리가 lease 만료(10초) 뒤 처리 중 요청을 넘겨받는다 | 반납처리<br>대여처리<br>예약처리<br>이용자결제관리<br>요금결제<br>관제조치처리<br>정비완료처리<br>중단처리정리 |
| 후속 처리 노드 [6] | 파손 판정, 정산·결제·환불, 재배치 추천을 처리한다. 반납 확정 뒤 비동기 처리라 지연을 허용한다.<br>· 필요 용량은 약 51 core로 5대분이고, 예비 1대(N+1)를 더해 6대가 모두 처리한다.<br>· 판정은 큐에서 작업을 받고 정산은 정산 DB에서 lease로 가져간다. 1대가 멈추면 판정은 큐 재전달(30초), 정산은 lease 만료(30초) 뒤 다른 노드가 이어받는다(QA-03, QA-05).<br>· 정산 등록 lease를 가진 1대가 정산 대상 등록과 매시간 대사를 맡는다 | 파손판정<br>판정재확인<br>정산결제<br>요금결제<br>재배치추천 |
| 장비 감시 노드 [3] | 장치 상태 조회(UC-03)를 처리한다. 응답 대기가 많은 조회를 반납 노드와 나눈다(QA-01).<br>· 필요 용량은 적응형 조회 주기(200초)에서 약 20 core로 2대분이고, 예비 1대를 더해 3대가 모두 처리한다.<br>· 대여소 해시 구간을 lease로 나누어 맡고, 1대가 멈추면 남은 노드가 lease 만료(10초) 뒤 그 구간을 넘겨받는다(QA-04) | 장비상태조회 |
| 조회 노드 [3] | 대여소 조회, 관제 현황, 이력 조회를 처리한다. 조회용 복제본을 읽어 거래 DB에 부하를 주지 않는다(QA-01, QA-11).<br>· 필요 용량은 약 15 core로 2대분이고, 예비 1대를 더해 3대가 모두 처리한다.<br>· 상태가 없어 1대가 멈추면 부하 분산기가 경로에서 빼기만 하면 된다 | 대여소조회<br>관제현황조회<br>이력조회 |
| 후속 작업 큐 브로커 [3] | 후속 작업 큐(일반 큐, 재투입 큐)를 3대에 복제해 두고, 2대 이상 기록되면 적재를 확인한다. 1대가 멈춰도 메시지를 잃지 않고 전달을 이어간다. 2대 이상이 멈추면 자동 재시작으로 60초 안에 복구하고, 그동안의 작업은 판정재확인이 재투입한다(QA-05) | 판정작업전달 (후속 작업 큐 정의: 일반 큐, 재투입 큐) |
| DB 감시 노드 [3] | 상용 DB 고가용성 관리 소프트웨어를 3대에 둔다. 거래·정산 DB 원본을 1초마다 확인하고 원본에 10초 lease를 준다. 2대 이상이 3회 연속 응답 없음을 확인하면 lease 만료 뒤 로그가 가장 앞선 대기 DB를 승격한다(Voting, QA-02). 3대 중 1대가 멈춰도 남은 2대로 다수결을 유지한다. 업무 기능이 없고 직접 만드는 컴포넌트가 없다 | 없음 |
| 거래 DB 서버 [3] | [대여 정보](반납 확정까지), [자전거 상태], [대여소 현황], [예약 정보], [판정 작업] 등을 둔다.<br>· 원본 1대: 모든 쓰기를 받는다(피크 초당 약 560건).<br>· 동기 대기 2대(다른 랙): 1대 이상이 커밋 로그를 영구 기록해야 커밋된다(RPO 0). 원본이 멈추면 1대가 승격된다(QA-02) | 없음 |
| 조회용 복제본 서버 [2] | 거래 DB의 비동기 복제본(지연 목표 1초). 2대가 읽기(초당 약 3,000건)를 나누어 받고, 1대가 멈춰도 조회를 계속한다(QA-01, QA-11) | 없음 |
| 정산 DB 서버 [3] | [정산], [결제 기록], [취소 기록], [미결제 요금], [결제 토큰]을 둔다. 원본 1대와 동기 대기 2대로 거래 DB와 같은 규칙이다. 먼저 기록한 "승인 요청"을 잃지 않아 이중 청구가 없다(QA-03) | 없음 |
| 장비 상태 DB 서버 [2] | [장비 상태], 조회 이력, [재배치 추천 목록], 구간 lease를 둔다.<br>· 원본 1대: 모든 쓰기를 받는다.<br>· 비동기 대기 1대: 원본이 멈추면 승격된다. 잃은 최근 결과는 다음 조회로 회복된다(QA-02) | 없음 |
| 영상 저장소 [1식] | 반납 영상을 30일 보관하는 3중 복제 분산 저장소(약 130TB, 확대 시 약 260TB, QA-05) | 없음 |
| 결제 대행 시스템 [1] | 외부 PG. 빌링키 발급, 승인, 거래 결과 조회, 취소. 가맹점 허용량 초당 500건 | 없음 |
| 앱 푸시 서버 [1] | 외부 알림 서비스. 발송 요청을 받아 이용자 앱·관리자 앱에 전달한다(단말 전달은 best-effort) | 없음 |

Deployed BL Components는 Structure View의 business logic 층 컴포넌트와 같다. 대여·반납 8개, 후속 처리 5개, 장비 감시 1개, 조회 3개이며, 요금결제는 두 노드에 있다. 각 노드에는 이 밖에 같은 노드 Structure View의 FC·GW·DAC 아티팩트가 함께 배치된다(그림 5-19).
