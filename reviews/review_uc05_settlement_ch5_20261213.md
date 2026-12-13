# 5장 UC-05 요금 정산·결제 후속 처리 리뷰 (`2026-12-13 16:02` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 15:53`), `UC-05 요금 정산·결제 후속 처리` [261~275행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L261-L275), 관련 `Component List`([90·124~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L124-L138))
- **대상 도식**:
  - `그림 5-14`: [behavior_uc05_settle.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc05_settle.png) (`12-13 16:02`, `1835×3815`, 원본 [behavior_uc05_settle.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml))
  - `그림 5-15`: [behavior_uc04_payment.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc04_payment.png) (`12-13 12:30`, `1269×1398`, 원본 [behavior_uc04_payment.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc04_payment.puml))
  - 연관 Structure·Deployment View: [ch5_structure_followup_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_followup_strict.png) (`그림 5-4`), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `C9·C10·C13·C15`)
- **교차 확인**: 3장 `UC-04·UC-05`([architectural_driver.md 227~245행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L227-L245)), 4장 `QA-03`
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 15:58`), [review_followup_node_ch5_20261213.md](file:///C:/Workspace/AA_git/reviews/review_followup_node_ch5_20261213.md)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 16:02` 수정본은 직전 초판(`15:58`)에서 제기된 **`A1·A2` 결제 확인 결과 분기(`alt [승인]` / `[실패 또는 "거래 없음"+유예 30분 초과]` / `["거래 없음"+유예 30분 이내]` / `[E1: 응답 없음]`, [64~98행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L64-L98)), `A1·A4·A5` 앱 푸시 `접수 응답`(`85·112·129행`), `readFaultCancelledReservations` 10분 겹침 구간(`36행`)을 반영**했으며, 서두 `10행` 그림 번호(`5-14·5-15`)도 정정되었다.

1. **UC-05·UC-04 흐름·컴포넌트 정합**: 기본 흐름(단계 1~5, `UC-04 ref`), `A1~A5`, `E1~E4`가 `:후속 처리 노드` 구획과 lifeline(`:SettleFees`, `:TransactionReplicaDAC`, `:SettlementDAC`, `:TransactionDAC`, `:PayFee`, `:PaymentGW`, `:PushGW`) 안에서 Structure·Deployment View(`C9·C10·C13·C15`)와 대응된다.
2. **메시지 ↔ Operation 대응**: `그림 5-14`(21종) 및 `그림 5-15`(7종)의 내부 호출 operation 28종과 외부 결제·푸시 메시지가 `Component List`([90·124~138행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L124-L138)) 및 2장 External Interface와 이름·인자 수 모두 일치한다.

다만 **직전 초판의 등록 `lease` 세대 펜싱 부재(M1)·`UC-03 A2` 취소 예약 10분 초과 복구 경로 누락(M2)과 `UC-05 E1` 24시간 초과 `"수기 확인 대상"` 전환 DAC 호출·명세 누락(M3)** 및 **매개변수 전달·무대상 no-op/경계·가독성(`6pt`+) 등 Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 3 | ① 등록 `lease` 세대(`leaseEpoch`)의 등록·대사 쓰기 펜싱 미적용([136행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L136), `26~47행`), ② `UC-03 A2` 시스템 귀책 취소 예약 환불 등록의 `10분` 초과 장애·지연 복구 경로 누락(`35~46행`, `135~136행`), ③ `UC-05 E1` 24시간 초과 `"수기 확인 대상"` 전환 및 `[확인 필요 목록]` 기록의 `SettlementDAC` 호출·명세 누락(`91~93·135~137행`, `137행`) |
| Minor | 5 | ① `checkPayment`/`checkRefund`의 원장 필드(`txNo`·`cancelTxId`·요청 시각·`userId`) 조회 경계 및 `NG --> PY : AcceptResult`/반환 점선 생략, ② 무대상 주기 no-op·`ISettlementSource` 시간 경계/정렬/건수·`3초` 등록 lease 스케줄러 표현, ③ `그림 5-15` `A1` 상태 범위(`승인`·`0원 처리`·`수기 확인 대상`)·`E1` 무응답·`269행`/`230행` `loop` 범례, ④ `Behavior` 인자 `: Type`·계층 번호 & `271~275행` 자유 서술 압축 검토, ⑤ `그림 5-14`(`1835×3815 px`) 축소 가독성(`6pt` 미만 우려) 및 DOCX(`12-11`) 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `2026-12-13 15:58` 초판 기준)

