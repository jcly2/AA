# 5장 전체 리뷰 (SW Architect 관점, 2026-12-14)

## 1. 대상과 기준

- 대상 md: `report/05-Architectural_Design_Description/architectural_design_description.md` (368행, 커밋 3b77bd5, 2026-12-14 16:36 KST). `<!-- -->` 안은 본문 판정에서 제외하고, 본문과 모순되는 것만 지적했다.
- 직접 연 그림(모두 PNG로 열어 확인):
  - 그림 5-1~5-8 `report/diagrams/draw_io/png/ch5_structure_{rental,followup,monitor,query}_{simple,strict}.png` 8장
  - 그림 5-17 `ch5_deployment.png`
  - 그림 5-9~5-16 `report/diagrams/puml/png/behavior_{uc01_return,uc01_inspect,uc01_recheck,uc02_rental,uc03_monitor,uc05_settle,uc04_payment,qa02_failover}.png` 8장
  - 원본 `puml/ch5/*.puml` 8개는 전부 읽었다. `gen_ch5_structure.py`·`gen_ch5_deployment.py`는 PNG와 대조만 했고 코드는 읽지 않았다.
- 기준: `guides/review_guide.md` 전체(3.0 A14~A19, 3.0.2, 3.5, 4절 P1~P28, 5절 M6~M16, 7절 결정, 8.2·8.3, 9절)와 `guides/ch5_writing_review_criteria.md`. 대조 자료는 4장(1,126행), 3장 UC-01~05·QA, 2장 External Interface·가정.
- 결정 존중: 서술 문단 유지·범례 기호 중심, «artifact» = BL 컴포넌트 1:1, C11b = 후속 처리 노드 → 브로커(Client → Server), 조회 노드 Structure 있음, 5장 앞머리 숨김은 모두 존중했다. 이를 뒤집는 지적은 없다.
- 이전 리뷰 `review_ch5_20261214.md` 5~7절 항목은 다시 올리지 않았다. 반영 상태만 3절에서 확인했다.
- 검토하지 않은 것:
  - 제출 docx(`submissions/final/*.docx`). 이번 요청 범위가 md와 그림이다. 가이드 6절 점검(w:del·w:ins, 템플릿 잔재, 쪽수)은 하지 않았다. 판정은 ❓ 확인 불가다.
  - 그림 PNG의 픽셀 단위 라벨 겹침. 화면 축소본으로만 봤다.

## 2. 총평

**잘된 점.** 네 곳 대조(Structure ↔ Component List ↔ Sequence ↔ Deployment)가 매우 촘촘하다.
- Sequence의 내부 message를 전수로 뽑아 Component List operation과 대조했다. 이름 불일치와 인자 개수 불일치는 0건이다(3절 ①).
- 호출 방향 47쌍이 모두 Strict 그림의 요구 → 제공 연결 위에 있다.
- 4장의 노드 수와 수치(3·6·3·3, 브로커 3, LB 2, DB 3·3·2, 복제본 2, lease 10/30초, 연결 상한 70·80·20·5·10, 재투입 40/60초, 175건, 22초·37초, 22.1/22.4 core)가 5장에 맞게 옮겨졌다.
- Port stereotype과 Comm. Path Protocol이 C3~C16 전부 일치한다.
- 3장 UC-01~05의 대안·예외 번호는 Sequence에 거의 다 있다.

**감점 위험.** Critical은 없다. Major 4건은 모두 "UC·4장 결정이 Component List·Sequence에 빠짐" 유형이다.
- ① UC-01 E1.3(예약됨 자전거 처리)과 E2의 잠금 실패 기록이 어느 컴포넌트에도 없다.
- ② 알림 중복 제거 단위가 "알림 키 하나"인데, 같은 대여 ID가 서로 다른 알림 3종의 키로 쓰여 정상 경로에서 결제 실패 알림이 걸러질 수 있다.
- ③ 4장 QA-01의 노드별 대역·요청 상한 분배·재분배가 CameraGW·StatusQueryGW에 없다. PaymentGW에는 있다.
- ④ SettleFees 한 컴포넌트의 책임과 ProcessReturn의 요구 인터페이스 수가 과하다(응집도·fan-out).

그 밖에 3장 단계 번호가 낡은 곳 2건, 숨김 대응표에 없는 5장 신규 이름(조회 노드), 숨김 주석의 옛 이름이 있다.

## 3. 대조 결과 (요청 필수 5항목)

### ① Component List operation·인자 ↔ Sequence message (전수)

방법: Component List 5개 표에서 `· name(args): ret` 줄을 모두 추출했다. `puml/ch5/*.puml` 8개에서 내부 lifeline 사이 message를 모두 추출해, 받는 쪽 컴포넌트의 같은 이름 operation과 이름·인자 개수·인자 이름을 자동 대조했다(스크립트로 재현함. 가이드 8.3의 자동 대조 항목).

