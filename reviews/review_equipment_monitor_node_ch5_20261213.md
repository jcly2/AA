# 5장 장비 감시 노드 리뷰 (`2026-12-13 14:24` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 14:24`), 서두 [1~51행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L1-L51), `장비 감시 노드` Structure View 및 Component List [140~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L140-L174), `UC-03` Behavior [238~247행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L238-L247)
- **대상 도식**:
  - Structure View: [ch5_structure_monitor_simple.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_monitor_simple.png) (`그림 5-5`, `12-12 23:42`, `3196×1944`), [ch5_structure_monitor_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_monitor_strict.png) (`그림 5-6`, `12-12 23:40`, `3592×2776`), 생성 스크립트 [gen_ch5_structure.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_structure.py)
  - 연관 Behavior·Deployment View: [behavior_uc03_monitor.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png) (`그림 5-13`, `12-13 14:25`, `1725×3627`, 원본 [behavior_uc03_monitor.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml)), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `12-12 23:35`)
- **교차 확인**: 2장 External Entity·Interface([system_overview.md](file:///C:/Workspace/AA_git/report/02-System_Overview/system_overview.md)), 3장 `UC-03·QA-04`([architectural_driver.md](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L217-L225)), 4장 `QA-04·노드 구성 종합`([architectural_design_decision.md](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L660-L861)), 5장 `Deployment Model·Specification`([284~343행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L284-L343))
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 14:18`), [review_qa04_20261212.md](file:///C:/Workspace/AA_git/reviews/review_qa04_20261212.md)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 14:24` 수정본은 직전 리뷰(`14:18`)에서 제기된 **`A1/E1/A2`·`A3` 알림 실패(`E3`) 시 `"요청 전"` 유지 → `5초` 재처리 `loop` 추가([그림 5-13](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png)), `renewZoneLease` 3초 갱신·조건부 인수 명세([171행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L171)), 재조회 세대 검증 주석까지 반영**했다.

1. **Structure Model (`그림 5-5·5-6`)**: 5개 컴포넌트(`BL 1` 복합 컴포넌트 `MonitorEquipment` + 내부 부품 `ScheduleCheck`·`JudgeFault`·`RecheckDevice`, `GW 2`, `DAC 2`), 3개 `«layer»` package(`business logic`, `system access`, `data access`)와 단방향 `Depends-on` 의존, 외부 경계 인터페이스 4개 분리, Strict 버전의 `p`/`r` Port(Delegation 포함) 및 외부 통신 Port stereotype·상대 수(`«TCP» [*]`, `«HTTPS» [1]`, `«SQL» [1]`), `{3}` 표기가 작성 기준과 일치한다.
2. **Component List ([164~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L164-L174)) & Deployment 연결**: 5열 형식, `MonitorEquipment` 내부 부품 인터페이스(`IQueryResult`, `IRecheck`) 소속 명시, ISP 분리(`ICheckAssignment`/`IEquipmentStatusRecord`/`IAbnormalDevice`), 모든 operation 인자·반환 타입 표기, `"대여·반납 노드와 같음"` 컴포넌트(`PushGW`·`EquipmentStatusDAC`·`TransactionDAC`) 실체 존재, `그림 5-13` 메시지 및 [Deployment Specification](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L331)(`MonitorEquipment`)과의 1:1 일치가 확인되었다.

다만 **후속 재처리(`E3` `5초` 재시도)의 `A2` 예약 취소 알림 연계·`4장` 대여소 단위 알림 묶음 누락과 `leaseEpoch` 펜싱 반환값/3초 갱신 인계 경계 측면의 Major 2건**, 그리고 **범례 Port 목록 오기·도식 선 교차/`6pt`+ 가독성·Component List 세밀도 등 Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 2 | ① `E3` `5초` 재처리의 `A2` 예약 취소 이용자 알림(`reservationId`) 추적 단절 및 지역 단절 관제 알림 대여소 묶음(`4장 754행`) 누락([166·172·174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166), `그림 5-13`), ② `IEquipmentStatusRecord`/`ICheckAssignment` 쓰기 반환 타입(`void`)으로 인한 `거래 DB`·알림 오반영 위험 및 `ScheduleCheck` 3초 `lease` 갱신 시 즉각 `rebuildRecheck` 경계 누락([166·171~172·174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166), `그림 5-13`) |
| Minor | 5 | ① `152행` `그림 5-6` 범례 Port 목록(`rCheckAssignment·rAbnormalDevice`)·`ScheduleCheck→IRecheck` 누락 정정, ② `그림 5-5` 직각선 교차 8곳(`jumpStyle=arc` 없음)·`그림 5-6` 축소 가독성(`6pt` 미만 우려)/라벨 근접/`{…}` 한도 미표기, ③ 양식 자유 서술 최소화 기준 대비 `설계 기법`·`Multiplicity`·`UC-03` 설명 문단 정리([154~160·244~247행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L154-L160)), ④ `Component List` `"계속"` 인자 규약·`CancelledReservations` 필드·부품 간 메모리 전달 명세·빈 앞 열([166~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166-L174)), ⑤ `Strict` 내부 Port `[n]`·`Behavior` 인자 타입·`그림 5-13` 세부 표기 및 DOCX(`12-11`) 동기화 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `14:18` 초판 · `review_qa04_20261212.md` 기준)

| 이전 지적 (`12-12 QA-04` / `12-13 14:18` 초판) | 현재 Markdown 및 도식 (`2026-12-13 14:24`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [`14:18` #1 높음] 알림 실패에도 `updateFollowUpState("요청함")` 갱신·복구(`A3`) 실패 분기 부재 | [behavior_uc03_monitor.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L64-L68) `A3`(`64~68행`)과 `A1/E1/A2`(`106~111행`)에 `alt [접수 응답을 받음]` / `else [E3]` 반영 및 `108행` 가정 11 노트 추가 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [`14:18` #2 중간] `JudgeFault` `5초` 재처리 동작의 시퀀스 실행 흐름 부재 | [behavior_uc03_monitor.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L123-L134)에 `loop [5초마다]`(`listPendingFollowUps` → `changeServiceStatus` → `sendNotification` → `updateFollowUpState`) 추가 완료(단 `A2` `CancelledReservations` 재전송 연계·알림 묶음은 M1) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [`14:18` #3 중간] `Simplified` 선 교차 & `Strict` 축소 가독성 | `ch5_structure_monitor_simple.png`(`12-12 23:42`)·`strict.png`(`12-12 23:40`) 미재생성(Minor m-2 유지) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [`14:18` #4] `renewZoneLease` 인수/갱신 의미·재조회 세대 검증 | `171행` 및 `그림 5-13` `28·83행` 노트에 `"3초마다 갱신·만료 구간 조건부 인수·세대 증가"`와 `"재조회 결과 쓰기도 같은 세대 검증"` 추가 완료(단 `void` 반환 펜싱·3초 스케줄러 즉각 재구성은 M2) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [`12-12 QA-04` M1~M3] `recordCheckResult` `opt` 가드, `leaseEpoch` 전파·`A3` `"요청 전"`, `500건` `dockIds` 묶음, `rebuildRecheck` | `157·168·171~174행`과 `그림 5-5·5-6·5-13`에 모두 반영 완료(`12-12` 반영 결과대로 해소) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, 장비 감시 노드 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ⚠️ | `QA-04 DA #2`의 `200초/30초×2/60초`, `3대(2+1, 여유 1.5% → 4대 조건)`, `10초 lease`, `completeCycle`, `연결 상한 10`, `dockIds` 대여소 묶음이 `그림 5-5·5-6·5-13·5-17`에 반영. 단 `4장 754행` **통신 단절 관제 알림 대여소 묶음(`500곳분`)**과 **3초 갱신 인계 시 즉각 재조회 재구성** 경계 보완 필요(M1·M2) |
| A16 | 3.1 UC-03 → 5.2 Sequence | ⚠️ | `그림 5-13`이 `UC-03` 기본 흐름·`A1~A3`·`E1~E3`와 `1~55` 메시지·외부 인터페이스 문구를 포괄하고 `Component List`([166~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166-L174))와 operation명·인자 수 일치. 단 `E3` 5초 재처리의 `A2` 취소 예약 알림 연계 보완 필요(M1) |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `장비 감시 노드 [3]`의 `MonitorEquipment`(`ScheduleCheck`·`JudgeFault`·`RecheckDevice`)가 `그림 5-5·5-6` ↔ `Component List` ↔ `그림 5-17` `«artifact»` ↔ `Deployment Spec`([331행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L331))에서 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `StatusQueryGW` `«TCP» [*]`(`C8`), `PushGW` `«HTTPS» [1]`(`C10`), `TransactionDAC` `«SQL» [1]`(`C12`), `EquipmentStatusDAC` `«SQL» [1]`(`C14`)이 [297·299·302·304·319행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L297) 및 `그림 5-17`과 일치 |
| A19 | 전체 ID·명칭 일관성 | ⚠️ | 컴포넌트·인터페이스·operation 영문 표기 및 서두 표 `11행`([그림 5-5·5-6·5-13](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L11)) 일치. 단 `152행` `그림 5-6` 범례 Port 목록에 `rCheckAssignment`·`rAbnormalDevice` 누락 정정 필요(m-1) |

---

## 3-2. 멘토 코멘트 대조 (장비 감시 노드 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-5·5-6` 흑백 단색, `그림 5-13` 최소 톤 유지 |
| M13 | 모든 그림에 범례 | ⚠️ | `그림 5-5·5-6·5-13` 모두 `범례:` 구비. 단 `152행` 범례의 `MonitorEquipment` 바깥 Port 목록(`rCheckAssignment·rAbnormalDevice`)과 `ScheduleCheck→IRecheck` 누락 정정 필요(m-1) |
| M15 | 정합성 | ⚠️ | 5개 컴포넌트·3개 부품이 구조·시퀀스·배포 간 일치. M1·M2의 재처리·알림 묶음·lease 경계 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `E3` `5초` 재처리의 `A2` 예약 취소 알림 추적 단절 & 통신 단절 관제 알림 대여소 묶음(`4장 754행`) 누락<br>([166·172·174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166), [그림 5-13](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png)) | **현재**: ① `그림 5-13` `123~134행`의 `loop [5초마다]`는 `listPendingFollowUps(zone, 10초)`로 `(장치, 판정, 판정 시각)`만 받고([125행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L125)), `changeServiceStatus` 반환값(`CancelledReservations`) 없이 `sendNotification(수신자, 알림 내용, notificationKey)` 한 줄만 두었다(`NG -> PUSH`도 생략). ② `4장 754행`은 지역 단절(`2만 대`)의 푸시 폭주·관제 스팸을 막기 위해 **"통신 단절 관제 알림은 대여소 단위로 묶는다(키: 대여소 ID, 첫 판정 시각), 2만 대 단절도 알림은 500곳분"**으로 정했고 `IDockService`([174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L174))에는 `대여소별 dockIds 묶음`을 넣었으나, 5장 본문·`Component List`에는 알림 묶음 규칙이 없고 `그림 5-13` `129행` 노트도 키를 `알림키((장치 ID, 판정 시각), 예약 ID)`로만 적었다.<br>**문제**: ① `changeServiceStatus`(`93행`)로 예약을 취소하고 관제 알림(`96행`)을 마친 뒤 `A2` 이용자 알림(`101행`) 직전에 노드가 멈추거나 `PushGW`가 실패하면, `5초` 재처리 때 `changeServiceStatus`가 `"이미 같은 상태인 거치대는 건너뛰고"`(`94행`) 동작을 하므로 취소된 `reservationId`·이용자 정보를 다시 받지 못해 **`A2` 이용자 알림이 빠질 수 있다.** ② `5장`만 보면 지역 단절 시 관제 알림이 `500건`이 아니라 `2만 건` 나가는 것처럼 보여 `4장 754행`과 어긋난다.<br>**권장**: ① `172·174행`과 `그림 5-13` `125~130행`에 재처리 시 이미 같은 상태인 거치대라도 `judgedAt` 기준 취소된 예약을 `CancelledReservations`로 돌려주거나 `listPendingFollowUps`가 미알림 취소 예약을 포함해 `A2` 이용자 알림까지 재요청함을 명시한다(`NG -> PUSH` 또는 생략 근거 일치). ② `166행`(`JudgeFault`)과 `그림 5-13` `96·129행` 노트에 `4장 754행`의 **통신 단절 관제 알림 대여소 단위 묶음(`500곳분`, 키: `(대여소 ID, 첫 판정 시각)`)**을 반영한다. |
| M2 | `leaseEpoch` 쓰기 반환 타입(`void`)으로 인한 `거래 DB`·알림 오반영 위험 & `3초` `renewZoneLease` 시 즉각 재조회 재구성 경계 누락<br>([166·171~172·174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166), [그림 5-13](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png)) | **현재**: ① `157·172행`은 `"모든 쓰기는 그 구간 lease의 소유 노드·세대가 맞을 때만 커밋된다(QA-04)"`고 했으나 `ICheckAssignment`(`completeCycle`, `markIncomplete`)와 `IEquipmentStatusRecord`(`recordCheckResult`, `recordJudgement`, `updateFollowUpState`)의 반환 타입이 모두 `void`다(`대여·반납` `ConfirmResult`/`WorkResult`, `후속 처리` `ApplyResult`와 다름). ② `166행` 마지막 줄은 `"RecheckDevice의 30·60초 재조회와 JudgeFault의 5초 후속 처리 재처리는 노드 안 스케줄러가 부른다"`고만 적어 **`ScheduleCheck`의 `3초` 구간 `lease` 갱신 호출 주체**를 빠뜨렸고, `그림 5-13` `26~34행`은 `renewZoneLease`와 `opt [새로 넘겨받은 구간이 있음] rebuildRecheck(zones)`를 **`200초` `runCheckCycle` 흐름 안에만** 그렸다.<br>**문제**: ① `거래 DB`(`IDockService.changeServiceStatus`, `174행`)는 `장비 상태 DB`의 `leaseEpoch`를 검사하지 않으므로, 반환값이 `void`면 `recordJudgement`가 구 세대라 커밋되지 않은 뒤에도 구 노드가 `changeServiceStatus`(새 노드가 복구한 거치대를 구 결과로 다시 중지)와 `sendNotification`을 부르는 것을 계약으로 막지 못한다. ② 구간 인계가 `200초` 주기 사이(`3초` 갱신)에서 일어날 때 `runCheckCycle`까지 기다리면 재조회 큐 재구성이 최대 `200초` 늦어져 `4장 QA-04`의 `최악 4.7분 < 5분`(`10초 lease + 1~2초 재구성`)이 깨진다.<br>**권장**: ① `171~172행` 세대 검증 쓰기 operation의 반환 타입을 `CommitResult`(또는 `boolean`)로 두고, `그림 5-13`에 `"세대 불일치로 커밋되지 않으면 서비스 조정·알림·재조회 등록을 실행하지 않고, renewZoneLease에서 잃은 구간의 로컬 재조회·상태 캐시는 비운다"`를 명시한다. ② `166행` 마지막 문장에 **`ScheduleCheck의 3초 구간 lease 갱신`**을 더하고, `"새 구간을 인계받으면 3초 lease 갱신 직후 즉시 rebuildRecheck(zones)를 부른다"`를 `166·171행`과 `그림 5-13` `28행` 노트에 명시한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | `그림 5-6` 범례 Port 나열 누락 & `ScheduleCheck→IRecheck` 누락<br>([152행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L152), [그림 5-6](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_monitor_strict.png)) | **현재**: `152행`은 `MonitorEquipment` 바깥 Port를 `(pCheckCycle·rStatusQuery·rEquipmentStatusRecord·rDockService·rNotification)` 5개만 나열하고 `JudgeFault`만 `rRecheck`를 부른다고 적음. 실제 `그림 5-6`에는 **`rCheckAssignment`·`rAbnormalDevice`까지 7개 Port**가 있으며 **`ScheduleCheck`도 `rRecheck`로 `IRecheck`를 부름**.<br>**권장**: `152행` Port 목록에 `rCheckAssignment·rAbnormalDevice`를 추가하고 `"ScheduleCheck·JudgeFault는 rRecheck로 RecheckDevice의 IRecheck를 부른다"`로 정정. |
| m-2 | `그림 5-5·5-6` 선 교차(`jumpStyle=arc` 없음)·축소 가독성(`6pt`+)·`{…}` 한도 미표기<br>([그림 5-5](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_monitor_simple.png), [그림 5-6](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_monitor_strict.png)) | **현재**: ① `그림 5-5`(`12-12 23:42`)는 `MonitorEquipment` 아래에서 직각선 8곳이 넘기 표시(`jumpStyle=arc`, [기준](file:///C:/Workspace/AA_git/guides/review_guide.md#L234)) 없이 교차함. ② `그림 5-6`(`3592×2776 px`)은 세로 A4 폭에 축소하면 글자가 `6pt` 미만(약 `4.4pt`)이 될 수 있고([기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)), `RecheckDevice` 위쪽 `rQueryResult: IQueryResult` 텍스트가 인접 수직선과 매우 가깝게 닿음. ③ `StatusQueryGW {3}`·`EquipmentStatusDAC {3}`에 핵심 한도(`300Mbps`, `3초 갱신·10초 lease`)가 미표기.<br>**권장**: `gen_ch5_structure.py`에서 부품·하단 배치 조정으로 장거리 교차 축소 또는 `jumpStyle=arc` 적용, `{…}` 한도 보완, 가로 페이지/폰트 확대로 `6pt`+ 확보. |
| m-3 | 양식 자유 서술 최소화 기준 대비 설명 문단<br>([154~160·244~247행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L154-L160), [기준 19·194행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: 양식 5장 지침(`제시된 Diagram 및 표 양식만 작성`) 대비 `설계 기법` 4개 bullet과 `Multiplicity` 6줄, `UC-03` 설명이 길며, `4장 696·711·713·741행`의 Tactic명(`Heartbeat`, `Reconfiguration`, `State Resynchronization`, `Time stamp`) 연결이 일부 생략됨.<br>**권장**: 5.1 전체 방침(압축 여부)에 맞춰 정리하고, Tactic명은 `4장`과 통일. |
| m-4 | `Component List` `"계속"` 인자·`CancelledReservations`·메모리 전달·빈 앞 열<br>([166~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166-L174)) | **현재**: ① `그림 5-13` `112행`이 `registerRecheck(deviceId, 60초, 계속)`을 넘기나 `168행` 타입은 `count: int`여서 `"계속"`의 정수 규약(예: `0` 또는 `-1`)이 없음. ② `IDockService.changeServiceStatus` 반환 `CancelledReservations`([174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L174))에 이용자 알림에 필요한 `reservationId·userId` 포함 요약이 없음. ③ `157행`은 `ScheduleCheck·RecheckDevice`가 읽은 직전 상태를 `JudgeFault`가 판정에 쓴다고 하나, `notifyStatus`/`notifyTimeout`(`167행`)에는 해당 인자가 없고 부품 간 메모리 공유 명시가 빠짐. ④ `167~168·172~173행` 앞 세 열 공백은 분할 인쇄 시 소속 확인 필요.<br>**권장**: `count` 무기한 값 규약·`CancelledReservations` 필드 요약·`MonitorEquipment` 내부 상태 공유(또는 인자) 보완, `그림 5-5·5-6`의 `"넘겨받은 구간 큐 재구성"`도 `"재조회 대상 재구성"`과 일치 검토. |
| m-5 | `Strict` 내부 Port `[n]`·`Behavior` 인자 타입·`그림 5-13` 세부 표기 & DOCX 확인<br>([그림 5-13](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png), [기준 128·190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)) | **현재**: ① `Strict` 노드 안 Port `[n]`과 Sequence 인자 `: Type`·반환값 표기는 5장 미결 기준([190·197행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L190))에 따라 일괄 결정 필요. ② `그림 5-13`에서 `59행` `A3` `changeServiceStatus("정상")` 반환(`-->`) 생략, `82행` `notifyStatus 또는 notifyTimeout` 인자 생략, `97행` `"장비 고장"` 옆 `"또는 통신 단절"` 병기 보완 여지. ③ 서두 `11행`(`5-5·5-6·5-13`)은 정확하나 `10·12행`에 그림 번호 오기 잔존. 제출 DOCX(`12-11`)는 `❓ 확인 불가`.<br>**권장**: 5장 공통 표기 방침 확정 시 일괄 반영 및 DOCX 동기화 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **`E3` 5초 재처리의 `A2` 취소 예약 재전달 방법 (Major M1)**:
   - **선택지 A (권장)**: `changeServiceStatus`가 이미 `"대여·반납 중지"`인 거치대라도 해당 `judgedAt`에 취소한 예약 목록(`CancelledReservations`)을 함께 돌려주도록 명세해, `126~128행`의 `5초` 재처리가 관제·이용자 알림 모두를 누락 없이 재시도한다.
   - **선택지 B**: `listPendingFollowUps`가 `DeviceList`에 취소 예약 ID·이용자 ID를 함께 반환하도록 `EquipmentStatusDAC` 저장 범위를 넓힌다(단, 거래 DB 상태를 장비 상태 DB에 복제해야 하므로 A보다 결합이 큼).
2. **5.1 자유 서술 압축·`Strict` 내부 Port `[n]`·Behavior 인자 타입 표기 (`m-3`, `m-5`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L186-L194)의 미결 기준을 5장 전체 방침으로 확정.

---

## 8. 체크리스트

- [x] `장비 감시 노드` Structure View(`그림 5-5·5-6`) 5개 컴포넌트(내부 부품 3개 포함), 3개 Layer, Port·stereotype·`[n]`, `Component List` 5열 형식 완비
- [x] `14:25` 반영 완료: `A1/E1/A2`·`A3` 알림 실패(`E3`) 시 `"요청 전"` 유지, `loop [5초마다]` 재처리 추가, `renewZoneLease` 3초·조건부 인수 명세, 재조회 세대 검증 노트
- [ ] **Major M1**: `E3` `5초` 재처리의 `A2` `CancelledReservations` 알림 연계 명시 및 `4장 754행` 통신 단절 관제 알림 대여소 묶음(`500곳분`, 키: `대여소 ID, 첫 판정 시각`) 5장 반영
- [ ] **Major M2**: `IEquipmentStatusRecord`/`ICheckAssignment` `leaseEpoch` 쓰기 반환 타입(`CommitResult`) 및 실패 중단 규칙 명시, `ScheduleCheck` 3초 `lease` 갱신 주체(노드 안 스케줄러)와 인계 직후 즉각 `rebuildRecheck` 명시
- [ ] `m-1~m-5`: `152행` `그림 5-6` 범례 Port 나열(`rCheckAssignment·rAbnormalDevice`)·`ScheduleCheck→IRecheck` 정정, `그림 5-5·5-6` 선 교차/`6pt`+ 가독성/`{…}` 보완, `count` 무기한 규약·`CancelledReservations` 요약·내부 메모리 공유 명시, DOCX 동기화 확인
