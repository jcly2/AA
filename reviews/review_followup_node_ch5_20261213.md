# 5장 후속 처리 노드 리뷰 (`2026-12-13 13:5x` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 13:5x`), 서두 [1~51행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L1-L51), `후속 처리 노드` Structure View 및 Component List [96~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L96-L138)
- **대상 도식**:
  - Structure View: [ch5_structure_followup_simple.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_followup_simple.png) (`그림 5-3`, `12-12 23:xx`), [ch5_structure_followup_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_followup_strict.png) (`그림 5-4`, `12-12 23:xx`)
  - 연관 Behavior·Deployment View: [behavior_uc01_inspect.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_inspect.png) (`그림 5-10`, `12-13 13:5x`), [behavior_uc01_recheck.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_recheck.png) (`그림 5-11`, `12-13 12:xx`), [behavior_uc05_settle.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc05_settle.png) (`그림 5-14`, `12-13 13:5x`), [behavior_uc04_payment.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc04_payment.png) (`그림 5-15`, `12-13 12:xx`), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `12-12 23:xx`)
- **교차 확인**: 3장 `UC-01·UC-04·UC-05`, 4장 `QA-01·QA-03·QA-05`·`노드 구성 종합`, 5장 `Deployment Model·Specification`([286~328행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L286-L328))
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 13:5x`), [review_qa03_20261212.md](file:///C:/Workspace/AA_git/reviews/review_qa03_20261212.md), [review_qa05_20261212.md](file:///C:/Workspace/AA_git/reviews/review_qa05_20261212.md)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 13:5x` 수정본은 직전 리뷰 초판에서 제기된 **`ISettlementRecord.renewRegistrationLease` 등록 lease 명세([136행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L136)·`그림 5-14`), `150건` 선취·`32건` CPU·`37초 < 40초` 근거([115행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L115)·`그림 5-11`), `그림 5-10` `saveImage` 조건·`"완료"` 분기·`E4` 뒤 `updateNotificationState` 이동 및 메시지 번호(`1, 2, 3…`)까지 충실히 반영**했다.

1. **Structure Model (`그림 5-3·5-4`)**: 14개 컴포넌트(`FC 1·BL 4·GW 5·DAC 4`), 4개 `«layer»` package와 단방향 `Depends-on` 의존, 외부 경계 인터페이스 분리, Strict 버전의 `p`/`r` Port 및 외부 통신 Port stereotype·상대 수(`«AMQP» [3]`, `«TCP» [*]`, `«HTTPS» [1]`, `«SQL» [1]`/`[2]`)가 작성 기준과 일치한다.
2. **Component List ([119~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L119-L138))**: 5열 형식, `InspectionFrontController`/`RecheckInspection` `N/A`, ISP 분리(`IInspectionRecord`/`IPendingInspection`, `ISettlementRecord`/`IPaymentRecord`/`IBillingKey`), 모든 operation 인자·반환 타입 표기, `그림 5-10·5-11·5-14·5-15` 메시지 및 `Deployment`([328행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L328)) BL 4개와의 1:1 일치가 확인되었다.

다만 **데이터 경계·장애 재처리 완결성 측면의 Major 2건**과 **Diagram 표기·양식(자유 서술)·Component List 세밀도·서두 그림 번호 오기 등 Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 2 | ① `SettlementDAC`의 `[확인 필요 목록]`·매시간 대사 경계 누락 및 `SettleFees` 3초 갱신 주체·`registerSettlements` 세대 검증 누락([124·136~137행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L124), `그림 5-14`), ② `그림 5-10` `E4` `"관제 화면에 남고"` vs DB/로그 경계 불일치·`PushGW` 미전달 덮어쓰기 위험 및 `RecheckInspection` `"완료+요청 전"` 경과 시간 조건 누락([123·132행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L123), `그림 5-10·5-11`) |
| Minor | 5 | ① 양식 자유 서술 최소화 기준 대비 `설계 기법`·`Multiplicity`·긴 범례 정리([108~115행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L108-L115)), ② `그림 5-4` `{…}` 한도 미표기·`IPaymentApproval`/`IRentalRestriction` 경계 접촉·Port 라벨 정렬·`그림 5-3` 교차선 및 축소 가독성(`6pt`+), ③ `Component List` `requeueJob` 명명·반환 필드 요약·빈 앞 열 출력 레이아웃([122~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L122-L138)), ④ `Strict` 내부 Port Multiplicity 및 `Behavior` 인자 타입 표기 방침([기준 128·190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)), ⑤ 5장 서두 매핑 표 그림 번호 오기([10·12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)) 및 제출 DOCX(`12-11`) 동기화 확인 |

