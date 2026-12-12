# QA-03 5장 아키텍처·구조 리뷰

- 대상: `report/05-Architectural_Design_Description/architectural_design_description.md`의 QA-03 반영(첫머리 결정 대응표, 후속 처리 노드 Structure View/Component List, UC-04·UC-05 Sequence, Deployment View/Specification)
- 대조 자료: 3장 QA-03 Scenario, 4장 QA-03 Design Decision, `guides/review_guide.md` 3.0.2·3.5·8.2·8.3절
- 위치 참고: 5장은 별도 `Design Decision for QA-03` Goal/Approach/Decision을 반복하지 않고, 첫머리 표에서 QA-03 DA #1을 선택된 설계로 매핑한 뒤 그 구조와 동작을 기술한다. 아래는 그 구현 설명의 아키텍처 리뷰다.
- 종합 판정: **결제 정합성 아키텍처는 전반적으로 타당하다.** write-ahead 결제 기록, 거래 고유번호의 재사용, 결과 조회 전용 복구, 부분 고유 제약, DB 간 겹쳐 읽기·고유키·대사, 작업 lease가 정합성 위험을 잘 나눈다. 다만 지연을 흡수한다는 핵심인 비동기 I/O가 4장 결정에는 있으나 5장 컴포넌트/실행 환경 설명에 명시되지 않는다. 또한 UC-05의 환불 확인 시퀀스(A5)는 실제 조회·결과 반영 동작이 빠져 있다.

## 주요 지적

### [Major] 4장의 비동기 결제 대기 전술이 5장의 컴포넌트/실행 환경에서 확인되지 않는다

- **근거:** 4장 QA-03은 승인 결과 대기를 비동기 I/O로 처리해 시간 초과가 작업자를 붙잡지 않는다고 명시한다(4장 573행). 5장 Component List의 `PaymentGW`는 HTTPS·10초 timeout·노드당 초당 50건 상한만 적고, 후속 처리 노드 실행 환경은 JRE 17만 적는다(5장 132행, 291행). UC-04 Sequence는 `PayFee → PaymentGW → PG`를 동기 요청·응답 화살표로 그리며, 비동기 완료·별도 I/O executor·동시 대기 상한은 표현하지 않는다.
- **영향:** 문서상으로는 외부 PG가 최대 10초 응답하지 않을 때 작업자 스레드가 점유되는지 알 수 없다. 동기 대기라면 4장에서 전술을 채택한 근거(지연 요청이 처리량을 낮추지 않음)가 5장 구조에서 보장되지 않고, 초당 100건의 정산 유입과 노드당 50건 상한에서 대기 누적·작업자 고갈 가능성을 판단할 수 없다.
- **권고:** 5장에 `PaymentGW`의 비동기 요청/완료 처리 방식(예: non-blocking HTTP client, timeout 완료를 PayFee에 반환), 노드별 in-flight 상한과 초과 시 대기/재시도 규칙, 결과 조회도 같은 방식을 쓰는지 명시한다. Sequence는 비동기 메시지/완료 콜백 또는 노트를 사용해 작업 스레드가 대기하지 않는다는 점을 드러낸다. 사용 라이브러리 이름까지 확정하지 않더라도 동시성 모델과 bounded concurrency는 적어야 한다.

### [Moderate] UC-05 A5 취소 확인 시퀀스가 기능 경로를 생략한다

- **근거:** 그림 5-12는 `checkRefund(cancelId)` 호출 뒤 “같은 취소 거래 ID로 queryTransaction만 한다”는 노트와 CancelResult 반환만 그린다. `PaymentGW.queryTransaction` 호출, 결과 분기(완료/실패/무응답), `SettlementDAC.applyCancelResult`와 E1 24시간 수기 확인 전환은 표시되지 않는다. 반면 UC-05 표제는 A1~A5, E1~E4를 모두 표현한다고 한다.
- **영향:** 환불의 중복 방지 핵심(새 ID로 재취소하지 않음)과 5장 Component List의 `checkRefund` 책임을 실제 컴포넌트 경로와 대조할 수 없다. Sequence와 명세 사이의 행동 추적성이 끊긴다.
- **권고:** A5에 `PayFee → PaymentGW.queryTransaction(cancelTxId) → PG`와 응답 분기를 그리고, 완료/실패/무응답마다 기존 취소 ID 유지, `applyCancelResult`, 다음 주기 재조회 또는 24시간 이후 수기 확인 상태 전환을 표시한다. 5장 140행의 `applyCancelResult`와 Component List operation이 그림에 대응되게 한다.

