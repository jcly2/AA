# 5장 대여·반납 노드 리뷰 (`2026-12-13 11:xx` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 11:xx`), 서두 [1~51행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L1-L51), `대여·반납 노드` Structure View 및 Component List [52~95행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L52-L95)
- **대상 도식**:
  - Structure View: [ch5_structure_rental_simple.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_simple.png) (`그림 5-1`), [ch5_structure_rental_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png) (`그림 5-2`), 생성 스크립트 [gen_ch5_structure.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_structure.py) (`2026-12-13 11:xx`)
  - 연관 Behavior·Deployment View: [behavior_uc01_return.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc01_return.png) (`그림 5-9`), [behavior_uc02_rental.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_uc02_rental.png) (`그림 5-12`), [behavior_qa02_failover.png](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_qa02_failover.png) (`그림 5-16`), [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `12-12 23:xx`)
- **교차 확인**: 3장 `UC-01·UC-02`, 4장 `QA-01·QA-02·QA-05`·`노드 구성 종합`, 5장 `Deployment Model·Specification`([286~327행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L286-L327))
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: [review_ch5_rental_20261210.md](file:///C:/Workspace/AA_git/reviews/review_ch5_rental_20261210.md), 본 문서 직전 초판(`2026-12-13 11:52`)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 11:xx` 수정본의 `대여·반납 노드`([52~95행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L52-L95))는 직전 리뷰(`11:52`)에서 지적된 **`QA-02` 장애 인수 시퀀스([그림 5-16](file:///C:/Workspace/AA_git/report/diagrams/puml/png/behavior_qa02_failover.png))의 분기별 종료 결과·표시/알림 연계와 `startRental` 대여 제한 투영 경계([92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92))까지 모두 보완**하여, 현재 문서·도식 기준으로 **실질적인 아키텍처·정합성 결함(Critical/Major)은 확인되지 않았다.**

1. **Structure Model (`그림 5-1·5-2`)**: UML Component Type, 4개 `«layer»` package와 단방향 `Depends-on` 의존, 외부 경계 인터페이스 분리, Strict 버전의 `p`/`r` Port, 노드 밖 통신 Port stereotype과 상대 수(`«TCP» [1]`, `«HTTP» [1]`, `«AMQP» [3]`, `«TCP» [*]`, `«HTTPS» [1]`, `«SQL» [1]`), 컴포넌트 `{3}`·`{3, 노드당 리더기 연결 약 17만}`·`{3, 2초 주기}`·`{3, 연결 반납 70·대여 80}` 표기가 작성 기준에 부합한다.
2. **Component List ([77~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L77-L94))**: 5열 형식, `RecoverInterrupted` `N/A`, ISP 인터페이스 분리(`ILock`/`IUnlock`/`ILockStatus`, `IReturnRecord`/`IRentalRecord`/`ITakeover`), 모든 operation의 인자·반환 타입 표기, Behavior(`그림 5-9·5-12·5-16`)의 모든 메시지(이름·인자 수) 일치, Deployment(`327행`, `그림 5-17`)의 BL 4개 일치가 확인되었다.

다만 **양식 지침("제시된 Diagram 및 표 양식만 작성")·범례 생략 표시·명세 세밀도·서두 그림 번호 오기** 측면에서 Minor 6건과 팀 결정 확인 2건을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 0 | `12-10` M-1~M-7 및 `12-13 11:52` 주요 지적(#1·#2) 모두 반영 완료 |
| Minor | 6 | ① 양식 자유 서술 최소화 기준 대비 `설계 기법`·`Multiplicity`·긴 범례 정리([64~73행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L64-L73)), ② `그림 5-1·5-2` 범례에 `ProcessReservation` 생략 연결 명시 및 2줄 Port 라벨 좌우 정렬([58·64행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L58)), ③ `Component List` `enqueueJob` 구현 용어·`ConfirmResult` 반환 타입 구분·반환 요약·`RentalFrontController` 예약 중복 언급 보완([79·89·91~92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79)), ④ `Strict` 노드 안 Port Multiplicity 표기 여부 확인([기준 190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L190)), ⑤ Behavior 메시지 번호·타입 표기([기준 128·197행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)) 및 5장 서두 표 그림 번호 오기 수정([10~12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)), ⑥ Structure PNG 축소 가독성(`6pt`+)·DOCX 동기화 확인 |

---

## 3. 이전 지적 반영 현황 (`review_ch5_rental_20261210.md` · `11:52` 초판 기준)

| 이전 지적 (`12-10` / `12-13 11:52`) | 현재 Markdown 및 도식 (`2026-12-13 11:xx`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [`12-10` M-1~M-7] `장비상태DAC` 누락, `RecoverInterrupted` 설명, `UC-02 startRental`, `같은 컴포넌트` 모순, `I잠금제어` ISP, FC Port `[n]`, `4장 대응` 본문 노출 | `그림 5-1·5-2·5-9·5-12·5-16` 및 `31~47·50·79~94행`에 ISP 분리(`ILock`/`IUnlock`/`ILockStatus`), `startRental` 반환, `«TCP» [1]`/`«HTTP» [1]`, `4장 이름과의 대응` 표까지 모두 반영 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [`12-10` Minor m-1~m-12] `rentBike` 통일, `sendNotification` 인자, `startReturn` 반환, `extendLease` 호출, `E1.2` 추가, `Limit Event Response` 표현, `그림 5-1` 범례, 우측 점선 화살표 닿기 | `69·79~94행`, `그림 5-1·5-2·5-9`에 `rentBike`, `extendLease`, `E1.2`, 범례 줄, 우측 점선 화살표 접합 모두 반영 완료(축소 가독성은 Minor 6 유지) | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [`12-13 11:52` #1 높음] `QA-02` 시퀀스(`그림 5-16`) 분기 결과 `"반납 확정"` 고정 및 `"해제됨"`·`E3` 안내 누락 | `behavior_qa02_failover.puml` `71~82행`에 `releaseReturn`→`requestDisplay("재거치 안내")`, `E3` 참조, `ReturnResult(반납 확정 / 재거치 안내 / 확인 필요)`와 분기 노트 반영 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |
| [`12-13 11:52` #2 중간] `startRental` `"대여 제한 표시(결제수단...)"`의 거래 DB 투영 경계 모호 | `92행`과 `그림 5-12` 노트에 `"거래 DB. 미결제 요금·결제 확인 중은 정산 처리가, 결제수단 미등록은 결제수단 관리(UC-07)가 갱신"`으로 DB 경계 명시 완료 | 미반영·열람 불가 | ✅ 해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, 대여·반납 노드 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ✅ | `QA-01` 전용 노드·연결 분리(`70·80`), `QA-02` 다중 노드·`RecoverInterrupted`·`10초 lease`·버전 펜싱, `QA-05` `InspectionQueueGW` 적재가 `그림 5-1·5-2·5-9·5-12·5-16·5-17`에 반영 |
| A16 | 3.1 UC-01·02 → 5.2 Sequence | ✅ | `그림 5-9`(UC-01)·`그림 5-12`(UC-02)·`그림 5-16`(QA-02) lifeline과 message가 `Component List`([79~94행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79-L94)) operation 이름·인자 수와 1:1 일치(메시지 번호/타입 표기 방식은 Minor 5) |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `대여·반납 노드` business logic 4개(`ProcessReturn`, `ProcessRental`, `ProcessReservation`, `RecoverInterrupted`)가 `그림 5-1·5-2` ↔ `Component List` ↔ `그림 5-17` ↔ `Deployment Spec`([327행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L327))에서 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `ReturnFrontController` `«TCP» [1]`, `RentalFrontController` `«HTTP» [1]`, `LockGW`/`KioskGW` `«TCP» [*]`, `InspectionQueueGW` `«AMQP» [3]`, `PushGW` `«HTTPS» [1]`, DAC `«SQL» [1]`이 `C3·C5·C6·C10·C11a·C12·C14`와 일치 |
| A19 | 전체 ID·명칭 일관성 | ⚠️ | 컴포넌트·인터페이스·operation 영문 표기 일관. 단 5장 서두 매핑 표 [10~12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)의 그림 번호(`5-14·5-13`, `5-5·5-6·5-11`, `5-9·5-8·5-9`)가 `조회 노드` 삽입 뒤 갱신되지 않음(Minor 5) |

---

## 3-2. 멘토 코멘트 대조 (대여·반납 노드 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-1·5-2` 흑백 단색, `그림 5-9·5-12·5-16` 최소 톤 유지 |
| M13 | 모든 그림에 범례 | ⚠️ | `그림 5-1·5-2` 모두 `범례:` 구비. 단 `ProcessReservation`의 DB·PG 연결 생략 안내가 범례([58·64행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L58))에 없음(Minor 2) |
| M15 | 정합성 | ✅ | `그림 5-1·5-2` ↔ `Component List` ↔ `그림 5-9·5-12·5-16` ↔ `그림 5-17` 정합 확보 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

- 확인된 Major 결함 없음. (`2026-12-13 11:xx` 수정본으로 선행 Major 항목 모두 해소)

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | 양식 자유 서술 최소화 대비 설명 문단·긴 범례<br>([64~73행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L64-L73), [기준 19·194행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: 양식 5장 제목은 `(제시된 Diagram 및 표 양식만 작성)`인데, `그림 5-2` 범례([64행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L64))가 11줄 분량이며 그 아래 `설계 기법` 5개 bullet([66~71행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L66-L71))과 `Multiplicity` 문단([73행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L73))이 붙어 있음.<br>**권장**: Tactic·Multiplicity 근거는 4장·`그림 5-2` `{…}`·`Component List`에 이미 있으므로, 자유 서술 제한을 엄격히 맞출 경우 핵심 2~3줄로 압축하거나 범례 공통부만 5장 첫머리에 1회 두고 개별 그림 범례를 줄임. |
| m-2 | `그림 5-1·5-2` `ProcessReservation` 생략 사유 범례 누락 & 2줄 Port 라벨 정렬<br>([58·64행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L58), [그림 5-2](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png)) | **현재**: ① `4행`·`83행`에는 `ProcessReservation`의 DB·PG 연결 생략 이유가 있으나 `그림 5-1·5-2` 범례([58·64행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L58))에는 없어 그림만 보면 outgoing 연결이 빠진 것처럼 보임. ② `그림 5-2` `ProcessReturn`·`RecoverInterrupted` 안의 2줄 Port 라벨(`rLock`, `rDisplay` 등)이 하단 Port 사각형과 좌우 순서가 약간 어긋남.<br>**권장**: 범례에 `"ProcessReservation의 예약·결제 연결은 UC-01~05 범위 밖이라 생략"` 1줄 추가, 여건 시 `gen_ch5_structure.py` Port 라벨 순서 정렬. |
| m-3 | `Component List` `enqueueJob` 명명·`ConfirmResult` 반환 구분·예약 중복 언급<br>([79·89·91~92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79), [기준 88~89행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L88-L89)) | **현재**: ① `IInspectionJob.enqueueJob`([89행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L89))은 큐 구현 용어(`enqueue`)를 써 `implementation free` 기준([88행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L88))에 걸릴 수 있음. ② `confirmReturn`([91행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L91), `jobId` 반환)과 `confirmRental`([92행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L92), `jobId` 없음)이 같은 반환 타입 `ConfirmResult`를 쓰고, `WorkResult`·`LockStatus`·`DisplayResult` 등 반환 필드가 `StartResult`처럼 요약되어 있지 않음. ③ `RentalFrontController`([79행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79)) 설명이 `ProcessRental` 중복 요청(`UC-02 E3`)만 적고 `ProcessReservation`의 `requestId` 처리는 언급하지 않음.<br>**권장**: `enqueueJob` → `registerInspectionJob`/`submitInspectionJob`(수정 시 `requeueJob`·`그림 5-9` 함께 반영) 검토, `ReturnConfirmResult`/`RentalConfirmResult` 분리 또는 반환 필드 요약 보강, `79행`에 예약 중복 처리(또는 범위 밖) 한 구 추가. |
| m-4 | `Strict` 노드 안 Port Multiplicity 표기 여부<br>([그림 5-2](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png), [기준 99·190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L99)) | **현재**: 노드 밖 Port(`«TCP» [1]`, `[*]`, `[3]`)에만 Multiplicity가 있고, 노드 안 Port(`pReturnRecord`, `pRentalRecord` 등)에는 없음(TransactionDAC의 `70·80` 구분은 컴포넌트 `{3, 연결 반납 70·대여 80}`에만 적힘).<br>**권장**: `ch5_writing_review_criteria.md` [190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L190) 미결 사항에 따라 내부 Port까지 `[n]`을 둘지 팀 기준으로 확정(아래 7절). |
| m-5 | Behavior 메시지 번호·타입 표기 & 5장 서두 매핑 표 그림 번호 오기<br>([10~12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12), [기준 128·197행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128)) | **현재**: ① `대여·반납 노드` 본문([69·71행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L69))의 `그림 5-9`·`5-17` 참조는 맞으나, 서두 표 [10~12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)에 `조회 노드`(`그림 5-7·5-8`) 삽입 전 번호(`5-14·5-13`, `5-5·5-6·5-11`, `5-9·5-8·5-9`)가 남아 있음. ② `그림 5-9·5-12·5-16`은 양식 예시([기준 128행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L128))의 메시지 번호(`1.0, 1.1`)와 인자 타입(`: DockId`) 표기 없이 간결 표기를 씀.<br>**권장**: `10행` → `5-14·5-15`, `11행` → `5-5·5-6·5-13`, `12행` → `5-9·5-10·5-11`로 정정. Sequence 번호·타입 표기는 5.2 전체 방침 결정 시 일괄 반영. |
| m-6 | Structure 그림 축소 가독성(`6pt`+) & 제출 DOCX 확인 필요 | **현재**: `그림 5-1·5-2`([ch5_structure_rental_*.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png))가 A4/가로 폭에 축소될 때 Port·인터페이스 글자가 `6pt` 미만으로 작아질 수 있으며, 제출 DOCX(`12-11 20:56`)는 5장 반영 전이고 열람 불가(`❓ 확인 불가`).<br>**권장**: DOCX 삽입 후 실제 페이지 폭(가로 페이지 또는 폰트 확대)에서 `6pt` 이상 가독성 확인. |

---

## 7. 팀 협의가 필요한 사항

1. **5.1 자유 서술(`설계 기법`·`Multiplicity`) 유지 vs 압축 (`m-1`)**: 양식 `"제시된 Diagram 및 표 양식만 작성"` 기준을 우선해 2~3줄로 줄일지, 4장 Tactic 추적 가독성을 위해 현행 유지할지 결정.
2. **`Strict` 내부 Port Multiplicity 및 `Behavior` 번호·타입 표기 (`m-4`, `m-5`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L186-L190)에 열린 항목대로, 노드 안 Port `[n]` 표기 여부와 Sequence 메시지 번호(`1.0, 1.1`)·타입 표기를 5장 전체에 적용할지 결정.

---

## 8. 체크리스트

- [x] `대여·반납 노드` Simplified·Strict Structure View(`그림 5-1·5-2`), 4개 Layer, Port·stereotype·`[n]`·Multiplicity 완비
- [x] `Component List` 5열 형식, `RecoverInterrupted` `N/A`, ISP(`ILock`/`IUnlock`/`ILockStatus`, `IReturnRecord`/`IRentalRecord`/`ITakeover`), 타입 포함 시그니처 완비
- [x] `그림 5-9·5-12·5-16` ↔ `Component List` operation 이름·인자 수 1:1 일치 및 `QA-02` 분기 결과·`startRental` 투영 경계 보완 완료
- [ ] `m-1~m-5`: `그림 5-1·5-2` 범례 `ProcessReservation` 생략 안내, `5장 10~12행` 그림 번호 오기 수정, `Component List`(`enqueueJob`·`ConfirmResult`·반환 요약·예약 중복) 및 자유 서술/Port/Behavior 표기 방침 확정
- [ ] `m-6`: 제출 DOCX 반영 뒤 Structure 그림 축소 가독성(`6pt`+) 최종 확인
