# 5장 Architectural Design Description 지도 교수 상세 검토 보고서

- **일시**: 2026-12-14 16:10 KST
- **작성자**: Software Architecture 지도 교수
- **검토 대상**:
  - **주 대상(5장 본문 및 다이어그램)**:
    - 파일: `/home/fttc/Workspace/My/AA/report/05-Architectural_Design_Description/architectural_design_description.md` (304행)
    - 다이어그램: 총 17개 (그림 5-1 ~ 그림 5-17: Structure View 8개, Behavior View 8개, Deployment View 1개)
    - 다이어그램 원본: `report/diagrams/tools/gen_ch5_structure.py`, `gen_ch5_deployment.py`, `report/diagrams/puml/ch5/*.puml`
  - **교차 대조 대상**:
    - 1장: `/home/fttc/Workspace/My/AA/report/01-Project_Overview/project_overview.md`
    - 2장: `/home/fttc/Workspace/My/AA/report/02-System_Overview/system_overview.md` (Context Diagram, External Entity/Interface, 가정 1~32)
    - 3장: `/home/fttc/Workspace/My/AA/report/03-Architectural_Drivers/architectural_driver.md` (UC-01~05 최신 Flow of Events, QA-01~05)
    - 4장: `/home/fttc/Workspace/My/AA/report/04-Architecture_Design_Decision/architectural_design_decision.md` (선택된 DA #1/#2, 4.6절 노드 구성 종합 표)
    - 제출본: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx`
  - **검토 기준**:
    - `references/template/2026 AA 인증과제-보고서-양식-v4.2.pdf` (5장 Structure, Behavior, Deployment 양식)
    - `references/lectures/feedback/2026 AA 11월 Final 리포트 작성안내 updated.pdf` (pp. 82–83 배점 35%, pp. 91–97 Views/Viewpoints 작성 규칙)
    - `guides/review_guide.md` (§3.0 장 간 연결 A14~A19, §8.2 5장 감점 포인트, §8.3 5장 일관성 점검 순서, §9 리뷰 작성 양식)
    - `guides/ch5_writing_review_criteria.md`

---

## 1. 총평

5장(`architectural_design_description.md`)은 4장에서 결정된 5대 아키텍처 의사결정(DA #1 자원 분리, DA #1 다중 노드 및 lease/버전 펜싱, DA #1 분산 정산, DA #2 적응형 200초 감시, DA #1 복제 큐 Outbox)을 **SEI 3대 뷰(Module/Structure, C&C/Behavior, Allocation/Deployment)**에 걸쳐 매우 높은 완성도로 구체화한 최상급 설계 명세서이다.

특히,
1. **엄격한 계층화(Layering)와 단방향 의존**: Presentation(FC), Business Logic, System Access(GW), Data Access(DAC)의 4-Layer 분리가 확고하며,
2. **Transactional Outbox 및 분산 멱등성**: 반납 확정 시 `[판정 작업]` 동시 커밋 후 비동기 적재(`InspectionQueueGW`)와 `RecheckInspection`의 5초 주기 백업 큐잉 체계가 시퀀스 수준에서 정밀하게 실현되었고,
3. **분산 트랜잭션 없는 데이터 일관성**: 이종 DB 간 2PC 없이 트랜잭션 홀딩과 원격 버전 갱신(`applySettlementResult` → `updateRestriction` → `commitSettlementResult`) 및 `reconcileRestrictions` 대사를 통한 자동 수렴 메커니즘은 심사위원들에게 매우 깊은 인상을 줄 수 있는 뛰어난 공학적 설계이다.

그러나 **AA 인증 최종 심사위원 채점 및 형식 규격(양식 v4.2)** 관점에서 감점 또는 지적을 받을 수 있는 몇 가지 취약점이 존재한다:
1. **`ITakeover` 인터페이스의 명명 규약 불일치(`markReturnNeedsCheck`의 대여 도메인 오용)**
2. **양식상 5장의 "제시된 Diagram 및 표 양식만 작성" 제약 대비 자유 서술 텍스트의 과다 노출**
3. **제출용 DOCX 문서와의 현격한 불일치(최신 5장 Structure/Deployment 미반영 상태 방치 위험)**

---

## 2. 이전 지적 반영 현황

| 이전 지적 항목 (12-13 종합 아키텍처 리뷰) | 마크다운 원본 (`architectural_design_description.md`) | 제출 DOCX | 판정 (md / docx) |
|---|---|---|:---:|
| C1. 제출본 DOCX가 최신 4·5장과 실질적 불일치 | Markdown 원본 전면 개정 완료 | DOCX는 여전히 구버전 상태 유지 | ✅ 해결 / ❌ 미해결 |
| M1. 정산 등록 lease 세대 fencing (`leaseEpoch`) | 반영 완료 (`registerSettlements`, `registerRefunds`, `reconcileSettlements`, `reconcileRestrictions`에 `leaseEpoch: long` 추가) | 미반영 | ✅ 해결 / ❌ 미해결 |
| M2. 취소 예약 환불 등록 복구 구간 누락 | 반영 완료 (`readFaultCancelledReservations` 10분 겹쳐 읽기 및 `reconcileSettlements`에 취소 예약 소스 대조 추가) | 미반영 | ✅ 해결 / ❌ 미해결 |
| M3. 24시간 초과 수기 전환 저장 동작 추적 | 반영 완료 (`applySettlementResult` 허용 상태에 `수기 확인 대상` 포함 및 대사 목록 추적) | 미반영 | ✅ 해결 / ❌ 미해결 |
| M4. QA-02 failover 대여 무응답 처리 분리 | 부분 반영 (`ITakeover`에서 `markReturnNeedsCheck`에 대여 처리 행 정리 로직을 위임했으나 메서드 이름 모순 잔존, 신규 Major 1) | 미반영 | ⚠️ 부분 반영 / ❌ 미해결 |
| M5. QA-04 감시 노드 3대/4대 조건부 배치 | 반영 완료 (Specification 및 Multiplicity에 3대 기준과 5% 미달 시 4대 증설 조건 명시) | 미반영 | ✅ 해결 / ❌ 미해결 |
| M6. Deployment View Artifact 정책 및 N+1 표기 | 반영 완료 (Deployed BL Components는 BL만 영문 표기, 인스턴스 역할 `{모두 처리 N+k}` 범례 정의) | 미반영 | ✅ 해결 / ❌ 미해결 |

---

## 3-1. 장 간 연결 대조표 (A14~A19)

| # | 연결 항목 | 판정 | 근거 및 교차 검토 내용 |
|---|---|:---:|---|
| A15 | 4장 Decision ↔ 5장 View | ✅ | 4장 5대 Decision(전용 노드 분리, DB lease/펜싱, 분산 정산, 적응형 200초 감시, 복제 큐 Outbox)이 5장 Structure/Behavior/Deployment 다이어그램에 100% 매핑됨 |
| A16 | 3.1 UC ↔ 5.2 Sequence | ✅ | UC-01~05 5개 유스케이스가 그림 5-9~5-15로 누락 없이 실현(Realization)됨. Interaction Use(ref) 및 Combined Fragment(`alt`, `opt`, `loop`)가 3장 시나리오 분기와 완벽히 일치함 |
| A17 | 5.1 BL 컴포넌트 ↔ 5.3 Deployment Spec | ✅ | 4개 노드의 Structure View Business Logic 컴포넌트(10개)가 Deployment Specification의 `Deployed BL Components` 열에 영문으로 정확히 1:1 일치함 |
| A18 | 2.1.1 External Interface ↔ 5.3 Comm. Path | ✅ | Context Diagram의 9대 인터페이스가 Comm. Path(C1, C2, C3, C6, C7, C8, C9, C10) 및 노드 밖 Port Stereotype(«TCP», «HTTPS», «AMQP»)과 일치함 |
| A19 | 전체 ID 및 명칭 일관성 | ⚠️ | 3장 한글, 4장 "한글 (영문)", 5장 영문 명칭 원칙 준수. 단, 5장 본문 일부에서 구 단계 번호(`단계 1~7`)와 `ITakeover`의 반납 전용 명칭 노출 |

---

## 3-2. 멘토 코멘트 대조 (M6~M16 중 5장 해당)

| # | 멘토 코멘트 | 판정 | 위치 및 검토 내용 |
|---|---|:---:|---|
| M11 | 비슷하면서 다른 요소 부각 | ✅ | Simplified와 Strict 다이어그램 간의 추상화 대비, 각 노드 간 레이어 배치 및 DAC 구성의 일관성 유지 |
| M12 | 색 최소화 및 범례 기재 | ✅ | 과도한 채색을 배제하고 단색/연회색 구획을 유지하였으며, 17개 다이어그램 전체에 `범례:` 단락 완비 |
| M13 | 모든 그림에 범례 명시 | ✅ | 모든 그림 캡션 아래에 사용된 UML 기호, 화살표, stereotype의 의미가 빠짐없이 기술됨 |
| M15 | 전 장 정합성 | ⚠️ | 3↔4↔5장 설계 데이터 정합성은 매우 우수하나, 제출 DOCX 문서의 미동기화가 중대한 결함으로 잔존 |
| M16 | 구조적인 비교 중심 | ✅ | 각 노드별 패키징과 Deployment 모델(그림 5-17)의 3계층 물리 토폴로지가 선명하게 표현됨 |

---

## 4. Critical (실격 및 형식 위반 요인)

### [Critical 1] 제출용 DOCX 문서와의 현격한 불일치 (최신 5장 미반영)
- **근거**: `2026 AA 11월 Final 리포트 작성안내 updated.pdf` p.82–84, `guides/review_guide.md` §6
- **현황 및 문제점**:
  - 현재 저장소의 Markdown 5장 원본(`architectural_design_description.md`)은 조회 노드 Structure View, 엄격한 Port 명세, 최신 시퀀스 8종, 정산 트랜잭션 롤백/대사 계약, Deployment C1~C18 및 Specification까지 완벽하게 개정되어 있다.
  - 그러나 제출 경로의 `submissions/final/*.docx`는 조회 노드 Structure View가 누락된 구버전(조회 노드를 Deployment에만 둔다는 옛 서술 잔존) 상태이며, 그림 번호와 수치(연결 풀 100 등)가 일치하지 않는다.
- **영향**: 평가위원은 DOCX를 기준으로 채점하므로, Markdown에서 해결한 5장의 고도화된 아키텍처 실현 내용이 전혀 반영되지 않은 것으로 평가되어 5장 배점(35점 만점)에서 치명적인 대규모 감점을 받게 된다.
- **권장 조치**: 5장 Markdown 본문과 최신 2배수 다이어그램 PNG를 제출용 DOCX 파일에 즉시 전면 교체 삽입하고, 변경 단락에 **노란색 형광펜 및 `[Pre-Final] ...` 메모**를 반드시 추가할 것.

---

## 5. Major (내용 결함 및 설계 일관성 결함)

### [Major 1] `ITakeover` 인터페이스 내 `markReturnNeedsCheck`의 대여 도메인 오용 (ISP / Outcome-Revealing 위배)
- **위치**: 5.1 대여·반납 노드 Component List (40행), `TransactionDAC` 인터페이스 명세
- **현재 상태**:
  ```text
  ITakeover:
  · takeOverExpired(nodeId: NodeId, maxCount: int): WorkItemList
  · confirmReturn(...)
  · releaseReturn(...)
  · markReturnNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult 
    (정리 뒤 재확인에서 잠금 상태가 정리에 쓴 값과 다를 때도 쓴다. 대여 처리 행이면 그 대여와 자전거를 "확인 필요"로 바꾸고...)
  · confirmRental(...)
  · cancelRental(...)
  ```
- **문제점**:
  - `ITakeover` 인터페이스에서 반납(`confirmReturn`, `releaseReturn`)과 대여(`confirmRental`, `cancelRental`)를 대칭적으로 분리해 두고서, 유독 "확인 필요" 처리만 `markReturnNeedsCheck`라는 **반납 전용 이름의 메서드 하나로 대여(Rental) 처리 행까지 묶어서 처리**하고 있다.
  - 메서드 이름은 `markReturn...`인데 인자로 넘어온 `rentalId`의 행이 대여 처리 행이면 대여를 "확인 필요"로 바꾼다는 설명은 UML 인터페이스 설계 원칙인 **Outcome-revealing (동작 결과를 명확히 드러냄)** 및 **ISP(인터페이스 분리 원칙)**에 정면으로 위배된다. 심사위원이 Component List를 대조할 때 전형적인 "설계 결함(P2)"으로 지적하기 쉽다.
- **권장 수정**:
  - `ITakeover` 인터페이스에 대여 전용 명시적 operation을 추가하여 대칭성을 확보할 것:
    ```text
    · markReturnNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult
    · markRentalNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult
    ```
  - 또는 중립적인 이름으로 통합:
    ```text
    · markNeedsCheck(rentalId: RentalId, version: int, reason: Reason): WorkResult
    ```
  - `behavior_qa02_failover.puml` 다이어그램 및 시퀀스 노트에서도 대여 정리 분기 시 `markRentalNeedsCheck`를 호출하도록 일치시킬 것.

---

### [Major 2] 5장 양식 제약("제시된 Diagram 및 표 양식만 작성") 대비 자유 서술 본문 과다
- **위치**: 5장 서두 및 5.1 각 노드 제목 아래, 5.2 각 시퀀스 다이어그램 아래
- **현재 상태**:
  - 노드마다 `## System Structure Model` 아래에 `설계 기법은 다음과 같이 적용했다. - Layer: ..., - Gateway와 DAC: ..., - 대여·반납 경로 격리: ...`, `Multiplicity: ...` 등 긴 설명 문단이 3~4단락씩 기술되어 있음.
  - Behavior View에서도 시퀀스 다이어그램 아래마다 `4장 결정은 다음 위치에 나타난다: - QA-01: ..., - QA-02: ...` 문단이 길게 서술되어 있음.
- **문제점**:
  - 보고서 양식 v4.2의 5장 공식 지침은 **"제시된 Diagram 및 표 양식만 작성"**으로 엄격히 명시되어 있다.
  - Markdown 문서 내부에는 이미 5장 첫머리 구조 설명을 `<!-- docx 제외·숨김 시작 -->` 주석으로 숨기는 훌륭한 조치를 취했으나, 5.1과 5.2 본문 내부의 장문 서술 문단들은 그대로 노출되어 있어 Word 변환 시 페이지 수를 불필요하게 낭비하고 양식 위반 지적을 초래할 수 있다.
- **권장 조치**:
  - 핵심 Rationale과 Multiplicity 산정 근거는 **다이어그램 캡션 아래의 범례(Legend)**나 **Component List / Deployment Specification 표 내부의 설명 칸**으로 완전히 흡수시킬 것.
  - 다이어그램과 표 사이에 끼어 있는 순수 자유 서술 문단들은 최소한의 도입 문장(1~2줄)만 남기고 과감히 압축하거나, docx 제외 주석 처리하여 양식 준수도를 극대화할 것.

---

### [Major 3] 3장 최신 UC 단계 번호 개정 반영 불완전 (구 단계 번호 '단계 1~7' 잔존)
- **위치**: 5.2 Behavior View UC-01 서두 (78행), `ProcessReturn` Component List (34행)
- **현재 문구**:
  - 78행: `UC-01은 반납 확정(단계 1~7)과 파손 점검(단계 8~11)을 다른 노드에서 처리한다.`
  - 34행: `UC-01 단계 1~7과 A1·A2·E1~E5: 반납 처리 행 시작, 잠금, 반납 확정 커밋...`
- **문제점**:
  - 3장 UC-01의 최신 개정본에서는 Flow of Events를 단일 액터-시스템 교대 서술로 압축하면서:
    - **순수 반납 확정 및 키오스크 표시**: `단계 1~5`
    - **후속 앱 푸시 알림**: `단계 6~7`
    - **비동기 파손 점검**: `단계 8~11`
  - 따라서 5장에서 `반납 확정(단계 1~7)`이라고 뭉뚱그려 기술하면, 3장 QA-01에서 "키오스크 표시 완료 응답 수신까지(UC-01 단계 1~5)"라고 명시한 측정 경계와 모순을 일으킨다.
- **권장 수정**:
  - 78행 문구를 다음과 같이 정밀하게 수정할 것:
    > *"UC-01은 반납 확정 및 현장 키오스크 표시(단계 1~5)와 후속 앱 푸시(단계 6~7)를 대여·반납 노드에서 처리하고, 비동기 파손 점검(단계 8~11)은 후속 처리 노드에서 분리 처리한다."*
  - `ProcessReturn` Component List의 책임 설명도 `UC-01 단계 1~5(확정 및 표시), 단계 6~7(푸시 알림) 및 A1~A3, E1~E5`로 정확히 구분 표기할 것.

---

## 6. Minor (표기 및 완결성 보완)

| # | 위치 | 현재 상태 | 권장 수정 |
|---|---|---|---|
| Minor 1 | 그림 5-13 (UC-03 Sequence) | 외부 장치 lifeline이 `:대여소장치` 하나로만 축약됨 | 범례에 "장치 4종(리더기·잠금·카메라·키오스크)에 대한 StatusQueryGW의 다형적 호출을 대표 단일 lifeline으로 축약 표현함"을 명시해 모호성 해소 |
| Minor 2 | 그림 5-14 (UC-05 Sequence) | 결제처리 Timer가 `ISettlementCycle`을 직접 호출하는 것처럼 도식화됨 | Timer Actor는 외부 논리 트리거이므로 노드 내부 스케줄러 스레드가 호출함을 범례/노트에 명확히 부연 (현재 텍스트 설명과 도식 일치) |
| Minor 3 | Comm. Path C11b | 방향이 `브로커 → 후속 처리 노드`로 되어 있음 | AMQP 구독(Subscription)의 특성상 논리적 푸시 전달 방향임을 표 비고란에 잘 적어두었으므로, 화살표 위에 `(AMQP Push via Subscription)` 라벨 보강 권장 |
| Minor 4 | Word 축소 가독성 | 그림 5-2, 5-4, 5-6, 5-8 (Strict Structure View) | Word 문서 삽입 시 컴포넌트 내부의 `Port 이름: 인터페이스` 텍스트가 6pt 미만으로 떨어지지 않도록 고해상도 200% 배율 유지 확인 |

---

## 7. 팀 협의가 필요한 사항

| # | 쟁점 | 선택지 | 지도 교수 권장안 |
|---|---|---|---|
| 1 | `ITakeover`의 확인 필요 operation 명칭 | (A) `markRentalNeedsCheck` 별도 분리 추가 / (B) `markNeedsCheck`로 통합 | **(A) 권장**: 반납(`markReturnNeedsCheck`)과 대여(`markRentalNeedsCheck`)를 명확히 분리하는 것이 인터페이스의 명확성과 도메인 분리 원칙에 가장 부합함 |
| 2 | 5장 자유 서술 텍스트 유지 여부 | (A) 현재 텍스트를 대폭 압축하여 다이어그램 캡션/표로 흡수 / (B) 현재 설명문 유지 | **(A) 권장**: 양식 v4.2의 "제시된 Diagram 및 표 양식만 작성" 규정을 엄격히 적용하는 채점관을 만날 경우 감점 위험이 있으므로 군더더기 서술을 표와 캡션으로 이동하는 것이 안전함 |

---

## 8. 최종 점검 체크리스트

- [ ] `ITakeover` 인터페이스에 `markRentalNeedsCheck` operation 추가 및 `behavior_qa02_failover.puml` 매핑
- [ ] 5.2절 UC-01 서두 문구 및 `ProcessReturn` 책임에서 단계 번호를 `단계 1~5(확정), 단계 6~7(알림), 단계 8~11(점검)`로 정밀화
- [ ] 5.1 및 5.2의 과도한 자유 서술 문단을 다이어그램 캡션 범례 및 Component List 설명 칸으로 압축·이동
- [ ] `submissions/final/` 경로의 제출용 DOCX 파일에 최신 5장 내용(조회 노드 Structure 포함)과 최신 2배수 다이어그램 이미지를 전면 동기화 반영
- [ ] DOCX 내 변경 단락에 노란색 형광펜 및 `[Pre-Final] ...` 변경 메모 표기 확인

---
*Review completed by Software Architecture Faculty Reviewer.*