## 구조적으로 타당한 부분

- **결제 승인과 외부 부작용의 순서:** `PayFee`가 승인 호출 전에 `SettlementDAC.createPayment`로 “승인 요청”을 영구 기록하고 그 ID를 거래 고유번호로 쓴다. 외부 승인 결과가 불명인 경우 새 승인을 보내지 않고 기존 번호로 결과 조회만 한다. 노드 중단 뒤에도 동일한 결제 상태를 재구성할 수 있어 이중 청구를 줄이는 올바른 경계다.
- **결제/정산 책임 분리:** `SettleFees`는 대상 등록·가져가기·요금 계산과 정산 상태를 관리하고, `PayFee`는 승인·결과조회·취소·환불 외부 프로토콜을 맡으며, `PaymentGW`가 PG 경계를 감싼다. `SettlementDAC`이 결제 기록/취소 기록/빌링키/정산 lease를 소유해 외부 PG와 업무 로직을 분리한다.
- **복수 노드 인수:** 6개 후속 처리 노드가 정산 대상을 DB lease와 버전으로 나누어 가져간다. 노드가 중단되면 lease 만료 뒤 다른 노드가 재취득하고, “승인 요청” 상태는 결과 조회로 잇는다. 작업자별 50/s 제한으로 정산 최대 합계 300/s를 PG 예산 안에 둔다는 구조는 설명과 배포 대수에 일치한다.
- **DB 사이 정합성:** 반납의 “정산 대기”는 거래 DB, 등록된 정산/결제 상태는 정산 DB에 두어 분산 트랜잭션을 피한다. 복제본에서 10분 겹쳐 읽고 대여 ID 고유 키로 중복 등록을 막으며, 매시간 대사로 누락을 복구한다. 이 구조는 eventual reconciliation을 전제로 명확하다.
- **UC 표현:** UC-05가 UC-04 결제를 `ref`로 분리하고, 결제 실패·결과 불명·취소 요청 등 대부분의 경로를 구조화했다. 주요 처리 컴포넌트와 Interface operation이 Component List에 정의되어 있다.

## 추가 보완 권고

1. QA-03 노드 장애 인계는 UC-05 시퀀스 마지막 노트에서만 요약된다. 4장에는 승인 요청 후 작업자 중단 Behavior View가 있으므로, 5장에도 이를 참조하거나 짧은 `PayFee/SettleFees` 장애 인수 시퀀스로 `승인 요청 커밋 → PG 승인 → 노드 중단 → lease 만료 → 다른 노드 claim → 같은 txNo 조회`를 보여 주면 핵심 QA의 realization이 더 명확하다.
2. 대사로 누락을 고친다는 구조를 운영 가능하게 하려면 대사 실행 결과와 재등록 성공/실패의 감사 로그·경보가 어디에 남는지 Component Responsibility나 Deployment/운영 설명에 한 줄로 지정한다. 4장의 정합성 설계에는 이미 대사 기준이 있으므로, 이 부분은 새로운 서비스 추가보다 기존 흐름의 관측 가능성 명세에 해당한다.
3. 후속 처리 노드의 50 req/s 제한이 승인, 결과 조회, 취소 요청을 합한 per-node 제한인지, 각 요청 종류별 제한인지 문구와 C9 경로 설명을 통일한다. 4장에서는 예약 수수료·미결제 재결제와 합쳐 PG의 500/s 예산을 나눈다.

## 최종 판정

선택된 구조의 정합성 패턴과 데이터 경계는 아키텍처상 무리가 없다. **반드시 보완할 사항은 비동기 I/O 전술을 5장의 실행 구조에서 확인 가능하게 만드는 것**이다. 환불 확인 A5의 누락된 실제 메시지 흐름과 작업자 장애 인계 시퀀스도 보완하면 3장 QA·4장 결정·5장 구조와 Behavior 사이의 추적성이 좋아진다.