---

## 3. 이전 지적 반영 현황 (직전 초판 · `review_qa03`/`05_20261212` 기준)

| 이전 지적 (`12-12` / `12-13` 직전 초판) | 현재 Markdown 및 도식 (`2026-12-13 13:5x`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 초판 #1] `E4` 재시도 실패 후에도 `updateNotificationState("요청함")` 호출 | `그림 5-10`에서 `updateNotificationState`를 `opt [E4]` 뒤로 옮기고 `"재투입 반복 방지"` 의도를 노트에 명시. 단 `PushGW` 단독 실패 덮어쓰기와 `"관제 화면"` DB 기록 부재는 잔존(M2) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [직전 초판 #2] `SettleFees` 등록 lease가 `Component List`·`그림 5-14`에 없음 | `124·136행` 및 `그림 5-14` `2~3번`에 `ISettlementRecord.renewRegistrationLease(nodeId): RegistrationLease` 추가 완료(단 `3초` 스케줄러 명시·`registerSettlements` 세대 검증은 M1) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 초판 #3] `150선취·32동시·40초` 근거 및 중복 부하 보완 | `115행`에 `150건·32건`, `15+22=37초 < 40초`와 중복 시 조건부 갱신·촬영 1회 추가 반영 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [`12-12 QA-03` M1] `그림 5-14` `A1(예약 수수료)`의 `applySettlementResult` 가드·`미결제 재결제` 해소 | `137행`(`applyPaymentResult` 미결제 재결제 해소) 및 `그림 5-14` `24번` `opt [유형이 "이용 요금"·"미결제 재결제"]` 반영 완료(`4장 107행` 저장소 표도 일치) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [`12-12 QA-05` M1·M2] `RecheckInspection` 6노드 경합·`그림 5-10` `saveImage`·`E4` 순서·`"완료"` 분기 | `123·132~133행`과 `그림 5-10·5-11`에 `claimIncompleteJobs(SKIP LOCKED)`, `getDockServiceStatus(jobId, dockId)`, `"이미 완료"`, `opt [촬영 영상이 있음] saveImage` 반영 완료(`"요청 전"` 경과 기준은 M2) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, 후속 처리 노드 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ⚠️ | `QA-01` 그룹 연결 상한(`20`)·조회 분리, `QA-03` write-ahead·`50/s`·`500` 대기·등록 lease, `QA-05` 복제 큐·`150/32/40초`·`claimIncompleteJobs`·`revertEnqueuedAt` 반영. 단 `매시간 대사`·`[확인 필요 목록]`(`SettlementDAC`) 경계 보완 필요(M1) |
| A16 | 3.1 UC-01·04·05 → 5.2 Sequence | ⚠️ | `그림 5-10·5-11·5-14·5-15`의 operation 이름·인자 수·메시지 번호(`1, 2, 3…`)가 `Component List`([121~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L121-L138))와 일치. 단 `그림 5-10` `"관제 화면"` vs DB operation 부재(M2) 및 매시간 대사 표현(M1) 보완 필요 |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `후속 처리 노드` BL 4개(`InspectDamage`, `RecheckInspection`, `SettleFees`, `PayFee`)가 `그림 5-3·5-4` ↔ `Component List` ↔ `그림 5-17` ↔ `Deployment Spec`([328행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L328))에서 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `InspectionFrontController` `«AMQP» [3]`, `CameraGW`/`KioskGW` `«TCP» [*]`, `InspectionQueueGW` `«AMQP» [3]`, `PushGW`/`PaymentGW`/`ReturnImageDAC` `«HTTPS» [1]`, `TransactionDAC`/`SettlementDAC` `«SQL» [1]`, `TransactionReplicaDAC` `«SQL» [2]`가 `C7·C9~C13·C15·C16`과 일치 |
| A19 | 전체 ID·명칭 일관성 | ⚠️ | 컴포넌트·인터페이스·operation 영문 표기 일관. 단 5장 서두 표 [10·12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)의 그림 번호(`5-14·5-13`, `5-9·5-8·5-9`) 오기 수정 필요(m-5) |

---

## 3-2. 멘토 코멘트 대조 (후속 처리 노드 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-3·5-4` 흑백 단색, `그림 5-10·5-11·5-14·5-15` 최소 톤 유지 |
| M13 | 모든 그림에 범례 | ✅ | `그림 5-3·5-4` 및 각 Sequence 아래 `범례:` 구비 |
| M15 | 정합성 | ⚠️ | 구조·시퀀스·배포 간 14개 컴포넌트 일치. M1·M2의 데이터 접근 경계 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `SettlementDAC`의 `[확인 필요 목록]`·매시간 대사 경계 누락 및 `SettleFees` 3초 갱신·`registerSettlements` 세대 검증 누락<br>([124·136~137행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L124), [그림 5-14](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc05_settle.png)) | **현재**: ① `SettleFees`([124행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L124))는 *"매시간 대사... 불일치와 처리 결과(재등록, 5분 목표 위반 경보, 수기 확인 분리)는 [확인 필요 목록]에 남긴다"*고 하고, `그림 5-14` `A1·A2·A5`는 24시간 초과 시 `"수기 확인 대상"`으로 전환한다. 그러나 `SettlementDAC`([136~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L136-L138)) 책임 열에는 `[확인 필요 목록]`이 없고 `ISettlementRecord`에도 대사 결과·경보 기록 operation이 없으며, `그림 5-14`에도 매시간 대사 동작이 없다. ② `SettleFees`는 `ISettlementCycle`로 `1분`마다만 호출되는데 `그림 5-14` 2번 노트는 *"3초마다 갱신"*이라 적었고, `registerSettlements`·`registerRefunds`([136행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L136))에는 `renewRegistrationLease`가 반환한 `세대(leaseEpoch)` 인자가 없다.<br>**문제**: `8.3절 범위`("쓰는 데이터 접근마다 컴포넌트·인터페이스가 있다") 기준상 `[확인 필요 목록]`(정산 DB)과 매시간 대사의 DAC 연산이 추적되지 않는다. 또한 1분 타이머 외에 3초 lease 갱신을 부르는 주체와, 등록 lease 인계 직후 구 소유 노드의 늦은 등록/시각 전진 차단 규칙이 모호하다.<br>**권장**: ① `136행` `SettlementDAC` 책임에 `[확인 필요 목록]`을 추가하고 `ISettlementRecord`에 `recordReconciliationResult(summary, anomalies)`(또는 `applyPaymentResult`/`applyCancelResult` 내 `[확인 필요 목록]` 동시 기록 명시)와 `그림 5-14` `opt [매시간 정각]` 대사 흐름을 보완한다. ② `124행`에 `"등록 lease 갱신은 노드 안 스케줄러가 3초마다 부른다"`를 명시하고, `registerSettlements`·`registerRefunds`에 `leaseEpoch` 전달(또는 `대여 ID` 고유 키만으로 안전한 근거)을 보충한다. |
| M2 | `그림 5-10` `E4` `"관제 화면에 남고"` vs DB/로그 경계 불일치·`PushGW` 미전달 덮어쓰기 위험 & `RecheckInspection` `"요청 전"` 경과 조건 누락<br>([123·132행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L123), [그림 5-10](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_inspect.png), [그림 5-11](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_recheck.png)) | **현재**: ① `그림 5-10` 29번 아래 노트는 *"E4 재요청까지 마친 뒤 결과와 관계없이 기록. 실패는 관제 화면에 남고..."*라고 했으나, `TransactionDAC`(`132행`)에는 실패를 공유 DB에 남기는 연산이 없고 `updateNotificationState(jobId, "요청함")`만 있다(대여·반납 노드 `81~82행`은 `"노드 운영 로그(공유 데이터 아님)"`로 구분). ② 키오스크 1대가 응답하지 않을 때와 달리 `PushGW`(정비 담당자 알림)만 2회 일시 실패한 경우에도 `"요청함"`으로 덮어 재투입 대상에서 빠진다. ③ `123행`과 `그림 5-11`의 `claimIncompleteJobs` 조건 `"투입 시각 기준 시간(처음 40초, 재투입 뒤 60초)이 지난 '대기' 작업과 알림 상태 '요청 전'인 '완료' 작업"`에서 `"요청 전"` 작업의 최소 경과 시간 기준이 없다.<br>**문제**: ① `"관제 화면에 남고"`라는 표현이 DB 저장 없이 성립하는지 `Component List`와 어긋나며, `PushGW` 단독 일시 장애 시 정비 담당자 알림이 유실될 수 있다. ② `"요청 전"` 경과 기준이 없으면 정상 1~2초 표시·알림 수행 도중 5초 주기에 걸린 `"정비 필요"` 건을 매번 불필요하게 재투입한다.<br>**권장**: ① `E4` 실패를 관제 화면에 보이려면 `updateNotificationState` 상태값(`"요청 실패"`) 또는 `[확인 필요 목록]` 기록을 `132행`에 명시하고, 노드 운영 로그로만 남긴다면 `그림 5-10` 노트에서 `"관제 화면"` 표현을 수정한다(키오스크 실패 시에도 `PushGW` 미접수 건은 분리 유지 권장). ② `123행`과 `그림 5-11`에서 `"알림 상태 '요청 전'인 '완료' 작업"`에 최소 경과 시간(예: 결과 커밋 뒤 10초)을 함께 명시한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | 양식 자유 서술 최소화 기준 대비 설명 문단·긴 범례<br>([108~115행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L108-L115), [기준 19·194행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: 양식 5장 지침(`제시된 Diagram 및 표 양식만 작성`)과 달리 `설계 기법` 3개 bullet([110~113행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L110-L113))과 `Multiplicity`([115행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L115), 9줄)가 특히 길게 서술됨.<br>**권장**: 세부 계산(`37초`, `22초`, `110건/s`)은 4장 참조로 두고 핵심 수치 2~3줄로 압축할지 제출본 레이아웃에서 검토. |
| m-2 | `그림 5-3·5-4` `{…}` 한도 미표기·경계 접촉·교차선 가독성<br>([그림 5-3](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_followup_simple.png), [그림 5-4](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_followup_strict.png)) | **현재**: ① `그림 5-4`에는 `TransactionDAC {6, 그룹 연결 상한 20}` 외 나머지 컴포넌트에 모두 `{6}`만 적혀 핵심 한도(`150건`, `32건`, `5초`, `50건/s·500`, `500Mbps`)가 그림에 보이지 않음. ② `그림 5-4`에서 `IPaymentApproval` 끝 글자가 `system access` 우측 테두리에 닿고, `TransactionDAC` 안 `IRentalRestriction` 텍스트가 Port 테두리에 닿으며, `InspectDamage`·`PayFee` 2줄 Port 라벨과 하단 Port 사각형의 좌우 열이 약간 어긋남. ③ `그림 5-3` 데이터 접근층 8개 연결선이 길게 교차해 축소 시 판독이 어려울 수 있음.<br>**권장**: `gen_ch5_structure.py`에서 `{6, 선취 150}` 등 한도 표기, `system access`/`TransactionDAC` 폭 여유 확보 및 Port 라벨 정렬, 페이지 폭 축소 시 `6pt` 이상 가독성 확인. |
| m-3 | `Component List` `requeueJob` 명명·반환 필드 요약·빈 앞 열<br>([122~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L122-L138), [기준 88~89행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L88-L89)) | **현재**: ① `requeueJob`([128행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L128))은 큐 구현 용어(`requeue`) 사용(`대여·반납 노드` `enqueueJob`과 동일). ② `WorkResult`, `ApplyResult`, `PaymentResult`, `CancelResult`, `TargetList` 등의 포함 필드가 `RegistrationLease`·`JobList`와 달리 요약되지 않음. ③ `TransactionDAC`·`SettlementDAC` 다중 인터페이스 행의 앞 세 열이 비어 있어 분할 인쇄 시 소속이 흐려질 수 있음.<br>**권장**: `resubmitJob` 등 대여·반납 노드와 함께 명명 통일 검토, 반환 필드 요약 1줄 보완, DOCX 표 인쇄 시 행 분할·소속 표시 확인. |
| m-4 | `Strict` 내부 Port Multiplicity & Behavior 인자 타입 표기 방침<br>([기준 128·190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)) | **현재**: `그림 5-4` 노드 밖 Port에만 `[n]`이 있고 노드 안 Port에는 없으며, `그림 5-10·5-11·5-14·5-15`는 메시지 번호(`1, 2, 3…`)는 반영했으나 인자 타입(`: JobId`)은 적지 않음.<br>**권장**: `ch5_writing_review_criteria.md` 미결 기준 결정에 맞춰 5장 전체에 일관 적용. |
| m-5 | 5장 서두 표 그림 번호 오기 & 제출 DOCX 확인<br>([10·12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)) | **현재**: 서두 표 [10행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10)에 `그림 5-14·5-13`(실제는 `5-14·5-15`), [12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L12)에 `그림 5-9·5-8·5-9`(실제는 `5-9·5-10·5-11`)가 남아 있음. 제출 DOCX(`12-11 20:56`)는 5장 반영 전(`❓ 확인 불가`).<br>**권장**: `10행` → `그림 5-14·5-15`, `12행` → `그림 5-9·5-10·5-11` 정정(`11행` `5-11` → `5-13` 함께 정정) 후 DOCX 최신본 동기화. |

---

## 7. 팀 협의가 필요한 사항

1. **`E4` 표시·알림 실패 처리 경계 (Major M2)**: 키오스크 응답 없음 때문에 `PushGW`(정비 담당자 알림) 재시도까지 `"요청함"`으로 덮지 않고 키오스크·푸시 실패 상태를 분리할지, 그리고 실패 기록을 DB(`[확인 필요 목록]`·상태값)에 남겨 관제 화면에 실제로 보여줄지 결정.
2. **5.1 자유 서술 압축·`Strict` 내부 Port `[n]`·Behavior 인자 타입 표기 (`m-1`, `m-4`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L186-L194)의 미결 기준을 5장 전체 방침으로 확정.

---

## 8. 체크리스트

- [x] `후속 처리 노드` Structure View(`그림 5-3·5-4`) 14개 컴포넌트, 4개 Layer, Port·stereotype·`[n]`, `Component List` 5열 형식 완비
- [x] `13:5x` 반영 완료: `renewRegistrationLease` 명세, `150건·32건·37초 < 40초` 근거, `claimIncompleteJobs`, `saveImage` 조건·`"완료"` 분기·`E4` 뒤 `updateNotificationState`·메시지 번호(`1, 2, 3…`)
- [ ] **Major M1**: `SettlementDAC` 책임·operation에 `[확인 필요 목록]`·매시간 대사 추가, `SettleFees` 3초 스케줄러 및 `registerSettlements` 세대 검증 보완
- [ ] **Major M2**: `그림 5-10` `E4` `"관제 화면"` DB/로그 경계 일치·`PushGW` 미전달 분리 검토, `RecheckInspection` `"완료+요청 전"` 경과 시간(`10초`) 명시
- [ ] `m-1~m-5`: 자유 서술 압축 검토, `그림 5-4` `{…}` 한도·경계 접촉·`6pt`+ 가독성 보완, `requeueJob`/반환 필드 요약 보강, `5장 10~12행` 그림 번호 정정 및 DOCX 확인