| 결과 | 내용 |
| --- | --- |
| 이름 불일치 | 0건. 호출형 message(내부 lifeline 사이, 응답 제외) 중 operation이 없는 것은 없다. `MonitorEquipment/부품` lifeline 6개 operation(runCheckCycle, rebuildRecheck, notifyStatus, notifyTimeout, registerRecheck, cancelRecheck)은 수동으로 확인했다 |
| 인자 개수 불일치 | 0건 |
| 인자 이름 불일치 | `sendNotification`의 3번째 인자가 `notificationKey`인데 message는 bikeId·rentalId·jobId·reservationId·cancelId를 쓴다(→ 5절 Major ②). `updateRestriction`의 `true`·`false`(restricted)는 리터럴이라 정상이다. 아래 Minor m9에 `queryTransaction(cancelTxId)`(op 인자 `txNo`)와 ref의 `pay(…, rentalId, …)`(op 인자 `targetId`)도 적었다 |
| Sequence에 없는 operation | UC-06~15 전용 operation뿐이다(`reserveBike`, QueryStation·조회 DAC 계열 11개). 범위 결정(7절 12-10)에 따른다. `markRentalNeedsCheck`는 그림 5-16 노트에만 있고 message는 아니다(Minor m11) |
| 반환 타입 | message의 응답 이름(WorkItem, ConfirmResult, JobList, RestrictionRelease 등)이 operation 반환 타입과 같다 |
| 공개 범위 | 다른 컴포넌트에서 받는 message는 모두 인터페이스 operation이다. self message는 서술 문장이라 private operation 이름이 아니다(Minor m9) |

### ② Structure 요구·제공 ↔ Component List ↔ Sequence 방향

- Strict 4종 + Simplified 4종을 열어 확인했다. Component List의 모든 Provided Interface가 그림에 ball로 있고, 그림의 모든 요구 socket이 Sequence의 호출쌍과 일치한다.
- Sequence 호출쌍 47개(ProcessReturn → 7종 요구, SettleFees → 5종 등)가 모두 Strict의 요구 → 제공 연결 위에 있고 방향도 같다. 역방향 호출은 없다. 이를 반대로 보면, 그림에 요구 socket이 있는데 Sequence에서 한 번도 안 쓰는 것도 없다(범위 밖 UC 전용 `ProcessReservation`, 조회 노드 제외).
- Layer 방향 위반은 없다(presentation → BL → system access·data access). 같은 층 호출은 SettleFees → PayFee(IFeePayment) 한 곳이다. 눕힌 결합 기호로 표시했고 7절 결정이다.
- "○○ 노드와 같음" 칸은 가리키는 노드에 실제 컴포넌트와 operation 설명이 있다(KioskGW·PushGW·InspectionQueueGW·EquipmentStatusDAC·TransactionDAC·TransactionReplicaDAC·SettlementDAC).
- Behavior 노드 구획(box)이 Deployment 노드 이름과 같다: 대여·반납 노드, 후속 처리 노드, 장비 감시 노드, 후속 작업 큐 브로커, 그림 5-16의 노드 1·2.
- 조회 노드는 Sequence lifeline이 없어 Behavior ↔ Structure 대조 대상이 아니다. 범위 결정에 따른 것이며 본문 문단에 이유가 있다.

### ③ Deployment 그림·Comm. Path ↔ Port ↔ 2장 External Interface

| 경로 | 2장 Interface·방향 | 5장 경로 | Port stereotype·`[n]` (Strict) | 판정 |
| --- | --- | --- | --- | --- |
| C1·C2 | 이용자 앱·관리자 앱: 앱 → 시스템 | 단말 → LB, HTTPS, `* → 1` | (조회·대여 FC) «HTTP» `[1]`. LB가 TLS 종료 | ✅ (C2는 범위 밖이라 Port 없음, L343에 밝힘) |
| C3 | 리더기 통보: 리더기 → 시스템 | 리더기 → LB, TCP, `* → 1` | ReturnFC `pTagNotice` «TCP» `[1]` | ✅ |
| C6 | 잠금 장치·키오스크: 시스템 → 장치 | 대여·반납 → 장치, TCP, `3 → *` | LockGW·KioskGW «TCP» `[*]` | ✅ |
| C7 | 카메라·키오스크 | 후속 처리 → 장치, TCP, `6 → *` | CameraGW·KioskGW «TCP» `[*]` | ✅ |
| C8 | 리더기 상태조회 등 4종 | 장비 감시 → 장치 4종, TCP, `3 → *` | StatusQueryGW «TCP» `[*]` | ✅ |
| C9 | 결제: 시스템 → PG | HTTPS, `3 → 1, 6 → 1` | PaymentGW «HTTPS» `[1]` | ✅ |
| C10 | 앱 푸시: 시스템 → 푸시 서버 | HTTPS, `3·6·3 → 1` | PushGW «HTTPS» `[1]` | ✅ |
| C11a·b | (내부) | AMQP, `3 → 3`, `6 → 3`, C11b는 후속 처리 노드 → 브로커 | InspectionQueueGW·InspectionFrontController «AMQP» `[3]` | ✅ (결정 존중) |
| C12~C16 | (내부) | SQL·HTTPS | TransactionDAC `[1]`, SettlementDAC `[1]`, EquipmentStatusDAC `[1]`, TransactionReplicaDAC `[2]`, ReturnImageDAC «HTTPS» `[1]` | ✅ |

- EE Multiplicity는 2장과 같다: 장치 [50만..100만], 결제 [1], 앱 푸시 [1], 이용자 단말 `*`, 관리자 단말 [1..1,300].
- 실행 환경과 Protocol이 맞는다: HTTP는 Tomcat, 리더기 TCP는 Netty, LB는 HAProxy·keepalived. 실행 환경마다 QA 근거가 있다(L337~341).
- 서버 → 스마트폰 방향 경로는 없다.
- 지적은 연결 상한의 적용 단위가 모호하다는 것(m14), 5-17 «artifact» 문구(m16)뿐이다.

### ④ 4장 선택 DA의 결정·수치가 5장에 실현됐는가

