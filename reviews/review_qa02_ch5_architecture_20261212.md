# QA-02 5장 아키텍처·구조 리뷰

- 대상: `report/05-Architectural_Design_Description/architectural_design_description.md`의 QA-02 반영 (요약표 9행, 대여·반납 Structure View/Component List, QA-02 장애 인수 Sequence, Deployment View/Specification)
- 대조: 3장 `architectural_driver.md` QA-02 Scenario, 4장 `architectural_design_decision.md` QA-02 Goal·DA #1·공통 DB 복제/Fencing 설명, `guides/review_guide.md` 3.0.2·3.5·3.6·8.2·8.3절
- 종합 판정: **선택한 DA #1의 구조는 아키텍처상 합리적이고 5장에 핵심 요소가 대부분 일관되게 반영됐다.** 특히 3개 처리 노드의 active-active 처리, DB에 둔 상태/lease, 조건부 takeover, 버전 fencing이 일관된 인수 구조를 이룬다. 다만 장애 시퀀스 범위가 QA-02가 다루는 모든 단일 장애 유형보다 좁고, 노드 중단 동작의 시간 조건 및 재전송 경로를 그림에서 더 완결적으로 보여 줄 필요가 있다.

## 주요 지적

### [Major] QA-02의 세 가지 장애 경로 중 애플리케이션 노드만 Behavior View로 구체화되어 있다

- **근거:** 4장 Goal과 시간표는 대여·반납 노드, 거래 DB 원본, 요청 입구 Load Balancer 중 하나의 중단을 포함한다. 5장 QA-02 Behavior 그림 5-14와 `behavior_qa02_failover.puml`은 “반납 처리 중 대여·반납 노드 1 중단”만 보여 준다. DB 원본 장애의 동기 대기 승격·epoch 갱신·DAC 재연결·처리 중 요청 복구, LB Active 장애의 Standby 가상 IP 인계 및 리더기 재연결·재전송 경로는 Deployment Model/Component 설명에는 있지만 Behavior 흐름으로 연결되어 있지 않다.
- **영향:** QA-02의 가장 복잡한 경로인 DB 장애(4장 약 25초)가 어떻게 RPO 0, 새 원본 재연결, 처리 중 요청 정리를 함께 만족하는지 5장 산출물만으로 추적하기 어렵다. LB 장애도 리더기 상시 TCP 연결이 끊기고 재전송되는 외부 경로가 핵심인데, 그 경로는 별도 그림에서 검증되지 않는다.
- **권고:** 5-14가 대표 시나리오임을 명시하고 본문에서 4장 DB/LB 장애 절로 연결하거나, DB 원본 승격 시퀀스를 추가한다. 최소한 DB 원본 장애 흐름에는 “원본 쓰기 차단/lease 만료 → quorum 승격 → 새 epoch → TransactionDAC 재연결 → 처리 행 lease 기준 정리”가 나타나야 한다. LB 장애는 짧은 별도 그림 또는 5-14의 alt fragment로 Standby VIP 인계와 태그 통보 재전송을 보여 준다.

### [Moderate] 5-14의 노드 중단 경계와 요청 인수 시점을 도식에서 더 분명히 해야 한다

- **근거:** 시퀀스는 태그 수신·처리 행 생성·잠금 명령 직후 각 컴포넌트를 `destroy`하고, 이후 Load Balancer가 3회 health check 후 노드를 제외한다. 4장 설명은 1초 health check 3회(약 3초), 처리 행 lease 최대 10초, 2초 주기 scan으로 인수한다고 한다. 그림은 lease 만료 후 scan을 주석으로 표시하지만, 노드 crash와 LB 탐지가 병행됨, 재전송 통보는 처리 행을 조회해 기존 작업 대기, 실제 takeover는 DB 시각 기준 lease 만료 뒤만 허용된다는 시간 순서가 한눈에 드러나지 않는다.
- **영향:** 그림만 보면 LB가 경로에서 노드를 제외한 직후 RecoverInterrupted가 작업을 가져갈 수 있는 것으로 읽힐 수 있고, 30초 예산 중 탐지·새 요청 복구·진행 중 작업 복구의 측정 경계가 불명확해진다.
- **권고:** 타임라인 또는 노트에 `노드 crash 시각 t0`, `LB 제외 ≤3초`, `lease 만료 ≤10초(DB 시각)`, `다음 스캔 ≤2초`, `잠금 상태 확인 및 조건부 확정/취소/확인 필요`를 분리해 표시한다. LB의 health check는 서비스 경로 전환이고 lease는 처리 소유권 전환임을 라벨로 구별한다.

