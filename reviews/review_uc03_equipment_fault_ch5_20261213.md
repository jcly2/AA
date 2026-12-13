# 5장 UC-03 장비 고장 감지 리뷰 (`2026-12-13 15:48` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 15:48`), `UC-03 장비 고장 감지` [250~259행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L250-L259), 관련 `Component List`([90·166~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166-L174))
- **대상 도식**:
  - `그림 5-13`: [behavior_uc03_monitor.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png) (`12-13 15:48`, `1706×3930`, 원본 [behavior_uc03_monitor.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml))
  - 연관 Structure·Deployment View: [ch5_structure_monitor_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_monitor_strict.png) (`그림 5-6`), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `C8·C10·C12·C14`)
- **교차 확인**: 3장 `UC-03 장비 고장 감지`([architectural_driver.md 217~225행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L217-L225)), 4장 `QA-04`([architectural_design_decision.md 660~861행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L660-L861))
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 15:45`), [review_equipment_monitor_node_ch5_20261213.md](file:///C:/Workspace/AA_git/reviews/review_equipment_monitor_node_ch5_20261213.md)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 15:48` 수정본은 직전 초판(`15:45`) 반영 작업으로 **`renewZoneLease` 3초 `loop` 분리([24~34행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L24-L34)), `CommitResult` 반환 추가(`61·96행`), `registerRecheck(deviceId, 60초, 0)`(`118행` ↔ `168행` `count 0`), `5초` 재처리의 `CancelledReservations` 반환(`134행`), 그리고 `166행`의 동일 노드 내부 `lease` 세대 사용 근거**를 추가했다.

1. **UC-03 흐름·컴포넌트 정합**: 기본 흐름(단계 1~5)과 `A1~A3`, `E1~E3`가 `:장비 감시 노드` 구획과 lifeline(`:MonitorEquipment/ScheduleCheck`, `RecheckDevice`, `JudgeFault`, `StatusQueryGW`, `EquipmentStatusDAC`, `TransactionDAC`, `PushGW`) 안에서 Structure·Deployment View(`C8·C10·C12·C14`)와 대응된다.
2. **메시지 ↔ Operation 대응**: `그림 5-13`의 내부 호출 operation 18종(단, `86행` 병기 1곳 제외)과 외부 장치·푸시 메시지들이 `Component List`([90·166~174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166-L174)) 및 2장 External Interface와 이름·인자 수 모두 일치한다.

다만 **`거래 DB` `changeServiceStatus`의 `judgedAt` 역전 방지 조건 누락 및 통신 단절 대여소 알림 묶음과 `PushGW.INotification` 계약 충돌(Major 2건)**과 **`30초` 재조회 주석 위임·주기 완료/중첩 기준·축소 가독성(`6pt`+) 등 Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 2 | ① `IDockService.changeServiceStatus`에 `judgedAt` 역전 방지(`judgedAt >= lastJudgedAt`) 조건이 빠져 장기 정지 구 노드가 복구 후 거치대를 다시 중지로 덮어쓸 위험([174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L174), `97·99행`), ② 통신 단절 대여소 알림 묶음(`102행`)과 `PushGW.INotification` 중복 제거·3인자 계약([90행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L90)) 충돌 및 `5초` 재처리 알림 통합 표현(`135행`) |
| Minor | 5 | ① `83~88행` `30초` 재조회 `loop` 주석 위임(`notifyStatus 또는 notifyTimeout`) & 구간 상실 시 로컬 캐시 정리 누락([166행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166)), ② `200초` 주기 중첩·`completeCycle`/`markIncomplete` 완료 판정 시점 구체화(`41·122~126행`), ③ `63·69·103·113·139행` 반환 점선 및 `"통신 단절"` 문구 일관성, ④ `Behavior` 인자 `: Type`·계층 번호 & `256~259행` 자유 서술 압축 검토, ⑤ `그림 5-13`(`1706×3930 px`) 축소 가독성(`6pt` 미만 우려) 및 DOCX(`12-11`) 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `2026-12-13 15:45` 초판 기준)