| 이전 지적 (`2026-12-13 15:58`) | 현재 Markdown 및 도식 (`2026-12-13 16:02`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 M1] 등록 `lease` 세대가 등록·대사 쓰기에 펜싱 적용되는지 불명확 | `136행` `registerSettlements`·`registerRefunds`·`reconcileSettlements`에 `leaseEpoch` 인자·세대 검증 여전히 없음(M1) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [직전 M2] 시스템 귀책 취소 예약 환불 대상 조회 구간·복구 규칙 미정의 | `36행` `"직전 읽기 시각 - 10분"`만 추가되고, `40~46행` 매시간 대사는 여전히 `readConfirmedRentals`만 대사해 10분 초과 복구 경로 부재(M2) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [직전 M3] `A1/A2` 결제 확인 결과 분기가 노트만으로 표현됨 | [behavior_uc05_settle.puml 64~98행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L64-L98)에 4갈래 `alt` 및 `applyPaymentResult`, `sendNotification`, `applySettlementResult` 호출 반영 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 Minor] 푸시 접수 응답, 무대상 no-op, `ISettlementSource` 경계/정렬 | `85·112·129행`에 `PUSH --> NG : 접수 응답` 반영 완료. 단 `NG --> PY : AcceptResult`, 무대상 no-op, `ISettlementSource` 경계/정렬은 잔존(m-1, m-2) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, UC-05 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ⚠️ | `QA-03 DA #1` 등록 lease 10초·대상 lease 30초·100건·`50건/s`·write-ahead·부분 고유 제약·`queryTransaction` 재조회·`매시간 대사` 반영. 단 등록·대사 `leaseEpoch` 펜싱(`M1`) 및 취소 예약 10분 초과 복구(`M2`) 보완 필요 |
| A16 | 3.1 UC-04·05 → 5.2 Sequence | ⚠️ | `UC-05` 기본·`A1~A5`·`E1~E4`, `UC-04` `ref` 및 `A1~A4`·`E1~E2` 반영, 28종 내부 operation 일치. 단 `E1` 24시간 초과 `"수기 확인 대상"` DAC 호출·명세 보완 필요(M3) |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `SettleFees`, `PayFee`([330행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L330)) 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `PaymentGW`(`C9`), `PushGW`(`C10`), `SettlementDAC`(`C13`), `TransactionReplicaDAC`(`C15`) 일치 |
| A19 | 전체 ID·명칭 일관성 | ✅ | 서두 `10행`(`5-14·5-15`), `264~269행` 그림 번호 및 컴포넌트·인터페이스 표기 일치 |

---