## 구조적 타당성 확인

- **배치/복제:** 5장 초반 매핑표는 QA-02 DA #1에 대여·반납 노드 3대, Active-Standby LB [2], 원본+동기 대기 DB를 연결한다. Deployment Specification도 대여·반납 3대가 모두 처리하고 1대 장애 뒤 남은 2대가 처리하며, 원본은 동기 대기 2대에 커밋 로그를 기록한다. 4장 결정과 맞는다.
- **책임 분리:** ReturnFC가 태그 통보를 받고 ProcessReturn이 업무 흐름을 수행하며, RecoverInterrupted가 만료 처리 행을 인수하고 LockGW를 통해 장치 상태를 조회한다. TransactionDAC/ITakeover로 조건부 소유자·버전 변경을 수행한다. 장애 정리와 정상 처리 책임이 별도 컴포넌트로 나뉘어 관심사 측면에서 타당하다.
- **공유 상태와 중복 방지:** 노드 메모리에 처리 상태를 두지 않고 거래 DB 처리 행의 lease/버전을 단일 소유권으로 삼는다. 시퀀스에서 새 태그 통보가 기존 “처리 중” 행을 찾아 중복 처리를 시작하지 않고, RecoverInterrupted의 조건부 takeover 뒤 늦은 버전 확정을 거부하는 점이 일관된다.
- **DB 복구 경로:** Structure View의 TransactionDAC 경계, Deployment의 원본/동기 대기 구성과 DB 감시자, DB 세대 번호를 확인해 재연결한다는 본문 규칙은 개념적으로 맞다. 5장 명세는 DB 제품의 자동 failover 메커니즘을 추상화하고 있으므로, 실제 제출 설계에서 승격 통지/Primary endpoint 갱신 방식이 별도 결정되어 있다면 그 이름을 명시해야 한다.
- **시간 예산:** 5장 5-14는 앱 노드 장애 시나리오 하나를 보여 주며 4장 전체 시간표(앱 노드 약 15초, DB 약 25초, LB 약 6초)는 30초 목표 아래다. 다만 5장 본문에 이 수치의 상세 검증이 반복되지 않으므로, 그림·텍스트 링크를 보강하는 것이 좋다.

## 문서 정합성 메모

5장 표의 노드 [3] 및 QA-02 요약은 4장 최종 노드 구성과 맞는다. 이 문서는 4장의 전체 Failure Design Decision을 다시 쓰는 장이 아니라, 선택된 설계를 세 View와 컴포넌트 책임으로 기술하는 장이므로 장애 Behavior 하나만 그린 것이 자동으로 오류는 아니다. 다만 QA-02의 DB·LB 경로가 중요한 구조적 책임으로 Deployment View에 존재하므로, 생략했다면 다른 곳의 상세 설명을 명시적으로 참조해야 한다.

## 최종 권고

DA #1의 구조 선택 자체에는 큰 아키텍처 무리가 없다. 제출 완성도 관점의 우선 조치는 **DB 원본 장애 흐름의 추적성 보완**과 **5-14의 장애 감지/소유권 takeover 시간 순서 명시**다. 앱 노드 장애 시퀀스의 흐름은 현재 Component List 및 4장 DA #1 설계와 대체로 일치한다.
