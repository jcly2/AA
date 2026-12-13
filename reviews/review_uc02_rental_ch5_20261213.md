# 5장 UC-02 자전거 대여 리뷰 (`2026-12-13 15:31` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 15:31`), `UC-02 자전거 대여` [237~246행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L237-L246), 관련 `Component List`([79·82·86~88·92·94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79-L94))
- **대상 도식**:
  - `그림 5-12`: [behavior_uc02_rental.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc02_rental.png) (`12-13 15:32`, 원본 [behavior_uc02_rental.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml))
  - 연관 Structure·Deployment View: [ch5_structure_rental_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png) (`그림 5-2`), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `C14` [304행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L304))
- **교차 확인**: 3장 `UC-02 자전거 대여`([architectural_driver.md 207~215행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L207-L215)), 4장 `QA-02`
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 15:29`)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 15:31~15:32` 수정본은 직전 초판(`15:29`)에서 제기된 **`A1` 예약 수수료 `[결제 기록]` 연결(거래 DB `[대여 정보]`에 `예약 ID` 저장, [92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92)·[29행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml#L29)), `IDeviceFault`의 `Strict View`/`C14` 경로 일치, 그리고 `E3` `요청 ID` 고유 키·처리 중/완료 결과 반환([92·33행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml#L33))까지 모두 반영**하여, 현재 문서·도식 기준으로 **실질적인 아키텍처·정합성 결함(Critical/Major)은 확인되지 않았다.**

1. **UC-02 흐름·컴포넌트 정합**: 기본 흐름(단계 1~9)과 `A1~A3`, `E1~E4`, `QA-02`(lease 확인·`extendLease`·버전 펜싱), `QA-06`(승인 응답 뒤 키오스크 표시), `E1` 환불 연계([246행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L246))가 `:대여·반납 노드` 구획과 lifeline(`:RentalFrontController`, `:ProcessRental`, `:TransactionDAC`, `:EquipmentStatusDAC`, `:LockGW`, `:KioskGW`) 안에서 일관되게 표현되었다.
2. **메시지 ↔ Operation 대응**: `그림 5-12`의 내부 메시지 13종과 외부 장치 메시지 3종이 `Component List`([79~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79-L94)) 및 2장 External Interface와 이름·인자 수 모두 1:1로 일치한다.

다만 **`그림 5-12` 범례·원본 주석 누락(멘토 M13)**과 명세·도식 세밀도 보완용 **Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 0 | `15:29` 초판의 주요 지적(#1~#3) 모두 반영 완료 |
| Minor | 5 | ① `그림 5-12` **범례 및 원본 주석 누락**([240~242행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L240-L242)), ② `E3` `"진행 중"` 결과 & `A1` 만료 시각·`[요금 정책]` 버전·`StartResult` `dockId`/`deviceId` 요약 보강([92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92), `29·33행`), ③ `그림 5-12` `A2`/`A3` 분리·`E2` 상태 조회 무응답 안내 문구(`86행`)·`FC --> APP` 인자 축약·재전송 `LG -> LK` 보완, ④ `Behavior` 인자 타입·계층 번호 표기 및 `243~246행` 자유 서술 압축 검토, ⑤ `그림 5-12` 출력 가독성(`6pt`+) 및 DOCX(`12-11`) 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `2026-12-13 15:29` 초판 기준)

| 이전 지적 (`2026-12-13 15:29`) | 현재 Markdown 및 도식 (`2026-12-13 15:31~15:32`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 #1 높음] `A1` 예약 수수료 `[결제 기록]`의 `[대여 정보]` 연결 누락 | [92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92) 및 [behavior_uc02_rental.puml 29행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml#L29)에 `[대여 정보]`에 `예약 ID`를 남겨 `[결제 기록](결제 대상 = 예약 ID)`과 잇는 경계 반영 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 #2 중간] `IDeviceFault` 기록 경로와 Structure Port·Deployment `C14` 확인 | [그림 5-2](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png)(`ProcessRental.rDeviceFault` → `EquipmentStatusDAC` `«SQL» [1]`), `94행`, `304행`(`C14`) 1:1 일치 확인 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [직전 #3 중간] `E3` 중복 요청의 `requestId` 멱등성·결과 보존 범위 불명확 | `92행` 및 [33행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml#L33) 노트에 `"고유 키 = 요청 ID, 진행 중이거나 완료된 처리 결과 반환"` 명시 완료(진행 중 처리 결과 표현은 Minor m-2) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, UC-02 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ✅ | `QA-02` `startRental` lease·버전 기록, 해제 직전 lease 2초 확인, `extendLease`, `confirmRental`/`cancelRental` 버전 펜싱, `RecoverInterrupted`(`그림 5-16` 연계) 반영 완료 |
| A16 | 3.1 UC-02 → 5.2 Sequence | ✅ | `UC-02` 기본 1~9·`A1~A3`·`E1~E4` 모두 포함, 내부 호출 13종 및 외부 장치 호출 3종 이름·인자 수 일치(`A1` 예약 만료·`[요금 정책]` 버전 세부 요약은 m-2) |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `ProcessRental`([329행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L329)) 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `RentalFrontController`(`C1`·`C5`), `LockGW`·`KioskGW`(`C6`), `TransactionDAC`(`C12`), `EquipmentStatusDAC`(`C14`) 일치 |
| A19 | 전체 ID·명칭 일관성 | ✅ | 컴포넌트·인터페이스·operation 영문 표기 및 QA/UC 참조 일관 |

---

## 3-2. 멘토 코멘트 대조 (UC-02 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-12` 최소 톤(`#F7F7F7` 구획) 유지 |
| M13 | 모든 그림에 범례 | ❌ | `그림 5-12`([240~242행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L240-L242)) 바로 아래에 **`범례:`** 줄과 `<!-- 원본: ... -->` 주석이 빠져 있음(m-1) |
| M15 | 정합성 | ✅ | `그림 5-12` ↔ `그림 5-2` ↔ `Component List` ↔ `Deployment View` 정합 확보 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

- 확인된 Major 결함 없음. (`15:31~15:32` 수정본으로 선행 주요 지적 #1~#3 모두 해소)

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | `그림 5-12` **범례 및 원본 주석 누락**<br>([240~242행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L240-L242), [기준 229행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L229), 멘토 M13) | **현재**: `그림 5-1~5-11` 및 `5-13~5-17`과 달리 `그림 5-12` 바로 아래에 **`범례: ...`** 줄과 **`<!-- 원본: ... -->`** 주석이 빠져 있음.<br>**권장**: `241행` 아래에 `범례: 그림 5-9와 같다.<!-- 원본: ../diagrams/puml/ch5/behavior_uc02_rental.puml, PNG: ../diagrams/puml/png/behavior_uc02_rental.png -->`를 추가. |
| m-2 | `E3` `"진행 중"` 결과 & `A1` 만료 시각·`[요금 정책]` 버전·`StartResult` 필드<br>([92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92), [그림 5-12 29·33행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml#L29-L33)) | **현재**: ① `92행`·`33행`은 같은 `requestId`가 `"진행 중이면 그 처리의 결과를 돌려준다"`고 적었으나, 잠금 해제 대기 중에는 아직 확정·실패 결과가 없음(`A2·A3` 거절은 행을 만들지 않으므로 재요청 시 재확인됨). ② `3장 UC-02` `단계 3·사후 조건 1`의 **`[요금 정책]` 버전 기록**, `A1`의 **예약 만료 시각 이전 확인**, `StartResult` 내 `dockId`/`deviceId` 포함 요약이 `29·92행`에 드러나지 않음.<br>**권장**: `E3` 진행 중 응답 정책(처리 중 안내 또는 완료 대기 후 반환)과 `[요금 정책]` 버전·만료 시각 확인·`dockId/deviceId` 요약을 1구 보완. |
| m-3 | `그림 5-12` `A2/A3`·`E2` 세부 메시지 & `FC --> APP` 인자 축약<br>([그림 5-12 36~88행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc02_rental.puml#L36-L88)) | **현재**: ① `36~38행`은 `A2`(사유·대여 가능 수)와 `A3`(사유·해결 방법)를 하나의 `else`로 묶음. ② `38·66·87행` `FC --> APP : RentalResult(...)`가 세부 필드를 줄여 적었고, `86행`(`E2` 상태 조회 무응답)에는 `E1`(`65행`)의 `"다른 자전거 이용 안내, 예약이었으면 수수료 환불 예정"`이 생략됨. ③ `71행` 재시도 `unlock`의 `LG -> LK`, `78행` `"해제됨"` 노트의 `대여 승인·표시` 후속 안내도 축약됨.<br>**권장**: 특히 `86행` 응답에 `E1`과 같은 환불 예정·대체 자전거 안내 문구를 맞추어 `3장 E2`("E1을 수행하되")와 통일 검토. |
| m-4 | `Behavior` 인자 타입·계층 번호 표기 & `243~246행` 자유 서술<br>([243~246행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L243-L246), [기준 128·194행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)) | **현재**: 순차 번호(`1~37`)만 쓰고 인자 `: Type`과 계층 번호(`1.0, 1.1`)는 생략함(5장 미결 기준). `243~246행` 설명 문단은 양식(`제시된 Diagram 및 표 양식만 작성`)상 압축 여부 판단 대상.<br>**권장**: 5.2 전체 표기 방침 확정 시 일괄 반영. |
| m-5 | `그림 5-12` 축소 가독성(`6pt`+) & 제출 DOCX 확인<br>([그림 5-12](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc02_rental.png), [기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)) | **현재**: lifeline 9개로 `그림 5-9`(14개)보다 가로 여유는 크지만 세로 분량이 길어 Word 한 페이지에 맞추어 축소할 때 작은 노트 글자가 `6pt` 이상 유지되는지 확인 필요. 제출 DOCX(`12-11 20:56`)는 `❓ 확인 불가`.<br>**권장**: Word 삽입 크기에서 `6pt`+ 가독성 및 DOCX 동기화 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **5.2 `Behavior` 인자 `: Type`·계층 번호·설명 문단 방침 (`m-4`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)의 표기 기준(`1.1 op(arg: Type): ReturnType`)과 자유 서술 최소화를 5.2 전체에 어디까지 맞출지 확정.

---

## 8. 체크리스트

- [x] `UC-02` 기본 1~9·`A1~A3`·`E1~E4` 흐름(`그림 5-12`), `15:31~15:32` 수정(`A1` `예약 ID` 연결, `IDeviceFault` 경로, `E3` `요청 ID` 멱등성) 및 내부 13종·외부 3종 메시지 일치 완료
- [ ] `m-1~m-5`: `241행` 아래 `범례:` 및 `<!-- 원본: ... -->` 추가, `E3` 진행 중 응답·`[요금 정책]` 버전·`A1` 만료 시각·`E2`(`86행`) 안내 문구 보완, `6pt`+ 가독성 및 DOCX 확인