## 3-2. 멘토 코멘트 대조 (UC-05 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-14·5-15` 최소 톤(`#F7F7F7` 구획) 유지 |
| M13 | 모든 그림에 범례 | ⚠️ | `269행`에 `범례: 그림 5-9와 같다...` 구비. 단 `그림 5-14`에서 쓴 `loop = 반복`을 `230행`(또는 `269행`)에 보완 필요(m-3) |
| M15 | 정합성 | ⚠️ | 구조·시퀀스·배포 간 컴포넌트 일치. M1~M3 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | 등록 `lease` 세대의 등록·대사 쓰기 펜싱 미적용 (`15:58` M1 미해결)<br>([136행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L136), [그림 5-14 26~47행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L26-L47)) | **현재**: `renewRegistrationLease`가 세대를 반환하지만 `136행`의 `registerSettlements(rentals)`, `registerRefunds(reservations)`, `reconcileSettlements(rentals, checkedAt)`에는 `leaseEpoch` 인자가 없다. `34·44행` 노트는 `"대여 ID 고유 키로 중복 등록을 막는다"`고만 적었다.<br>**문제**: 고유 키는 `[정산]`·`[취소 기록]`의 중복 행 삽입만 막을 뿐, `lease`를 잃고 뒤늦게 깨어난 구 노드가 **`reconcileSettlements`에서 `[확인 필요 목록]`(5분 목표 위반 경보·불일치)에 중복 기록을 남기거나** 구 기준 스캔·대사를 실행하는 것을 막지 못한다.<br>**권장**: `registerSettlements`, `registerRefunds`, `reconcileSettlements`에 `leaseEpoch` 인자를 두어 DB에서 현재 등록 `lease` 소유자·세대를 검증하고 구 세대 쓰기는 거부하도록 `136행`과 `그림 5-14`를 보완한다. |
| M2 | `UC-03 A2` 취소 예약 환불 등록의 `10분` 초과 장애·지연 복구 경로 누락 (`15:58` M2 미해결)<br>([135~136행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L135-L136), [그림 5-14 35~46행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L35-L46)) | **현재**: `36행` 노트에 `readFaultCancelledReservations(from, to)`의 시작 시각이 `"직전 읽기 시각 - 10분"`임은 추가되었으나, `40~46행`의 `opt [매시간 (완전성 대사)]`와 `136행` `reconcileSettlements`는 **여전히 `readConfirmedRentals`(확정 대여)만 대조·재등록하고 `UC-03 A2` 시스템 귀책 취소 예약은 대사하지 않는다.**<br>**문제**: 등록 노드가 10분 이상 중단되거나 조회용 복제본 지연이 10분을 넘기면, 그사이 `UC-03 A2`로 취소된 예약의 `"환불 대기"` `[취소 기록]` 등록이 영구 누락될 수 있으며 `reconcileSettlements`로도 복구되지 않는다.<br>**권장**: 매시간 대사(`40~46행`·`124·136행`)에 `readFaultCancelledReservations` 대조 및 미등록 취소 예약의 `registerRefunds` 재등록(`reconcileRefunds` 또는 `reconcileSettlements` 범위 확장)을 추가한다. |
| M3 | `UC-05 E1` 24시간 초과 `"수기 확인 대상"` 전환의 DAC 호출·명세 누락<br>([136~137행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L136-L137), [그림 5-14 91~98·135~137·142행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L91-L142), [3장 UC-05 E1](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L244)) | **현재**: `3장 UC-05 E1 단계 2`는 24시간 초과 시 `[결제 기록]`·`[취소 기록]`을 `"수기 확인 대상"`으로 바꾸고 `[확인 필요 목록]`에 기록해 자동 재조회에서 제외한다고 정한다(`QA-03 ④`). 그러나 `그림 5-14` `91~93행`과 `135~137행`에는 `"24시간이 지나면 '수기 확인 대상'"` 노트만 있고 **`SettlementDAC` 호출이 없으며**, `137행` `IPaymentRecord` 설명에도 `"수기 확인 대상"` 전환과 `[확인 필요 목록]` 동시 기록이 빠졌다(또한 `97행` `applySettlementResult`와 `142행` 대여 제한 조건에서도 `"수기 확인 대상"` 처리 여부가 비어 있다).<br>**문제**: 24시간 초과 `"수기 확인 대상"` 전환과 `[확인 필요 목록]` 등록을 어느 DAC operation이 수행하는지 Behavior·Component List에서 추적할 수 없다.<br>**권장**: `그림 5-14` `91~93행`과 `135~137행`에 `opt [최초 요청 뒤 24시간 초과]` → `PY -> SD : applyPaymentResult(paymentId, "수기 확인 대상")` / `applyCancelResult(cancelId, "수기 확인 대상")` 호출을 추가하고, `137행`에 `"[확인 필요 목록] 함께 기록"` 및 `96~98·142행`의 대여 제한 유지를 명시한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | `checkPayment`/`checkRefund` 원장 조회 경계 & `AcceptResult`·반환 점선 생략<br>([125·137행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L125), [그림 5-14 65~139행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L65-L139)) | **현재**: ① `checkPayment(paymentId)`·`checkRefund(cancelId)`(`65·119행`)는 ID만 받지만 `PayFee`는 `SettlementDAC` 조회 없이 `txNo`·`cancelTxId`·`유예 30분(요청 시각)`·`userId`를 씀(`startCancel`이 반환하는 `refund`와 대비됨). ② `그림 5-14`(`85·112·129행`)·`그림 5-15`(`57행`)에 `NG --> PY : AcceptResult`와 `applySettlementResult`/`applyPaymentResult`/`applyCancelResult` 반환 점선이 생략됨.<br>**권장**: `TargetList` 전달 또는 `SettlementDAC` 조회 계약(및 푸시 접수 실패 시 처리)을 1구 보완하고, 주요 반환 점선 일관성 정비. |
| m-2 | 무대상 주기 no-op·`ISettlementSource` 경계/정렬·`3초` 등록 lease 스케줄러<br>([124·135행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L124), [그림 5-14 24~49행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L24-L49)) | **현재**: (`15:58` Minor 잔여) ① `29~47행`·`49행`에서 등록·처리 대상이 0건일 때의 정상 종료(no-op)와 `135행` `ISettlementSource` 메서드의 시간 경계(`[from, to)` 포함 여부)·정렬·최대 건수/페이징이 미명시됨. ② `124행`은 `"3초마다 노드 안 스케줄러가 부른다"`고 했으나 `그림 5-14` `24~28행`은 `1분` `runSettlementCycle` 안에 `renewRegistrationLease`를 그려 `28행` 노트로만 설명함(`그림 5-13` `24행`은 별도 `loop 3초마다`로 분리).<br>**권장**: 시간 경계·no-op 종료 조건 및 `3초` 등록 lease 갱신 루프 표현 통일 검토. |
| m-3 | `그림 5-15(UC-04)` `A1` 상태 범위·`E1` 무응답·`269행` `loop` 범례<br>([그림 5-15 29·46~47행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc04_payment.puml#L29-L47), [269행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L269)) | **현재**: ① `그림 5-15` `29행` `A1` 가드는 `"진행 중 기록"`만 적었으나 `3장 UC-04 A1`은 `"승인"`, `"0원 처리"`, `"수기 확인 대상"`까지 포함(`"실패"가 아닌 [결제 기록]`). `46~47행` `PG --> PGW` 응답에도 무응답(`E2`)이 포함됨을 1구 보완 가능. ② `269행` 범례가 참조하는 `230행`에 `loop = 반복` 설명이 빠짐.<br>**권장**: `A1` 가드 문구 정비 및 `230행` 범례 보완. |
| m-4 | `Behavior` 인자 `: Type`·계층 번호 표기 & `271~275행` 자유 서술<br>([271~275행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L271-L275), [기준 19·128행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: `그림 5-14·5-15` 모두 순차 번호(`1~61`, `1~21`)만 쓰고 인자 `: Type`과 계층 번호(`1.0, 1.1`)는 생략함(5장 미결 기준). `271~275행` 설명 문단은 양식(`제시된 Diagram 및 표 양식만 작성`)상 압축 여부 판단 대상.<br>**권장**: 5.2 전체 표기 방침 확정 시 일괄 반영. |
| m-5 | `그림 5-14` 축소 가독성(`6pt` 미만 우려) & 제출 DOCX 확인<br>([그림 5-14](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc05_settle.png), [기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)) | **현재**: `그림 5-14`는 `1835×3815 px`(메시지 61개, lifeline 10개)로 세로 A4 폭에 맞추거나 한 페이지에 넣으면 글자가 `6pt` 미만(약 `2.5~4.4pt`)으로 작아질 수 있음. 제출 DOCX(`12-11 20:56`)는 `❓ 확인 불가`.<br>**권장**: `등록·대사` 또는 `A4·A5 환불` 블록을 `ref` sub-diagram으로 분리하거나 가로·다단 배치로 `6pt`+ 확보 및 DOCX 동기화 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **`그림 5-14` 분할 여부 & 5.2 표기 방침 (`m-4`, `m-5`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)의 인자 `: Type`·계층 번호 표기, 자유 서술 압축 여부, 그리고 `1835×3815 px` `그림 5-14`의 `ref` 분할 여부를 5.2 전체 방침과 함께 확정.

---

## 8. 체크리스트

- [x] `UC-05` 기본·`A1~A5`·`E1~E4` 및 `UC-04 ref`(`그림 5-14·5-15`), `16:02` 수정(`A1·A2` 4갈래 `alt`, `PUSH` 접수 응답, `readFaultCancelledReservations` 10분 겹침) 및 28종 내부 호출 일치 완료
- [ ] **Major M1**: `136행` `registerSettlements`·`registerRefunds`·`reconcileSettlements`에 등록 `leaseEpoch` 펜싱 적용
- [ ] **Major M2**: 매시간 `reconcileSettlements`(`40~46행`·`136행`)에 `UC-03 A2` 취소 예약 환불 대기 복구 대사 추가
- [ ] **Major M3**: `UC-05 E1` 24시간 초과 `"수기 확인 대상"` 전환 및 `[확인 필요 목록]` 기록의 `SettlementDAC` 호출·명세(`137행`, `그림 5-14`) 보완
- [ ] `m-1~m-5`: `checkPayment`/`checkRefund` 원장 조회 경계·`AcceptResult` 반환, 무대상 no-op·`ISettlementSource` 경계/정렬, `그림 5-15` `A1` 상태 범위·`loop` 범례, `그림 5-14` `6pt`+ 가독성 및 DOCX 확인