| 이전 지적 (`2026-12-13 15:45`) | 현재 Markdown 및 도식 (`2026-12-13 15:48`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 #1 높음] `leaseEpoch` 비동기 결과·`JudgeFault` 전달 부재 | [166행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166)에 `"장치 응답은 조회를 보낸 노드로만 돌아오므로 응답마다 세대를 싣지 않는다. 세대를 검증하는 쓰기에는 이 노드가 renewZoneLease로 받은 현재 세대를 쓴다"`로 동일 노드 처리 근거 추가(단 구간 상실 시 로컬 상태 정리는 Minor m-1) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [직전 #2 높음] 별도 `거래 DB` 조치가 `lease` 검증에 의해 펜싱되지 않음 | `61·96~97행`에 `CommitResult` 확인과 `"확인 뒤 lease를 잃어도 멱등한 반복"` 노트 추가. 단 **`judgedAt` 단조 증가 조건**이 `174행`·`99행`에 없어 복구(`A3`) 뒤 구 노드의 `"중지"` 역전을 못 막음(M1) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [직전 #3 중간] 통신 단절 알림 묶음 vs `INotification` 계약 충돌 | `102행` 노트가 `"대상 목록에 더한다"`고 적었으나 `90행`(`PushGW` 중복 제거, 3인자)과 충돌 및 `135행` 재처리 통합 표현 잔존(M2) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [직전 #4 중간] `30초` 재조회 `loop` 판정의 주석 위임 | `83~88행` 미수정(Minor m-1) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [직전 #5 낮음] 점검 주기 중복·`completeCycle`/`markIncomplete` 기준 | `36~46·122~126행` 미수정(Minor m-2) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, UC-03 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ⚠️ | `QA-04 DA #2` `3초 renewZoneLease`·`rebuildRecheck`·`200초/30초×2/60초`·`opt` DB 절감·`dockIds` 묶음 반영. 단 `거래 DB` `judgedAt` 역전 방지(`M1`) 및 대여소 알림 묶음과 `PushGW` 계약(`M2`) 보완 필요 |
| A16 | 3.1 UC-03 → 5.2 Sequence | ⚠️ | `UC-03` 기본 1~5·`A1~A3`·`E1~E3` 모두 포함, 내부 호출 18종(86행 통합 제외) 및 외부 메시지 일치. `M2`의 대여소 알림 묶음·재처리 알림 분리 및 `m-1` 재조회 분기 보완 필요 |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `MonitorEquipment`([331행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L331)) 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `StatusQueryGW`(`C8`), `PushGW`(`C10`), `TransactionDAC`(`C12`), `EquipmentStatusDAC`(`C14`) 일치 |
| A19 | 전체 ID·명칭 일관성 | ✅ | 컴포넌트·인터페이스·operation 표기 및 `count 0`(`118행` ↔ `168행`) 일치 |

---

## 3-2. 멘토 코멘트 대조 (UC-03 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-13` 최소 톤(`#F7F7F7` 구획) 유지 |
| M13 | 모든 그림에 범례 | ✅ | `254행`에 `범례: 그림 5-9와 같다. loop = 반복...` 구비 |
| M15 | 정합성 | ⚠️ | 구조·시퀀스·배포 간 컴포넌트 일치. M1·M2 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `거래 DB` `changeServiceStatus`의 `judgedAt` 역전 방지 조건 누락<br>([174행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L174), [그림 5-13 95~100행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L95-L100)) | **현재**: `97행` 노트는 `recordJudgement`의 `CommitResult` 확인 뒤 `lease`를 잃더라도 `"판정 커밋의 '요청 전'이 조치 기록 역할을 하므로... 뒤의 조치는 같은 판정의 멱등한 반복"`이라고 설명한다. 그러나 `174행` `IDockService.changeServiceStatus(dockIds, serviceStatus, judgedAt)`와 `99행` 노트는 **`"이미 같은 상태인 거치대는 건너뛰고"`**만 적고 **`judgedAt` 선후 비교 조건**을 두지 않았다.<br>**문제**: 노드 1이 `recordJudgement("통신 단절", t=0)` 커밋 직후 길게 멈춘 사이, lease를 넘겨받은 노드 2가 조치를 마치고 통신 회복 뒤 `A3` 복구 판정(`recordJudgement("정상", t=180초)` + `changeServiceStatus("정상", t=180초)`)까지 반영한 다음 노드 1이 깨어나 `changeServiceStatus("대여·반납 중지", t=0)`를 호출하면, 거치대가 이미 `"정상"`이라 `"이미 같은 상태"` 조건을 통과해 **과거 판정이 최신 `"정상"` 복구를 다시 `"중지"`로 덮어쓴다.**<br>**권장**: `174행` `IDockService`와 `99행` 노트에 **"거래 DB는 거치대별 마지막 판정 시각(`lastJudgedAt`)을 함께 기록해 `judgedAt >= lastJudgedAt`일 때만 반영한다"**를 명시한다(시그니처에 이미 `judgedAt`이 있어 인자 추가 불필요). |
| M2 | 통신 단절 대여소 알림 묶음과 `PushGW.INotification` 계약 충돌 & `5초` 재처리 통합 표현<br>([90·166·170행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L90), [그림 5-13 101~105·135~137행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L101-L137)) | **현재**: ① `102행` 노트는 `"통신 단절 관제 알림은 대여소 단위로 묶는다(키: 대여소 ID, 첫 판정 시각). 1분 안의 같은 대여소 판정은 그 알림의 대상 목록에 더한다"`고 적었으나, `90행` `INotification.sendNotification(recipient, notificationType, notificationKey)`에는 대상 장치 목록 인자가 없고 `PushGW`는 **"알림 키로 중복을 거른다"**고 정의되어 있다. 또한 `103행`(`NG -> PUSH`)에는 `"장비 고장"`만 적혀 있고, 대여소 내 후속 단절 장치의 `updateFollowUpState` 처리 기준도 없다. ② `135행`(`5초` 재처리 loop)은 `sendNotification(관제 관리자·취소 예약 이용자, 알림 내용, notificationKey)` 한 줄로 관리자·이용자 다건 알림을 묶어 적고 `NG -> PUSH`를 생략했다.<br>**문제**: ① 첫 판정 때 이미 `(대여소 ID, 첫 판정 시각)` 키로 `sendNotification`을 보냈다면, 이어지는 같은 대여소 판정은 `PushGW` 중복 제거 규칙에 걸려 드롭되므로 `"대상 목록에 더한다"`와 모순되며 후속 장치의 `"요청함"` 갱신 조건도 불분명하다. ② `135행` 한 메시지로는 관제 알림과 취소 예약별 이용자 알림 분기가 추적되지 않는다.<br>**권장**: ① 묶음 알림 방식을 ① **첫 판정 1회만 대여소 대표 단절 알림 발송**(동일 키 재요청은 `PushGW`가 중복 제거하고 상세 장치는 관제 화면 조회, 동일 대여소 장치도 함께 `"요청함"` 처리) 또는 ② **1분 창 버퍼링·대상 목록 인자 추가** 중 하나로 확정해 `90·166행`과 `102행`을 일치시킨다. ② `135행`도 관제 알림과 `opt [취소된 예약이 있음]` 이용자 알림으로 분리한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | `30초` 재조회 `loop` 주석 위임 & 구간 상실 시 로컬 캐시 정리<br>([83~88행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L83-L88), [166행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L166)) | **현재**: (`15:45` #4 잔존) ① `86~87행`이 `notifyStatus 또는 notifyTimeout` 한 줄과 노트로 3회 무응답 `"통신 단절"`·복구 판정을 위임함. ② `166행`에 동일 노드 `lease` 세대 사용 근거는 추가됐으나, `renewZoneLease`에서 소유권을 잃은 구간의 로컬 `RecheckDevice` 재조회·`JudgeFault` 메모리 상태를 비우는 규칙이 없음.<br>**권장**: `85~87행`을 `alt [상태 응답]` / `[시간 초과]` 또는 `ref`로 분리하고, `27·166행`에 상실 구간 로컬 캐시·재조회 제거를 1구 보완. |
| m-2 | `200초` 주기 중첩·`completeCycle`/`markIncomplete` 완료 판정 기준<br>([36~46·122~126행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L36-L46)) | **현재**: (`15:45` #5 잔존) 비동기 조회(`41~46행`) 뒤 `122행` `completeCycle`과 `124행` `markIncomplete`의 실행 시점(2초 대기 종료 뒤 판단인지, 다음 200초 주기 도래 시점인지)과 한 구간의 주기 중첩 방지 기준이 불분명함.<br>**권장**: `41행`·`122행` 노트에 `"해당 주기 비동기 응답·2초 시간 초과 완료 뒤(또는 다음 주기 시작 전까지) 미조회 장치를 markIncomplete로 남기고, 진행 중 주기가 있으면 중복 실행하지 않는다"`를 명시. |
| m-3 | `그림 5-13` 반환 점선 및 메시지 문구 일관성<br>([63·69·103·113·139행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc03_monitor.puml#L63-L139)) | **현재**: `60·95행`과 달리 `69·113·139행` `updateFollowUpState`·`122·125행` `completeCycle`/`markIncomplete`의 `CommitResult` 반환 점선, `63행`(`A3`) `changeServiceStatus("정상")` 반환 점선이 생략됨. `103행` `알림 발송 요청(담당 관제 관리자, 장비 고장)`에 `"또는 통신 단절"` 병기 필요.<br>**권장**: 주요 분기 반환 표기와 외부 메시지 라벨 일관성 정비. |
| m-4 | `Behavior` 인자 `: Type`·계층 번호 & `256~259행` 자유 서술<br>([256~259행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L256-L259), [기준 19·128행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: 순차 번호(`1~58`)만 쓰고 인자 `: Type`과 계층 번호(`1.0, 1.1`)는 생략함(5장 미결 기준). `256~259행` 설명 문단은 양식(`제시된 Diagram 및 표 양식만 작성`)상 압축 여부 판단 대상.<br>**권장**: 5.2 전체 표기 방침 확정 시 일괄 반영. |
| m-5 | `그림 5-13` 축소 가독성(`6pt` 미만 우려) & 제출 DOCX 확인<br>([그림 5-13](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc03_monitor.png), [기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)) | **현재**: `그림 5-13`은 `1706×3930 px`(메시지 58개)로 세로 A4 폭에 맞추거나 한 페이지에 넣으면 글자가 `6pt` 미만(약 `2.5~4.7pt`)으로 작아질 수 있음. 제출 DOCX(`12-11 20:56`)는 `❓ 확인 불가`.<br>**권장**: `loop 5초 재처리`나 `고장·단절 후속 조치`를 `ref` sub-diagram으로 분리하거나 가로·다단 배치로 `6pt`+ 확보 및 DOCX 동기화 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **통신 단절 대여소 알림 묶음 구현 방식 (Major M2)**: ① **첫 판정 1회만 대여소 대표 단절 알림 발송**(`PushGW` 키 중복 제거 활용, 권장) vs ② **1분 창 버퍼링 후 대상 장치 목록 payload 발송**(`INotification` 인자 확장 필요) 중 하나로 확정.
2. **`그림 5-13` 분할 여부 & 5.2 표기 방침 (`m-4`, `m-5`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)의 인자 `: Type`·계층 번호 표기와 `1706×3930 px` 시퀀스 분할(`ref`) 여부를 5.2 전체 방침과 함께 결정.

---

## 8. 체크리스트

- [x] `UC-03` 기본 1~5·`A1~A3`·`E1~E3` 흐름(`그림 5-13`), `3초 renewZoneLease`·`CommitResult`·`count 0`·`CancelledReservations`·동일 노드 세대 사용 근거 반영 완료
- [ ] **Major M1**: `174행` `IDockService.changeServiceStatus` 및 `99행` 노트에 `judgedAt >= lastJudgedAt` 역전 방지 조건 명시
- [ ] **Major M2**: 대여소 알림 묶음(`102행`)과 `PushGW.INotification` 중복 제거·인자 계약(`90행`) 일치, `135행` `5초` 재처리 관제/이용자 알림 분리
- [ ] `m-1~m-5`: `85~87행` 재조회 분기·상실 구간 캐시 정리(`166행`), `200초` 주기 완료/중첩 기준, `CommitResult` 반환 점선 일관화, `그림 5-13` `6pt`+ 가독성 및 DOCX 확인