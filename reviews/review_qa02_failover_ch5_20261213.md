# 5장 QA-02 대여·반납 노드 장애 시 처리 인수 리뷰 (`2026-12-13 16:16` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 15:53`), `QA-02 대여·반납 노드 장애 시 처리 인수` [277~289행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L277-L289), 관련 `Component List`([80~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L80-L94))
- **대상 도식**:
  - `그림 5-16`: [behavior_qa02_failover.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_qa02_failover.png) (`12-13 16:16`, `2449×2210`, 원본 [behavior_qa02_failover.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml))
  - 연관 Structure·Deployment View: [ch5_structure_rental_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png) (`그림 5-2`), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `C3·C5·C6·C12·C14`)
- **교차 확인**: 3장 `QA-02`([architectural_driver.md 305~315행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L305-L315)), 4장 `QA-02 DA #1`([architectural_design_decision.md 338~401행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L338-L401))
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 16:11`)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 16:16` 수정본은 직전 초판(`16:11`)에서 제기된 **대여 상태 조회 무응답의 `"확인 필요"` 처리 일치([behavior_qa02_failover.puml 92행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml#L92) `cancelRental(…, "잠금 응답 없음")` → `[자전거 상태]·[확인 필요 목록]` `"확인 필요"` 및 관제 관리자 알림)와 노드 1 최초 잠금 명령 직전 `lease` 2초 이상 확인([34행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml#L34))을 모두 반영**하여, 현재 문서·도식 기준으로 **실질적인 아키텍처·정합성 결함(Critical/Major)은 확인되지 않았다.**

1. **장애 탐지·인수·정리 정합**: Load Balancer의 1초 health check 3회 실패(3초, 새 요청 전환)와 거래 DB lease 만료(최대 10초) 뒤 `RecoverInterrupted`의 조건부 `takeOverExpired` 인계가 분리되어 있고, `queryLockStatus` 뒤 `"잠김"`/`"해제됨"`/`"상태 조회도 응답 없음"` 분기가 `4장 QA-02`·`Component List`([84·91~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L84-L94))·`30초` 목표(노드 15초, DB 원본 25초, Load Balancer 6초)와 일치한다.
2. **메시지 ↔ Operation 대응**: `그림 5-16`의 내부 호출 operation 11종(`notifyTag`, `acceptReturn`, `startReturn`, `lock`, `takeOverExpired`, `queryLockStatus`, `confirmReturn`, `releaseReturn`, `requestDisplay`, `markReturnNeedsCheck`, `recordDeviceFault`)이 `Component List`([80~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L80-L94))와 이름·인자 수 모두 일치하며, `282행` 범례(`×`, `loop`)도 구비되었다.

다만 **대여 인수 `"잠김"` 시 자전거 상태 표현, 반환 점선·활성 막대 통일, 출력 가독성(`6pt`+)** 등 **Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 0 | `16:11` 초판의 M1·M2 모두 반영 완료 |
| Minor | 5 | ① 대여 인수 `"잠김"` 분기의 `cancelRental` 자전거 상태(`"대여 가능"` 복귀) 표현 보완([92~93행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92-L93), [4장 366행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L366)), ② `releaseReturn`·`markReturnNeedsCheck` 반환 점선(`WorkResult`), `activate` 막대·`282행` `«load balancer»` 범례, 버전 펜싱 노트 정리, ③ `289행` DB 원본·Load Balancer 장애의 4장 참조 위치 구체화, ④ `Behavior` 인자 `: Type`·계층 번호 & `284~289행` 자유 서술 압축 검토, ⑤ `그림 5-16`(`2449×2210 px`) 가로 축소 가독성(`6pt` 미만 우려) 및 DOCX(`12-11`) 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `2026-12-13 16:11` 초판 기준)

| 이전 지적 (`2026-12-13 16:11`) | 현재 Markdown 및 도식 (`2026-12-13 16:16`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 M1] 대여 상태 조회 무응답 처리 결과가 `4장 QA-02`와 `그림 5-16`에서 다름 | [behavior_qa02_failover.puml 92행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml#L92) 노트에 `"응답 없음이면 cancelRental(…, "잠금 응답 없음")로 [자전거 상태]·[확인 필요 목록]을 '확인 필요'로 두고 관제 관리자에게 알린다 (4장 QA-02, 그림 5-12 E2)"` 반영 완료(단 `"잠김"` 취소 시 자전거 상태는 Minor m-1) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 M2] 최초 잠금 명령 전 `lease` 유효성 확인이 `그림 5-16`에 없음 | [34행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml#L34)에 `"명령 직전 lease가 2초 이상 남았는지 확인 (QA-02)"` 및 `93행` 근거 노트 추가 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 Minor #1·#3] 버전 펜싱 노트, DB/LB 장애 4장 위치 참조 | `93행` 및 `289행` 미수정(Minor m-2, m-3 유지) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [직전 Minor #2] `"해제됨"` 분기 `requestDisplay` 응답 누락 | `73~74행`에 `KG2 --> RC2 : DisplayResult` 확인 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, QA-02 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ✅ | `QA-02 DA #1`의 3초 health check, 10초 lease, 명령 전 `2초` lease 확인, `takeOverExpired` 조건부 갱신, `queryLockStatus` 뒤 정리(반납·대여 모두) 및 복구 시간(`15초/25초/6초 < 30초`)이 `그림 5-16`과 `284~289행`에 반영됨 |
| A16 | 3.1 UC-01·02 / 3.2 QA-02 → 5.2 Sequence | ✅ | `그림 5-16`의 내부 11종 호출과 외부 메시지(`태그 인식 통보`, `잠금 명령`, `상태 조회`)가 `Component List`([80~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L80-L94))·2장과 일치 |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `ReturnFrontController`, `ProcessReturn`, `RecoverInterrupted`([329행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L329)) 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `Load Balancer`(`C3`·`C5`), `LockGW`·`KioskGW`(`C6`), `TransactionDAC`(`C12`), `EquipmentStatusDAC`(`C14`) 일치 |
| A19 | 전체 ID·명칭 일관성 | ✅ | 컴포넌트·인터페이스·operation 표기 및 `그림 5-9·5-11·5-12·5-17` 참조 일관 |

---

## 3-2. 멘토 코멘트 대조 (QA-02 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-16` 최소 톤(`#F7F7F7` 구획) 유지 |
| M13 | 모든 그림에 범례 | ⚠️ | `282행`에 `범례: 그림 5-9와 같다. × = ..., loop = ...` 구비. 단 `«load balancer»` 설명 보완 여지(m-2) |
| M15 | 정합성 | ✅ | `그림 5-16` ↔ `그림 5-2` ↔ `Component List` ↔ `4장 QA-02` 정합 확보 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

- 확인된 Major 결함 없음. (`16:16` 수정본으로 직전 초판 M1·M2 모두 해소)

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | 대여 인수 `"잠김"` 분기의 `cancelRental` 자전거 상태 표현<br>([92~93행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92-L93), [그림 5-16 92행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml#L92), [4장 366행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L366)) | **현재**: `4장 366행`은 대여 인수 중 `"잠김"`이면 `"대여 취소, 이용자 앱에 다시 시도 안내"`(`[자전거 상태]`는 `"대여 가능"` 복귀)로 두는데, `92~93행` `cancelRental` 설명은 `"정비 필요" 또는 "확인 필요"`만 적고 `"잠김"` 인계 취소 시 `"대여 가능"` 복귀를 구분하지 않음.<br>**권장**: `92행`(또는 `93행` `ITakeover.cancelRental`)에 `"단, 인계 뒤 상태가 '잠김'으로 확인된 취소(QA-02)는 [자전거 상태]를 '대여 가능'으로 되돌린다"`를 1구 보완. |
| m-2 | `releaseReturn`·`markReturnNeedsCheck` 반환 점선, `activate`, 버전 펜싱 노트<br>([그림 5-16 30~31·72·77·93행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_qa02_failover.puml#L30-L93)) | **현재**: (`16:11` Minor #1 잔존 포함) ① `68~69행` `confirmReturn`과 달리 `72행` `releaseReturn`·`77행` `markReturnNeedsCheck`의 `WorkResult` 반환 점선이 생략됨. ② `30~31행`(`FC1`·`RT1`)은 `52·54행`(`FC2`·`RT2`)과 달리 `activate` 막대가 없고, `LB`의 `«load balancer»` 표기가 `282행` 범례에 없음. ③ `93행` 버전 펜싱(`confirmReturn(version=1)` 거부)은 노트로만 설명됨.<br>**권장**: `WorkResult` 점선·`activate` 막대·`282행` 범례(`«load balancer»`) 보완 검토. |
| m-3 | `289행` DB 원본·Load Balancer 장애 4장 참조 위치 구체화<br>([289행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L289), [4장 357·394~398행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L394-L398)) | **현재**: (`16:11` Minor #3 잔존) `289행`이 DB 원본 장애(약 25초)와 Load Balancer 장애(약 6초)의 `"소요 시간 표에 있다"`고만 적고 4장의 구체적 절·표 제목을 가리키지 않음.<br>**권장**: `"4장 QA-02 DA #1의 탐지와 경로 전환 및 소요 시간 표"`로 참조 명확화. |
| m-4 | `Behavior` 인자 `: Type`·계층 번호 표기 & `284~289행` 자유 서술<br>([284~289행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L284-L289), [기준 19·128행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: 순차 번호(`1~31`)만 쓰고 인자 `: Type`과 계층 번호(`1.0, 1.1`)는 생략함(5장 미결 기준). `284~289행` 설명 문단은 양식(`제시된 Diagram 및 표 양식만 작성`)상 압축 여부 판단 대상.<br>**권장**: 5.2 전체 표기 방침 확정 시 일괄 반영. |
| m-5 | `그림 5-16` 가로 폭 축소 가독성(`6pt` 미만 우려) & 제출 DOCX 확인<br>([그림 5-16](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_qa02_failover.png), [기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)) | **현재**: lifeline 14개가 가로로 놓여 `2449×2210 px` 크기이므로 세로 A4 본문 폭(`~16cm`)에 맞추면 글자가 `6pt` 미만(약 `3.2pt`)으로 작아짐. 제출 DOCX(`12-11 20:56`)는 `❓ 확인 불가`.<br>**권장**: Word 문서에서 가로 페이지(Landscape) 확대 배치로 `6pt`+ 확보 및 DOCX 동기화 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **5.2 `Behavior` 인자 `: Type`·계층 번호·설명 문단 방침 (`m-4`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)의 표기 기준(`1.1 op(arg: Type): ReturnType`)과 자유 서술 최소화를 5.2 전체에 어디까지 맞출지 확정.

---

## 8. 체크리스트

- [x] `QA-02` 장애 탐지·인수·정리 흐름(`그림 5-16`), `16:16` 수정(대여 무응답 `"확인 필요"` 반영, `lease 2초` 확인, `DisplayResult` 응답) 및 11종 호출·복구 시간(`15/25/6초`) 일치 완료
- [ ] `m-1~m-5`: `92~93행` 대여 인수 `"잠김"` 시 `"대여 가능"` 복귀 보완, `WorkResult` 점선·`activate`·`282행` `«load balancer»` 범례, `289행` 4장 참조 보강, `6pt`+ 가로 배치 및 DOCX 확인