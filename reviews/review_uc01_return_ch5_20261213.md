# 5장 UC-01 자전거 반납 리뷰 (`2026-12-13 15:12` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 15:12`), 서두 [12·206~217행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L206-L217), `UC-01 자전거 반납` [219~235행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L219-L235), 관련 `Component List`([80~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L80-L94), [121~134행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L121-L134))
- **대상 도식**:
  - `그림 5-9`: [behavior_uc01_return.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_return.png) (`12-13 15:13`, `1932×3313`, 원본 [behavior_uc01_return.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_return.puml))
  - `그림 5-10`: [behavior_uc01_inspect.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_inspect.png) (`12-13 14:12`, `1720×2293`, 원본 [behavior_uc01_inspect.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_inspect.puml))
  - `그림 5-11`: [behavior_uc01_recheck.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_recheck.png) (`12-13 14:12`, `1346×708`, 원본 [behavior_uc01_recheck.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_recheck.puml))
- **교차 확인**: 3장 `UC-01 자전거 반납`([architectural_driver.md 197~205행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L197-L205)), 4장 `QA-01·QA-02·QA-05`
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 15:08`), [review_followup_node_ch5_20261213.md](file:///C:/Workspace/AA_git/reviews/review_followup_node_ch5_20261213.md)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 15:12~15:13` 수정본은 직전 초판(`15:08`)에서 제기된 **`A1` 재배치 거치 이용자 알림 분리(`opt ["대여 중"일 때만]`), `enqueueJob`·`runInspection`·`requeueJob`의 nullable `rentalId: RentalId?` 통일([89·122·128행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L89)), `A1` `[판정 작업] "대기"` 원장 생성([73·75행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_return.puml#L73-L75)), 그리고 `207~217행` Behavior View 범위 서술까지 반영**했다. (또한 `그림 5-10` `90행`도 `14:12`에 `"실패는 노드 운영 로그에 남고"`로 정정됨)

1. **UC-01 흐름·컴포넌트 정합**: 기본 흐름(단계 1~13)과 `A1~A3`, `E1~E4`가 `그림 5-9`(반납 확정), `그림 5-10`(파손 점검, `ref`), `그림 5-11`(재투입)으로 분해되어 있고, 각 lifeline(`:컴포넌트`)과 노드 구획(`:대여·반납 노드`, `:후속 처리 노드`, `:후속 작업 큐 브로커`), 브로커 AMQP 메시지 4종이 Structure·Deployment View와 일치한다.
2. **메시지 ↔ Operation 대응**: `그림 5-9·5-10·5-11`의 내부 메시지 26종이 `Component List`([80~94·121~134행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L80-L94))의 operation 이름·인자 수와 일치한다.

다만 **`A2` 지연 통보 시 `recordAbnormalTag` 상태 변경 규칙 충돌·`startReturn` 가드 누락 및 `그림 5-11` `"완료+요청 전"` 최소 경과 시간 누락(Major 2건)**과 **예외 반환 화살표·`230행` 공통 범례 `loop` 누락·가독성(`6pt`+) 등 Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 2 | ① `A2` 지연 통보 시 `recordAbnormalTag`의 `[자전거 상태]` 변경 규칙 충돌(`91행` vs `3장 UC-01 A2`) 및 `startReturn`·`A2` 가드 누락([그림 5-9 33~43행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_return.puml#L33-L43)), ② `그림 5-11` `claimIncompleteJobs`의 `"완료+요청 전"` 작업 최소 경과 시간 기준 누락([123·133행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L123), [그림 5-11](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_recheck.png)) |
| Minor | 5 | ① `그림 5-9` `enqueueJob`·`E1.1~E4` 반환·외부 왕복 메시지 생략 및 `E4` 노트 처리, ② `230행` 공통 범례 `loop = 반복` 누락 및 `232~235행` 자유 서술 압축 검토, ③ `Behavior` 인자 타입·계층 번호 표기 및 `91행` `ConfirmResult(jobId)` 요약 보강, ④ `그림 5-9`(`1932×3313 px`)·`그림 5-10`(`1720×2293 px`) 축소 가독성(`6pt` 미만 우려), ⑤ 서두 `12행` 그림 번호 오기(`5-9·5-8·5-9`) 및 DOCX(`12-11`) 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `2026-12-13 15:08` 초판 기준)

| 이전 지적 (`2026-12-13 15:08`) | 현재 Markdown 및 도식 (`2026-12-13 15:12~15:13`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 #1 높음] `A1` 재배치 거치에 대여 없는 이용자 알림 발송 | [behavior_uc01_return.puml 83~88행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_return.puml#L83-L88)에 `opt ["대여 중"일 때만]` 분기 반영 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 #2 중간] `A2` 이상 태그 기록이 `note`에만 있고 `recordAbnormalTag` 호출 없음 | `38~41행`에 `RT -> TD : recordAbnormalTag(dockId, bikeId, "지연 통보")` 호출 추가. 단 `91행` 상태 변경 설명·`36행` `A2` 가드와 충돌(M1) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [직전 #3 중간] `rentalId` 필수 타입 vs `A1` 빈 값 모순 & `A1` 원장 생성 | `89·122·128행` `RentalId?` 반영 및 `70·73·75행` `[판정 작업] "대기"`·`ConfirmResult(jobId)` 반영(`91행` `ConfirmResult` 요약은 m-3) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 추가] 응답 시간 경계(`233행` 일치), `E4` 상세·`E1.2` 응답·가독성 | `233행`·`76~82행`(키오스크 표시 후 `Ack`) 정리. `E4` 노트 처리·`E1.2` 알림 응답 생략·`그림 5-9` 가독성은 잔존(m-1, m-4) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, UC-01 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ⚠️ | `QA-01` 표시 후 `Ack`·후속 큐 비동기 적재, `QA-02` `startReturn`/`extendLease`/`confirmReturn` 버전 펜싱, `QA-05` `150/32/40초`·`claimIncompleteJobs`·`revertEnqueuedAt` 반영. 단 `그림 5-11` `"완료+요청 전"` 경과 시간 기준 보완 필요(M2) |
| A16 | 3.1 UC-01 → 5.2 Sequence | ⚠️ | `UC-01` 기본 1~13·`A1~A3`·`E1~E4` 모두 포함, 내부 호출 26종 이름·인자 수 일치. 단 `A2` 지연 통보 시 `[자전거 상태]` 불변 규칙(`91행`)과 `startReturn` 가드 정합 필요(M1) |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `ProcessReturn`([329행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L329)), `InspectDamage`·`RecheckInspection`([330행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L330)) 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `ReturnFrontController`(`C3`·`C5`), `LockGW`·`KioskGW`(`C6`), `CameraGW`·`KioskGW`(`C7`), `PushGW`(`C10`), `InspectionQueueGW`·`InspectionFrontController`(`C11a·C11b`), `TransactionDAC`·`ReturnImageDAC`·`EquipmentStatusDAC`(`C12·C14·C16`) 일치 |
| A19 | 전체 ID·명칭 일관성 | ⚠️ | 컴포넌트·인터페이스·operation 표기 일관. 단 서두 `12행` 그림 번호(`5-9·5-8·5-9`) 오기 정정 필요(m-5) |

---

## 3-2. 멘토 코멘트 대조 (UC-01 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-9·5-10·5-11` 최소 톤(`#F7F7F7` 구획) 유지 |
| M13 | 모든 그림에 범례 | ⚠️ | `230행`에 공통 `범례:` 구비. 단 `그림 5-11`에서 사용한 `loop = 반복` 설명 추가 필요(m-2) |
| M15 | 정합성 | ⚠️ | `그림 5-9·5-10·5-11` ↔ `Component List` operation 대응 양호. M1·M2 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `A2` 지연 통보의 `recordAbnormalTag` 상태 변경 충돌 & `startReturn`·`A2` 가드 누락<br>([그림 5-9 33~43행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_return.puml#L33-L43), [91행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L91), [3장 UC-01 A2](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L203)) | **현재**: `그림 5-9` `36~43행`은 `alt [A2: 같은 자전거가 "반납 처리 중"이거나 이미 처리한 통보]` 안에 `opt [인식 시각이 진행 중인 대여의 대여 시각보다 이름 (지연 통보)] RT -> TD : recordAbnormalTag(dockId, bikeId, "지연 통보")`를 추가했고, `40행` 노트에 `"그 대여는 바꾸지 않고 [확인 필요 목록]에... 기록"`이라 적었다. 그러나 `Component List` `91행`의 `recordAbnormalTag` 설명은 여전히 **`"등록된 자전거면 [자전거 상태]를 '확인 필요'로 바꾼다(E1)"`**로만 되어 있고, `startReturn`(`91행`)과 `36행` `A2` 가드 역시 `"이미 처리한 통보"` 외에 이전 통보 처리 이력 없이 늦게 도착한 지연 통보 조건을 명시하지 않았다.<br>**문제**: `91행` 계약대로 `recordAbnormalTag`가 등록 자전거의 `[자전거 상태]`를 `"확인 필요"`로 바꾸면 다른 이용자가 정상 이용 중인 `"대여 중"` 자전거 상태가 훼손되어 **`3장 UC-01 A2`("그 대여를 바꾸지 않고")와 `QA-09 ②`를 위반**한다. 또한 `startReturn`·`A2` 가드에 지연 통보 조건이 빠지면 미처리 지연 통보가 `"대여 중"` 정상 반납 분기(`60행`)로 잘못 들어갈 수 있다.<br>**권장**: ① `91행` `recordAbnormalTag` 설명을 `"E1.2에서는 [확인 필요 목록] 기록과 함께 등록 자전거의 [자전거 상태]를 '확인 필요'로 바꾸고, A2 지연 통보에서는 [자전거 상태]와 진행 중인 대여를 바꾸지 않는다"`로 구분한다. ② `91행` `startReturn`과 `그림 5-9` `36행` `alt [A2]` 가드에 `"또는 지연 통보(인식 시각 < 진행 중 대여 시각)"`와 반환(`ReturnResult`) 의미를 함께 적는다. |
| M2 | `그림 5-11` `claimIncompleteJobs`의 `"완료+요청 전"` 작업 최소 경과 시간 기준 누락<br>([그림 5-11 22~23행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_recheck.puml#L22-L23), [123·133행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L123)) | **현재**: `123행`과 `그림 5-11` `23행` 노트는 `claimIncompleteJobs`의 대상 조건을 **`"투입 시각 기준(처음 40초, 재투입 뒤 60초)이 지난 작업, 곧 '대기' 작업과 알림 상태 '요청 전'인 '완료' 작업"`**으로 적고, `"요청 전"`인 `"완료"` 작업에 최소 경과 시간(예: 결과 커밋 뒤 10초)을 두지 않았다.<br>**문제**: 정상 `A3` 흐름(`그림 5-10` `75~89행`)에서 결과 커밋 뒤 `1~2초` 동안 키오스크 표시·정비 알림을 보내고 `updateNotificationState("요청함")`을 부르기 직전 `5초` 주기에 걸리면, 정상 처리 중인 작업까지 불필요하게 재투입된다(`장비 감시 노드` `166행`은 `"10초 넘게 '요청 전'"` 기준을 둠).<br>**권장**: `123·133행`과 `그림 5-11` `23행` 노트에 `"알림 상태 '요청 전'인 '완료' 작업(결과 커밋 뒤 최소 10초 경과)"`를 명시한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | `그림 5-9·5-10` 예외·적재 반환 화살표 및 `E4` 노트 처리<br>([그림 5-9](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_return.puml#L46-L119), [그림 5-10](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_inspect.puml#L49-L88)) | **현재**: ① `그림 5-9` `92행` `RT ->> QG : enqueueJob`은 `89행`에 반환 `: EnqueueResult`가 있으나 응답 점선이 없고(`그림 5-11` `26~28행`은 동기+`EnqueueResult`), `E1.1`(`46행`)·`E2`(`98~99행`)·`E3`(`105·116·118~119행`)·`E1.2`(`57행`)에서 일부 `WorkResult`·`DisplayResult`·`AcceptResult` 및 `KG->KS`/`NG->PUSH` 왕복이 생략됨. ② `E4`(`그림 5-9` `89~91행`, `그림 5-10` `71~73·86~88행`)와 `3초/재촬영`(`그림 5-10` `49~55행`) 재시도 동작이 메시지 대신 노트로만 표기됨(`79~80행` 표시 실패 시 `ReturnResult` 유지 연결도 간접적임).<br>**권장**: `enqueueJob` 응답/비동기 사유, `E4` 표시 실패가 `ReturnResult`를 막지 않음, `E1.2` 알림 응답 위주로 보완 검토. |
| m-2 | `230행` 공통 범례 `loop` 누락 & 자유 서술 문단<br>([230·232~235행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L230), [기준 19·194행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: ① `230행` 범례는 `alt·opt = 조건 분기`만 적고 `그림 5-11`에 사용한 **`loop = 반복`** 설명이 빠짐(`252·270행`에는 있음). ② `232~235행` `4장 결정` 설명 문단은 양식(`제시된 Diagram 및 표 양식만 작성`)상 압축 여부 판단 대상.<br>**권장**: `230행` 범례에 `loop = 반복` 추가, 자유 서술 압축은 5.2 전체 방침에 맞춰 결정. |
| m-3 | `Behavior` 인자 타입·계층 번호 표기 & `ConfirmResult`/`enqueueJob` 명세<br>([89·91·128행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L89), [기준 128·197행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)) | **현재**: ① 세 시퀀스 모두 순차 번호(`1, 2, 3…`)만 쓰고 인자 `: Type`과 계층 번호(`1.0, 1.1`)는 생략함(5장 미결 기준). ② `91행` `confirmReturn`/`confirmRedeployDocking` 반환 `ConfirmResult`에 `jobId` 포함 요약이 없고(`그림 5-9` `75행`만 있음), `enqueueJob`/`requeueJob`의 큐 구현 용어(`89·128행`) 정비 검토 가능.<br>**권장**: `ConfirmResult(jobId)` 요약 보완 및 5장 전체 표기 방침 통일. |
| m-4 | `그림 5-9·5-10` 축소 가독성(`6pt` 미만 우려)<br>([그림 5-9](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_return.png), [그림 5-10](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_inspect.png), [기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)) | **현재**: `그림 5-9`는 `1932×3313 px`(lifeline 14개), `그림 5-10`은 `1720×2293 px`로 세로 A4 본문 폭(`~16cm`)이나 한 페이지 높이에 맞춰 축소하면 메시지 글자가 `6pt` 미만(약 `3~4.5pt`)으로 작아질 수 있음.<br>**권장**: Word 삽입 시 가로 페이지·확대 배치 또는 분기 분할(예: `E1~E3` 예외 분리)로 `6pt`+ 확보 확인. |
| m-5 | 서두 `12행` 그림 번호 오기(연관) & 제출 DOCX 확인<br>([12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L12)) | **현재**: 본문 `220~230행`은 `그림 5-9·5-10·5-11`로 정확하나 서두 표 `12행`에 이전 번호 `그림 5-9·5-8·5-9`가 남아 있음(`10행` 포함). 제출 DOCX(`12-11`)는 `❓ 확인 불가`.<br>**권장**: `12행` → `그림 5-9·5-10·5-11` 정정(`10행` 함께 정정) 후 DOCX 동기화 확인. |

---

## 7. 팀 협의가 필요한 사항

1. **5.2 `Behavior` 인자 `: Type`·계층 번호·`4장 결정` 설명 문단 방침 (`m-2`, `m-3`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)의 표기 기준(`1.1 op(arg: Type): ReturnType`)과 자유 서술 최소화를 5.2 전체에 어디까지 맞출지 확정.
2. **`그림 5-9` 출력 크기·분할 여부 (`m-4`)**: `1932×3313 px` 이미지를 가로 확대 배치로 둘지, `E1~E3` 예외를 별도 그림으로 나눌지 Word 레이아웃에서 결정.

---

## 8. 체크리스트

- [x] `UC-01` 기본 1~13·`A1~A3`·`E1~E4` 흐름(`그림 5-9·5-10·5-11`), `A1` 이용자 알림 분리, `RentalId?` 통일, `A1` 원장 생성 및 26종 호출 시그니처 일치 완료
- [ ] **Major M1**: `91행` `recordAbnormalTag`에서 `E1.2` vs `A2` 지연 통보 상태 변경 구분 및 `startReturn`·`그림 5-9` `36행` `A2` 가드 조건 보완
- [ ] **Major M2**: `123·133행` 및 `그림 5-11` `23행` `"완료+요청 전"` 작업 최소 경과 시간(예: `10초`) 명시
- [ ] `m-1~m-5`: `230행` 범례 `loop = 반복` 추가, `enqueueJob`/`E1.2`/`E4` 메시지 보완, `91행` `ConfirmResult(jobId)` 요약, `그림 5-9·5-10` `6pt`+ 가독성 및 `12행` 그림 번호·DOCX 확인