| 4장 결정·수치 (위치) | 5장 | 판정 |
| --- | --- | --- |
| 노드 수 3·6·3·3, 브로커 3, LB 2, DB 감시 3, 거래·정산 DB 3, 장비 DB 2, 복제본 2 (4장 노드 구성 종합) | 그림 5-17 제목·Spec 표 | ✅ |
| lease 10초(처리 행·구간·등록)·30초(정산 대상) | L121, L142, L166, 5-14 `claimTargets(…, 30초)` | ✅ |
| 연결 상한 반납 70·대여 80·판정 20·정산 5·장비 감시 10 (4장 L111~119) | L75, L97, L121, 그림 5-2·5-4·5-6 | ✅ 수치, ⚠️ 적용 단위 (m14) |
| 재투입 40/60초, 5초, 175건, 150건·32건, 약 110건/초·22초·37초 | L117~121, L129, 5-11 | ✅ |
| 구간 lease 갱신 3초, 200초 조회, 30초 2회 재조회, 22.1/22.4 core | L161~166, 5-13 | ✅ |
| LB 1초 × 3회, 정리 약 15초, DB 승격 약 25초, LB 약 6초 (QA-02) | L296~301, 5-16 | ✅ |
| QA-02 정리 뒤 3초 재확인, 잔여 2초 lease 규칙 | 5-16 #34~41, 5-9·5-12 노트 | ✅ (2초 미만 분기는 노트뿐, m11) |
| 정리 상태 조회 1회 재시도, 정리용 연결 합계 30(계정당 15), 스캔 최대 500행, 노드당 동시 조회 500 (4장 L395~398) | 없음. 5-16 #16~19는 재시도 없이 바로 "응답 없음" 분기 | ⚠️ (m13) |
| **노드별 촬영·상태 조회 요청 상한 = 합계 ÷ 동작 노드 수, 노드 증감 시 재분배** (4장 L105) | CameraGW·StatusQueryGW는 "합계 500·300Mbps 상한"만 있다. PaymentGW만 노드당 50건·6대 합계 300건이 있다 | ❌ (→ Major ③) |
| 결제 허용량 500건 아래, 노드당 50건·동시 500건 | L121, L135, 5-15 노트 | ✅ |
| QA-03 결과 반영 한 트랜잭션, 제한 순서, 시퀀스 버전, 등록 세대, 대사 | L130·L142, 5-14 | ✅ |
| 알림 키 규칙(4장 L595·L986·L983: 대여 ID·판정 작업 ID) | 5장 INotification의 "같은 알림 키는 한 번만" | ❌ 키 충돌 (→ Major ②) |

### ⑤ 3장 UC 단계 번호·대안·예외 ↔ 5장 Sequence

| UC | 대안·예외 실현 | 문제 |
| --- | --- | --- |
| UC-01 (그림 5-9~5-11) | 단계 1~11, A1·A2·A3, E1.1·E1.2·E2·E3·E4·E5가 있다 | **E1 단계 3**(예약됨이면 [예약 정보] 취소·[취소 기록] 환불 대기·이용자 알림)이 없다. **E2 단계 1**의 [대여 정보] 잠금 실패 기록이 없다 → Major ① |
| UC-02 (5-12) | 단계 1~5, A1~A3, E1~E4 모두 있다 | 없음 |
| UC-03 (5-13) | 단계 1~4, A1~A3, E1~E3 모두 있다 | 노트에 낡은 번호 "(단계 5)"(puml L123, PNG에서도 보임). 3장 UC-03은 단계 1~4다 → m1 |
| UC-04 (5-15) | 기본 흐름, A1~A4, E1·E2 | 없음. UC-04 A3 단계 1(미결제 등록)·단계 2~3(실패 알림)은 호출자 SettleFees가 맡는 구조다(m15) |
| UC-05 (5-14) | 단계 1~3, A1~A7, E1~E4 모두 있다 | md L143의 "UC-05 A4 단계 4"는 낡은 번호다. 환불 반영은 단계 3, 단계 4는 푸시 접수 응답이다 → m2. 5-14 "UC-01 E1로 취소된 예약"을 읽는 쪽은 있으나 취소하는 쪽이 UC-01 Sequence에 없다 → Major ① |

### A14~A19 요약

| # | 판정 | 근거 |
| --- | --- | --- |
| A14 | 대상 아님 | 3장 → 4장 연결로 이번 범위가 아니다 |
| A15 | ⚠️ | 4장 결정의 대부분이 View에 그려졌다. 예외는 Major ③(노드별 상한 분배), m13(QA-02 정리 수치) |
| A16 | ⚠️ | UC-01~05 모두 Sequence가 있고 lifeline = 컴포넌트, message = operation이다. 예외는 UC-01 E1.3·E2(Major ①) |
| A17 | ✅ | Spec 표 BL 목록(대여·반납 4, 후속 처리 4, 장비 감시 1, 조회 1)이 그림 5-17 «artifact»·Structure BL 층과 같다. L367 문구는 m16 |
| A18 | ✅ | ③ 표 |
| A19 | ⚠️ | 그림 번호 5-1~5-17 연속, 본문 참조 유효, 4장 그림 번호(4-8·4-12·4-25) 유효. 예외는 m1~m3 |

## 4. Critical

없음. 이번 범위(md·그림)에서 양식 위반, 미완성 흔적("TBD" 등), 작성 방법 템플릿 잔재는 찾지 못했다. docx는 미검토다(❓).

## 5. Major

### Major ① UC-01 E1.3·E2가 어느 컴포넌트에도 실현되지 않음

- **현재**
  - 3장 UC-01 E1 단계 3: "그 자전거가 '예약됨'이었다면 [예약 정보]를 '취소(시스템 귀책)'로 바꾸고 예약 수수료 [취소 기록]을 '환불 대기'로 생성하며, 앱 푸시 서버에 알림 발송 요청(이용자, 예약 취소·환불 예정)을 보낸다."
  - 3장 UC-01 E2 단계 1: "[대여 정보]에 잠금 실패(시각, 거치대)를 기록하며 반납 처리 상태를 해제"(7절 12-14 결정, QA-01 처리 누락 판정용).
  - 그림 5-9 E1.2 분기(#13~20)는 `recordAbnormalTag` → `sendNotification(담당 관제 관리자, "이상 태그", bikeId)`에서 끝난다. 예약 취소와 이용자 알림이 없다.
  - Component List L97의 `recordAbnormalTag` 설명도 "[자전거 상태]를 확인 필요로 바꾸고…"까지만 있다.
  - 그림 5-9 E2 분기(#40~43)는 `releaseReturn(rentalId, version)`만 부른다. L97 `releaseReturn` 설명에 실패 기록이 없고, 인자에도 실패 시각·거치대가 없다.
  - 반면 5-14 #8과 L141은 "UC-03 A2, UC-02 E1, UC-01 E1로 취소된 예약"을 읽어 환불 대기를 등록한다고 쓴다.
- **문제**
  - UC-01 E1.3은 취소하는 쪽이 없어 5-14의 읽기 대상이 영원히 생기지 않는다. 이용자는 예약이 취소됐다는 알림도 못 받는다(A16 대안·예외 흐름 실현 누락, 가이드 8.2 "대안·예외 흐름").
  - E2는 QA-01 측정 기준(누락 판정)의 입력 기록이 설계에 없다.
- **권장**
  - E1.3: UC-03 A2와 같은 방식으로 한다. ProcessReturn → TransactionDAC에 예약 취소를 한 트랜잭션으로 묶는 operation(예: `recordAbnormalTag`가 [예약 정보] 취소와 취소한 예약 목록 `CancelledReservations`을 반환, 또는 별도 `cancelReservationOfBike(bikeId)`)을 두고, 5-9 E1.2에 `opt 예약됨` + `sendNotification(이용자, "예약 취소·환불 예정", reservationId)` + PushGW → 푸시 서버 message를 넣는다. [취소 기록] 환불 대기는 5-14의 등록 노드가 만드는 현재 방식 그대로 둔다(5-12 노트와 같다).
  - E2: `releaseReturn(rentalId, version, reason)`으로 하고 설명에 "[대여 정보]에 잠금 실패(시각, 거치대) 기록"을 넣는다. 5-9 E2 분기 노트에도 쓴다.
  - 숨김 대응표(L38 근처)와 Component List ProcessReturn 책임 문장("A1·A2·E1~E5")도 같이 갱신한다.

### Major ② 알림 중복 제거 단위가 키 하나라, 같은 대여 ID가 3종 알림의 키로 겹침

- **현재**
  - INotification L96: "같은 알림 키는 한 번만 발송한다"(PushGW "알림 키로 중복을 거른다"). 즉 중복 제거 단위가 키 하나다.
  - 키 값(puml):
    - 이용자 "반납 확정": `rentalId`(uc01_return L84)
    - 이용자 "결제 실패": `rentalId`(uc05_settle L172)
    - 관제 "반납 확인 필요": `rentalId`(uc01_return L119, qa02 L104)
    - 관제 "이상 태그": `bikeId`(uc01_return L57)
  - 4장도 L595("대여 ID를 알림 키")·L986과 같다.
- **문제**
  - 이용 요금 결제가 실패한 대여는 반드시 반납 확정 알림이 먼저 나간다(키 = 같은 대여 ID). 그러면 결제 실패 알림 요청은 이미 쓰인 키로 걸러질 수 있다. UC-04 A3·QA-03이 요구하는 정상 경로의 알림이 중복 제거에 막힌다.
  - 5-16 #38~40의 "재확인 불일치 → 반납 확인 필요"도 앞선 반납 확정 알림과 키가 같다.
  - `bikeId` 키는 같은 자전거의 두 번째 이상 태그 알림을 막는다.
- **권장**
  - L96에서 중복 제거 단위를 "(알림 유형, 알림 키)"로 정의한다. 알림 키 값은 4장 그대로 대여 ID를 쓰되 유형과 함께 본다. 4장 L595·L986의 문장은 "대여 ID를 알림 키"와 충돌하지 않으므로 4장 수정은 필요 없다.
  - `bikeId` 키는 이상 태그 [확인 필요 목록] 항목 ID(또는 거치대 ID + 인식 시각)로 바꾼다. 5-9 #18 인자도 같이 바꾼다.
  - 장비 감시의 "알림키(고장: 장치 ID·판정 시각…)"는 이미 유형별로 달라 영향이 없다.

### Major ③ 4장 QA-01의 노드별 대역·요청 상한(합계 ÷ 동작 노드 수, 재분배)이 5장에 없음

- **현재**
  - 4장 L105: "파손 판정은 촬영 요청을, 장비 상태 조회는 조회 요청을 노드별 초당 상한(합계 상한 ÷ 지금 동작 중인 그 처리의 노드 수)으로 묶는다. 노드가 멈추거나 늘어나면 상한을 다시 나누어 합계를 유지한다(QA-03의 노드별 결제 요청 상한과 같은 방식)."
  - 5장 L132 CameraGW: "영상 수신 대역 합계 500Mbps 상한(QA-01)". L175 StatusQueryGW: "상태 조회 대역 합계 300Mbps 상한". L334: "500·300Mbps는 장치망 수신 회선 1Gbps 안의 몫".
  - 노드별 상한 값, 합계 유지 방법, 노드 증감 시 재분배가 5장에 없다. 같은 4장 결정인 PaymentGW는 L121·L135에 "노드당 초당 50건(6대 합계 300건)"이 있다.
- **문제**
  - 각 노드의 GW는 서로 모르는 6대, 3대에서 도는 컴포넌트다. 합계 상한을 어떻게 지키는지 설계가 없으면 이 두 상한은 구현 불가한 선언이다.
  - 상한이 깨지면 장치망 1Gbps 중 반납 메시지 몫 약 200Mbps가 위험하다(QA-01 직접 영향, 4장 L274).
  - A15 "4장 결정이 View에 실제로 그려졌는가" 위반이다.
- **권장**
  - CameraGW 책임 칸: 촬영 요청 노드당 초당 상한 = 합계(약 125건) ÷ 동작 노드 수(6대면 약 21건), 노드 증감 시 재분배.
  - StatusQueryGW 책임 칸: 조회 요청 노드당 상한 = 합계(약 3.75만 건) ÷ 동작 노드 수(3대면 약 1.25만 건).
  - 후속 처리·장비 감시 Multiplicity 문단에 한 줄씩 넣는다(PaymentGW 문장과 같은 형식).
  - "동작 중인 노드 수"를 어떻게 아는지(예: 구간 lease·DB 감시 정보)는 4장에도 답이 없다. 5장에서 정하거나 "가정값"으로 밝힌다(팀 협의 7-1).

### Major ④ SettleFees 한 컴포넌트에 책임이 과하고, ProcessReturn의 요구 인터페이스가 7개

- **현재**
  - L130 SettleFees 책임 칸이 한 컴포넌트에 다음을 모두 둔다.
    - 등록 lease 갱신
    - 정산 대상·환불 대기 등록
    - 매시간 대사
    - 제한 표시 주기 대사
    - 대상 가져가기와 요금 계산
    - 결제·환불 위임
    - `applySettlementResult` 한 트랜잭션 제어
    - 제한 표시 걸기·풀기 순서
    - 결제 실패 알림 + 재요청
    - [확인 필요 목록] 기록
  - 그림 5-4의 SettleFees 요구 인터페이스는 5개다(IFeePayment, IRentalRestriction, ISettlementSource, ISettlementRecord, INotification).
  - ProcessReturn은 그림 5-2에서 7개를 요구한다(IInspectionJob, ILock, ILockStatus, IDisplay, IReturnRecord, INotification, IDeviceFault).
  - 5장은 MonitorEquipment에는 "함께 바뀌는 탐지 규칙이라 하나로 묶었다(CCP)"는 근거가 있다(L164). SettleFees에는 그런 근거 문장이 없다.
- **문제**
  - 가이드 8.2·[Final p36] 컴포넌트 설계 평가는 "너무 크면 낮은 응집·강한 결합, 기능 하나·변경 요인 하나, 강한 outgoing은 독립성 약화"를 본다.
  - SettleFees는 변경 요인이 최소 3개다.
    - (a) 요금·결제 처리: 1분 주기, 전 노드
    - (b) 등록·대사: lease 가진 1대만, 등록 1분·매시간
    - (c) 대여 제한 표시 관리: 거는 순서·해제 순서·대사
  - 배점이 Structure 15점(5장 35% 중 최대)이라 평가자가 가장 잡기 쉬운 항목이다.
- **권장**(선택지는 7절 협의 참고)
  - (a) 등록·대사(`renewRegistrationLease`, `registerSettlements`, `registerRefunds`, `reconcile*`, `readRestrictionFlags` 사용)를 별도 BL 컴포넌트(예: `ReconcileSettlements`)로 분리한다. 실행 주체(등록 lease 보유 1대)와 주기가 달라 CCP로도 설명된다. 영향 범위는 그림 5-3·5-4, Component List, 5-14, 5-17 «artifact», Spec의 Deployed BL(후속 처리 4 → 5), 숨김 대응표다.
  - (b) 분리하지 않으면 L118 "설계 기법"에 MonitorEquipment와 같은 CCP·응집 근거 문장을 넣는다.
  - ProcessReturn의 fan-out 7은 문제를 키우지 않는다(장치 3종·DB 2종·큐·알림이 UC-01 흐름 자체). 다만 설계 기법 문단에 "GW·DAC는 위임이라 fan-out이 곧 응집 저하는 아니다" 정도의 근거를 한 줄 둔다.

## 6. Minor

| # | 위치 | 문제 | 고칠 방법 |
| --- | --- | --- | --- |
| m1 | 그림 5-13 `behavior_uc03_monitor.puml` L123 (PNG의 #50 노트) | "이번 주기 완료(**단계 5**)". 3장 UC-03은 단계 1~4(12-14 결정) | "(단계 4)"로 고치고 PNG를 다시 만든다 |
| m2 | md L143 IPaymentRecord `applyCancelResult` | "UC-05 **A4 단계 4**". 3장 UC-05 A4는 단계 3이 "[취소 기록] 취소 완료·원 [결제 기록] 취소됨 표시", 단계 4는 푸시 접수 응답 | "A4 단계 3"으로 고친다 |
| m3 | md L207 QueryStation 책임 | "UC-11 재배치 추천 목록 조회, UC-11 대여소 현황 관제"로 UC-11이 두 번 나온다. 재배치 추천 목록은 UC-10(3장 부록 "UC-10 재배치 대상 대여소 추천"). 7절 12-10도 "UC-06·10·11·13·14" | 앞의 UC-11을 UC-10으로 고친다 |
| m4 | 숨김 대응표 L35~49 | 5장 신규인데 대응표에 없는 이름: QueryFrontController, IQueryRequest, IStationQuery, IStationView, IPaymentHistory, IEquipmentView. IReservation은 표가 아니라 L5 문단에만 있다. 4장 `IReplicaQuery`가 조회 노드에서 `IStationView`로 나뉜 것과 `ReturnImageDAC`·`TransactionReplicaDAC`도 표에 없다(`IReplicaQuery`는 ISettlementSource로만 설명됨, L40). 4장과 이름이 다르거나 5장에서 처음 나오는 것은 대응표에 설명이 있어야 한다 | L47에 QueryFrontController를, L40·L48 근처에 조회 노드 인터페이스 5개와 IReservation을 한 줄씩 추가한다. docx에는 안 나가므로 근거 확인용이다 |
| m5 | 숨김 주석 L26·L28·L30 | 본문과 모순되는 옛 이름: L26 "잠금 장치GW", "상태조회GW·판정작업전달GW", "거래DAC·정산DAC·장비상태DAC·반납영상DAC·거래복제본DAC"(본문은 LockGW, StatusQueryGW, InspectionQueueGW, TransactionDAC, SettlementDAC, TransactionReplicaDAC), L28 "I태그인식통보, I대여처리요청"(본문 ITagNotice, IRentalRequest). L30은 ITransactionRecord 분리 목록에서 IPendingInspection을, EquipmentStatusDAC 분리에서 ICheckAssignment·IAbnormalDevice를 빠뜨림 | 주석 세 곳을 현행 영문 이름으로 갱신하거나 삭제한다. L33~51 대응표가 이미 같은 내용을 담았다 |
| m6 | 가이드 7절 "5장 컴포넌트 명명"(12-10~11) vs 본문 | 7절 문구는 FrontController → "FC" 축약(ReturnFC·RentalFC·InspectionFC). 5장 본문·그림은 전부 `ReturnFrontController`처럼 풀어 쓴다(12-14 이전 리뷰 m3에서 "InspectionFC"를 풀어 쓰기로 바꿈) | 본문은 맞다. 가이드 7절을 "FrontController는 풀어 쓰고 Gateway만 GW"로 정정한다. 가이드 수정은 사용자가 결정한다 |
| m7 | 그림 5-14 캡션 아래 | 5-14 캡션 바로 아래에 `범례:`가 없다. 범례가 5-15 아래에 한 번만 있다("그림 5-9와 같다. …호출자"). 가이드 3.5 "모든 그림에 범례" (M13) | 5-14 아래에 "범례: 그림 5-9와 같다." 한 줄을 넣고, 5-15 아래는 "호출자" 설명만 남긴다 |
| m8 | Behavior lifeline ":후속작업큐" (5-9·5-10·5-11) vs 그림 5-17 «artifact» "InspectionQueue (main·requeue)", 본문 "일반 큐·재투입 큐" | 같은 큐 이름이 한글 lifeline, 영문 artifact, "main"/"일반"으로 갈린다. 숨김 L46은 "InspectionQueue (main·requeue)"만 설명 | lifeline을 `:InspectionQueue`로, "main"과 "일반"을 한 가지로 통일한다 |
| m9 | self message·인자 표기 | ① self message가 서술 문장이다(5-10 `DM -> DM : 타이어 펑크…판정`, 5-13 `JD -> JD : 메모리의 직전 상태…`, 5-14 `ST -> ST : 이용 요금 계산(…)`). 가이드 8.2 "self message는 private operation". ② 5-13 #34 `notifyStatus 또는 notifyTimeout`은 인자가 없다. ③ 5-14 ref의 `pay(requestId, rentalId, …)`는 op 인자명 `targetId`, `queryTransaction(cancelTxId)`는 op 인자명 `txNo`, `claimIncompleteJobs(now, maxCount = 175)`는 op 형식이 아니다 | ① `judgeDamage(image)`, `calculateFee(rental, policyVersion)`, `judge(deviceId, status)`처럼 operation 형태로 바꾼다. ② 인자를 넣는다(`notifyStatus(deviceId, status, respondedAt)`). ③ 인자 이름을 op와 맞춘다(`targetId = rentalId`로 쓰거나 `pay(…, targetId, …)`) |
| m10 | 그림 5-9 외부 message 누락 | 3장 UC-01의 다음 외부 message가 GW에서 끝난다. E1.1 표시(#9~10), E2 재거치 안내(#41), E3 확인 중 표시(#53), E1.2·E3의 앱 푸시 발송 요청(#18, #54)은 KioskGW → 키오스크, PushGW → 앱 푸시 서버 message가 없다. 정상 경로(#29~30, #35~37)와 불일치. 가이드 8.2 "노드 밖과 주고받는 message … 본문이 말하는 메시지가 그림에 모두 있다" | 각 분기에 `표시 요청(거치대 ID, …)`·`알림 발송 요청(…)` 한 줄씩 추가하거나, 범례에 "같은 GW 호출은 장치 쪽 message를 처음 한 번만 그렸다"를 쓴다 |
| m11 | 노트로만 있는 동작 | 5-9·5-12 "명령 직전 lease가 2초 이상 남았는지 확인(QA-02)"에서 2초 미만이면 "lease를 연장한 뒤에만 보낸다"(4장 L410)는 `opt`·message가 없다. 5-16 노트의 `markRentalNeedsCheck`도 message가 아니다. 5-9·5-10의 E4·E5 재요청도 노트뿐 | 2초 미만 `opt`(extendLease → 확인)를 5-9·5-12 한 곳씩에 그리거나, 해당 노트에 "아래 E3의 extendLease와 같음"을 쓴다 |
| m12 | 그림 5-14 | ① 등록 lease 갱신: 본문(L130·L172)은 "3초마다 노드 안 스케줄러가 부른다(1분 Timer와 별개)"인데 그림은 #2 `renewRegistrationLease`가 1분 주기 실행 맨 앞에 한 번만 있다. 5-13은 3초 `loop`를 따로 그렸다. ② `제한 사유가 새로 생김` / `풀릴 수 있음` alt가 두 operand뿐이라, 제한과 무관한 가장 흔한 승인 건(정산 완료)이 어느 operand에도 안 걸린다 | ① 5-13처럼 3초 `loop` 한 줄을 추가한다. ② `else 제한 변화 없음(커밋됨)` operand를 추가한다 |
| m13 | QA-02 수치 (4장 L395~398) | 5장 RecoverInterrupted·5-16에 다음이 없다: 정리용 연결 합계 30(반납·대여 계정당 15), 스캔 1회 최대 500행(`takeOverExpired(…, maxCount)`의 값), 노드당 동시 상태 조회 500, 상태 조회 응답 시간 초과 1초 뒤 "1회 재시도하고 그래도 없으면 확인 필요". 5-16 #16~28은 재시도 없이 바로 "응답 없음" | RecoverInterrupted 책임에 한 줄로 수치를 넣고 5-16 #16에 `opt 응답 없음 → 1회 재시도`를 넣는다. 정리 약 15초 계산에 들어가는 값이다 |
| m14 | 연결 상한의 적용 단위 (L75, L79, L97, L121, L334, 그림 5-2·5-4 `{3, 연결 반납 70·대여 80}`, `{6, 연결 상한 판정 20·정산 5}`) | 4장은 "DBMS의 계정별 연결 한도로 걸어, 처리가 어느 노드에서 실행되든 같게 적용"(L109)이고 합계는 "판정 20, 정산 5, 장비 상태 조회 10"이다. 5장 그림은 컴포넌트 `{n, 상한}`이라 노드마다 70·80·20이 있는 것처럼 읽힌다(3대면 210·240, 6대면 120). L79의 "노드 안에서는 동시 처리 약 360건"과 L334의 "C6 동시 연결 약 400"도 기준이 노드당인지 합계인지 안 적었다(4장 L184의 360은 그룹 합계) | "상한은 DB 계정(role)에 건 합계이며 노드 합산이다"를 L75·L97에 한 줄 쓰고, 그림 라벨은 "계정 합계"로 바꾼다. 360·400에는 "3대 합계, 1대 장애 시 남은 노드가 나눠 받음"을 적는다 |
| m15 | UC-04 실현 구조 (5-15, L131, L284) | PayFee는 대여 ID가 있는 결제 결과를 커밋하지 않고, [미결제 요금] 등록·결제 실패 알림·제한 표시는 호출자 SettleFees가 한다. 그림 5-15 lifeline 이름이 "호출자(SettleFees)"다. 3장 UC-04는 Included UC로서 UC-05를 몰라야 하고(3.3 "Included UC는 Including UC를 언급하지 않는다"), UC-04 A3·조건2는 UC-04 단독으로도 성립해야 한다. 지금은 UC-05 밖의 호출자(UC-15 등)가 같은 일을 직접 해야 한다 | 4장이 정한 한 트랜잭션 구조는 유지한다. 5-15 lifeline을 "호출자"로만 두고 SettleFees 언급은 노트로 옮긴다. PayFee 책임에 "대여 ID가 있는 결제는 호출자가 결과 반영" 규칙을 계약으로 적는다(UC-15를 그릴 때 같은 계약을 쓴다). 협의 3 |
| m16 | 그림 5-17·L367·그림 5-17 선 | ① L367 "Deployed BL Components는 … 그림 5-17의 «artifact»와 같다(대여·반납 4개, 후속 처리 4개, 장비 감시 1개, 조회 1개)"인데 그림에는 BL 10개 외에 브로커의 «artifact» InspectionQueue가 있다(범례에 "큐 정의"로 밝힘). 결정(8.2)은 큐 정의를 Spec에 "없음"으로 두고 Description에 적는 것이라 문구가 어긋난다. ② 중앙 하단 C12·C13·C14·C11b 선 글이 밀집해 라벨이 선과 가까이 걸린다. 선 넘기(arc)는 적용됨. 축소본 판단이라 px 확인은 못 함 | ① L367을 "…«artifact»와 같다(BL 10개 + 큐 정의 1개는 BL이 아님)"로 고친다. ② 라벨을 선 중간으로 옮겨 다시 렌더링한다 |
| m17 | Component List 셀 길이 (L98 IRentalRecord, L142 ISettlementRecord) | 한 셀이 수천 자(ISettlementRecord 하나가 약 3천 자)다. 가이드 6절 "5장 Component List 표가 지나치게 길어짐" 사례와 같다. docx 쪽수 압박 위험 | 트랜잭션 계약·대사 규칙 설명은 이미 5-14 노트에 있다. 셀에는 operation 줄과 한 문장 설명만 남기고 나머지는 노트로 옮기거나 SettleFees 책임 칸으로 모은다 |
| m18 | md L79·L334 문구 | "리더기 상시 연결 약 17만 개 … 2대가 멈추면 약 50만 개"는 5장이 새로 계산한 값이다. 50만 ÷ 3 = 16.7만, ÷ 2 = 25만, ÷ 1 = 50만으로 맞다. 다만 `ReturnFrontController` Port는 `[1]`(LB 가상 IP)이고 컴포넌트 `{3, 노드당 리더기 연결 약 17만}`이 같은 그림에 있어, Port `[n]`이 연결 수와 다르다는 설명이 숨김 56행에만 있다 | 본문 L79 한 문장에 "Port `[1]`은 LB 가상 IP 기준, 실제 TCP 연결은 노드당 약 17만"을 넣는다 |

## 7. 팀 협의가 필요한 사항

| # | 쟁점 | 선택지 | 권장안과 근거 |
| --- | --- | --- | --- |
| T1 (Major ④) | SettleFees 책임 분리 | (a) 등록·대사를 `ReconcileSettlements` BL로 분리 / (b) 유지 + CCP 근거 문장 | (a). 변경 요인·실행 주체(lease 보유 1대)·주기가 다르다. 단, 그림 5개·표 3개 수정이 따른다. 시간이 부족하면 (b)로 가고 근거 문장에 "등록 노드만 실행하는 부분은 `SettlementDAC` operation으로 분리돼 있어 변경이 SettleFees 내부에 머문다"를 쓴다 |
| T2 (Major ③) | "동작 중인 노드 수"를 GW가 아는 방법 | (a) 노드 수는 설정값이고 증감 시 운영 절차로 재분배 / (b) 구간 lease·DB 감시 정보로 자동 계산 | (a). 4장 QA-03 PaymentGW 방식과 같은 수준이다. 5장에서 "가정값"과 "운영 절차"로 밝히고 부하 시험 항목으로 둔다 |
| T3 (m15) | UC-04 결과 반영 계약 | (a) 지금 구조 유지(호출자가 반영) + 계약 문구 / (b) PayFee가 모든 결과를 반영하고 대여 제한은 SettleFees가 읽기 | (a). 4장이 "한 트랜잭션"을 정했고 5장 앞 리뷰(P1·P2)에서 (b)를 이미 선택했다. 새 근거 없이 되돌리지 않는다 |
| T4 | docx 반영 | 4·5장 확정 뒤 재구성 시 가이드 6절의 열 너비·Component List 쪽수 점검 | 이전 리뷰 6절 M-7과 동일(남은 작업). 이번에 새로 판정한 것 없음 |

## 8. 체크리스트와 확인 결과

### 이전 지적 반영 상태 (회귀 확인만, 다시 올리지 않음)

앞선 리뷰 5~7절 항목이 현재 md·그림에 남아 있는지만 확인했다. 회귀는 없다.

| 항목 | 확인한 곳 | 판정 |
| --- | --- | --- |
| 연결 상한 판정 20·정산 5 | L75, L97, L121, 그림 5-4 `{6, 연결 상한 판정 20·정산 5}` | ✅ |
| 등록 세대 `leaseEpoch` | L142, 5-14 #6·#9·#12·#19 | ✅ |
| 정리 3초 뒤 재확인 | L90, 5-16 #34~41 | ✅ |
| 영상 저장 실패 → 판정 불가 | L128, 5-10 #11~12 | ✅ |
| 키오스크 재표시 시 현재 상태 확인 | L128·L138, 5-10 #5 | ✅ |
| C11b 방향 (후속 처리 노드 → 브로커) | L325, 5-17 C11b, 그림 5-4 | ✅ |
| 범례 기호 중심, 서술 문단 유지 | 5-2, 5-6, 5-9, 5-17 | ✅ |
| 5-17 선 넘기(arc) | 5-17 PNG | ✅ |

### 가이드 기준 체크

- [x] 4~5장 8.3 "4장 이름 그대로": 영문 컴포넌트 이름 일치. 이름이 달라지는 것은 숨김 대응표에 있으나 조회 노드 6개는 없음(m4).
- [x] 범위: 5장의 모든 컴포넌트가 UC-01~05·QA-01~05에 쓰인다. 반대로 UC-01~05 단계가 쓰는 데이터 접근이 모두 있는 것은 아니다(UC-01 E1.3·E2, Major ①).
- [x] 네 곳 대조: 구조·표·Sequence·Deployment 일치(3절 ①②③).
- [x] "○○ 노드와 같음": 가리키는 곳에 설명 있음.
- [x] Comm. Path ↔ Port: 일치(3절 ③).
- [x] message ↔ operation 자동 대조: 불일치 0건(sendNotification 키 의미 제외).
- [x] Deployment 그림 선: 화면 확인 범위에서 상자 관통 없음(m16 ②).
- [x] 그림 번호: 5-1~5-17 연속, 본문·puml 참조 유효. 단 3장 단계 번호 낡은 곳 2건(m1·m2).
- [x] 설계 기법 이름: 사용된 Tactic은 모두 목록 안(Increase competence set, Limit Event Response, Time stamp, Reconfiguration, Retry, Passive Redundancy, Maintain Multiple Copies of Data, Manage Sampling Rate, Introduce Concurrency, Removal from service, Ping/Echo, Interlock, Rollback, Exception detection/handling).
- [x] 멘토 M12·M13: 색은 최소(PNG 흑백)이고, 범례는 5-14만 빠졌다(m7).
- [ ] docx 점검(가이드 6절): 미검토(❓).
- [ ] 쪽수 측정(LibreOffice·Word): 미측정(❓).

### 신규 지적 개수

| 등급 | 개수 |
| --- | --- |
| Critical | 0 |
| Major | 4 (①~④) |
| Minor | 18 (m1~m18) |
| 팀 협의 | 4 (T1~T4) |
