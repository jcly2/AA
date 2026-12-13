# 5장 조회 노드 리뷰 (`2026-12-13 14:43` 수정본 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 14:43`), 서두 [1~51행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L1-L51), `조회 노드` Structure View 및 Component List [176~204행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L176-L204)
- **대상 도식**:
  - Structure View: [ch5_structure_query_simple.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_query_simple.png) (`그림 5-7`, `12-12 23:42`, `1936×1908`), [ch5_structure_query_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_query_strict.png) (`그림 5-8`, `12-12 23:40`, `1932×2624`), 생성 스크립트 [gen_ch5_structure.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_structure.py)
  - 연관 Deployment View: [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-17`, `12-12 23:35`)
- **교차 확인**: 3장 `Use Case List`([architectural_driver.md 125~126행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L125-L126)), `부록 UC-06·10·11·13·14·QA-07·QA-11`([architectural_driver_appendix.md](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver_appendix.md#L5-L176)), 4장 `QA-01`·`노드 구성 종합`([architectural_design_decision.md 112·1066행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L112)), 5장 `"같은 컴포넌트"` 참조([135·136·171행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L135)) 및 `Deployment Model·Specification`([284~343행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L284-L343))
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 5장 미반영 및 접근 권한 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 14:38`)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) 3.0(A15~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절

---

## 2. 총평

`2026-12-13 14:43` 수정본은 직전 리뷰(`14:38`)에서 제기된 **`QueryStation`의 복수 원천 결합 시점("같은 시점의 스냅숏이 아니라 원천별 최신값을 합친다, 복제 지연 목표 1초, QA-11 ② 예산 안")과 조회 operation별 사용 DAC 매핑([201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L201))을 반영**했다.

1. **Structure Model (`그림 5-7·5-8`)**: 5개 컴포넌트(`FC 1·BL 1·DAC 3`), 3개 `«layer»` package(`system access` 미포함 사유 [188행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L188) 범례 명시)와 단방향 `Depends-on` 의존, 외부 경계 인터페이스 4개(`IQueryRequest`, `ITransactionQuery`, `ISettlementData`, `IEquipmentStatusData`), Strict 버전의 `p`/`r` Port 및 통신 stereotype·상대 수(`«HTTP» [1]`, `«SQL» [2]`, `«SQL» [1]`), `{3}`/`{3, 복제본 2대에 번갈아}`가 작성 기준과 일치한다. 두 그림(`1936×1908`·`1932×2624 px`) 모두 선 교차·라벨 겹침이 없고 축소 시에도 `8pt`+ 가독성이 유지된다.
2. **Component List ([198~204행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L198-L204)) & Deployment 연결**: 5열 형식, 모든 operation 인자·반환 타입 표기, ISP 분리(`IStationView`, `IPaymentHistory`, `IEquipmentView`), `"후속 처리/대여·반납 노드와 같은 컴포넌트"` 실체 존재, [Deployment View](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L284-L343)(`그림 5-17` `«artifact» QueryStation`, `C4` `HTTP`, `C13·C14` `SQL [1]`, `C15` `SQL [2]`, `Tomcat 10`·`JRE 17`, `319행` Port 매핑, `Deployment Spec` `332행`)과의 1:1 일치가 확인되었다.

다만 **`Component List` 내부 연산(`IStationView`) 누락 및 3장 `UC-10`/`UC-14` 쓰기 범위 불일치 측면의 Major 1건**과 **직전 리뷰 잔여 항목(부분 장애 정책·인증 경계)·명세 세밀도 등 Minor 5건**을 정리했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX는 `❓ 확인 불가`) |
| Major | 1 | `TransactionReplicaDAC.IStationView`의 `queryNearbyStations(location, radius)` 대응 연산 누락 및 `UC-10`(배치) vs `UC-11 A1`(조회) 오기·`UC-14`/`QA-07` 이력 쓰기 범위 충돌([4·192·201~202행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L192)) |
| Minor | 5 | ① 복수 원천 부분 장애/타임아웃 정책·`QA-11 ④` `"정보 확인 중"` 미명시([201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L201)), ② `QueryFrontController` 인증 경계 및 `IQueryRequest`/`IStationQuery` 역할 차이 미보완([200~201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L200-L201)), ③ 양식 자유 서술 최소화 기준 및 4장·Deployment 추적 문구([190~194행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L190-L194)), ④ `Component List` 반환 필드 요약 및 `UC-13` 정비 사유·영상 포함 여부([200~204행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L200-L204)), ⑤ `Strict` 내부 Port `[n]`·`{…}` 부하/목표·서두 `10·12행` 그림 번호 오기 및 DOCX(`12-11`) 확인 |

---

## 3. 이전 지적 반영 현황 (직전 `2026-12-13 14:38` 초판 기준)

| 이전 지적 (`2026-12-13 14:38`) | 현재 Markdown 및 도식 (`2026-12-13 14:43`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [직전 #1 중간] 복수 원천 시점·부분 장애·operation별 DAC 매핑 | `201행`에 `"같은 시점의 스냅숏이 아니라 원천별 최신값을 합친다(복제 지연 목표 1초, QA-11 ② 예산 안)"`과 5개 operation별 괄호 DAC 매핑 반영 완료. 단 **부분 장애/타임아웃 정책**은 미명시(Minor m-1) | 미반영·열람 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| [직전 #2 낮음] `QueryFrontController` 인증 확인 경계 구체화 | `200행` 미수정(Minor m-2) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |
| [직전 #3 낮음] `IQueryRequest`와 `IStationQuery` 중복 의도 설명 | `200~201행` 미수정(Minor m-2) | 미반영·열람 불가 | ❌ 미해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A15~A19, 조회 노드 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A15 | 4장 Decision → 5장 View | ✅ | `QA-01 DA #1`의 조회 노드 분리(`3대`, `약 15 core`, `2+1`), `TransactionReplicaDAC` 복제본 `2대` 번갈아 읽기, 복제 지연 `1초` 목표가 `그림 5-7·5-8·5-17`과 `191~194행`에 반영됨 |
| A16 | 3.1 UC-06~15 → 5.2 Sequence | ✅ | `4행`·`206행` 범위 기준에 따라 상세 UC(`UC-01~05`)만 Behavior View를 작성하며 조회 노드 전용 Sequence 생략이 범위 정의와 일치(단 `Component List` 내부 연산·UC 번호 정합성은 M1) |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `조회 노드 [3]`의 `QueryStation`이 `그림 5-7·5-8` ↔ `Component List` ↔ `그림 5-17` `«artifact»` ↔ `Deployment Spec`([332행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L332))에서 1:1 일치 |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `QueryFrontController` `«HTTP» [1]`(`C4`), `SettlementDAC` `«SQL» [1]`(`C13`), `EquipmentStatusDAC` `«SQL» [1]`(`C14`), `TransactionReplicaDAC` `«SQL» [2]`(`C15`)가 [293·303~305·319행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L293) 및 `그림 5-17`과 일치 |
| A19 | 전체 ID·명칭 일관성 | ⚠️ | 컴포넌트·인터페이스 영문 표기 일관. 단 `201행`의 `UC-10 재배치 추천 목록 조회`는 `3장 UC-11 A1`과 불일치하며(M1), 서두 `10·12행`에 조회 노드 추가 전 그림 번호 오기 잔존(m-5) |

---

## 3-2. 멘토 코멘트 대조 (조회 노드 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M12 | 그림 색 최소화 | ✅ | `그림 5-7·5-8` 흑백 단색 유지 |
| M13 | 모든 그림에 범례 | ✅ | `182·188행`에 `범례:` 구비(`system access` 미포함 사유 포함) |
| M15 | 정합성 | ⚠️ | 구조·배포 간 5개 컴포넌트 일치. `M1`(`IStationView` 연산 누락·`UC-10`/`UC-14` 범위 일치) 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `IStationView` 주변 대여소 조회 연산 누락 & `UC-10` 오기·`UC-14` 이력 쓰기 범위 충돌<br>([4·192·201~202행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L192), [3장 125~126행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L125-L126), [부록 10~93행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver_appendix.md#L10-L93)) | **현재**: ① `QueryStation`([201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L201))의 `queryNearbyStations(location: GeoPoint, radius: int): StationList`는 `(TransactionReplicaDAC)`만 쓰도록 매핑되었지만, `TransactionReplicaDAC.IStationView`([202행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L202))에는 `readStationStatus(stationIds: StationId[])`, `readBikesByStatus(region: RegionId, status: BikeStatus)`, `readRentalHistory(...)`만 있고 **좌표·반경으로 주변 대여소를 찾는 operation(및 `UC-06 단계 3`의 `[요금 정책]` 읽기)**이 없다. ② `201행`은 `[재배치 추천 목록]` 조회를 **`UC-10 재배치 추천 목록 조회`**로 적었으나, `3장`의 **`UC-10`은 `재배치추천 Timer`가 10분마다 추천을 계산·저장하는 배치(`4행`에서 후속 처리 노드 소관·범위 밖)**이며 관제 관리자의 목록 조회는 **`UC-11 A1(재배치 추천 조회 요청)`**이다. ③ `192행`은 `"조회 노드의 DAC는 읽기 operation만 쓴다. 쓰기는 다른 노드가 맡는다"`고 단정했으나, `UC-14`([부록 90~93행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver_appendix.md#L90-L93))·`QA-07`([부록 127~128행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver_appendix.md#L127-L128))은 조회 경로 자체의 **조회 이력 기록·비정상 대량 조회 차단(`[확인 필요 목록]`) 쓰기**를 필수로 요구한다.<br>**문제**: ① `QueryStation`이 부르는 DAC 제공 연산이 `IStationView`에 정의되지 않아 인터페이스 계약이 비어 있다. ② `4행`에서 범위 밖이라 뺀 배치 `UC-10`을 조회 기능으로 오기해 장 간 ID 추적이 어긋난다(`A19`). ③ `UC-14` 감사·차단 쓰기가 `4행` 범위 밖 생략인지 누락인지 구분되지 않아 `192행`과 3장이 모순되어 보인다.<br>**권장**: ① `202행` `IStationView`에 `readNearbyStations(location: GeoPoint, radius: int): StationStatusList`(필요 시 `UC-06` 요금 포함 명시)를 추가한다. ② `201행`의 `UC-10 재배치 추천 목록 조회`를 **`UC-11(A1) 재배치 추천 목록 조회`**로 정정한다. ③ `192행`(또는 `4·201행`)에 `"UC-14의 조회 이력 기록·대량 조회 차단([확인 필요 목록], QA-07) 쓰기는 4행 범위(UC-01~05) 밖이라 이 장에서는 생략했다"`를 명시한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | 복수 원천 부분 장애 정책 & `QA-11 ④` `"정보 확인 중"` 미명시<br>([201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L201), [부록 QA-11](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver_appendix.md#L175-L176)) | **현재**: 직전 리뷰(`14:38`) #1의 원천별 최신값 조합(`1초` 복제 지연)·DAC 매핑은 반영됐으나, ① `queryStationStatus`·`queryUsageHistory`에서 한쪽 DB(`EquipmentStatusDAC`·`SettlementDAC`)가 지연·실패할 때 전체 실패인지 부분 응답인지 정책이 없고, ② `UC-06 E2`·`QA-11 ④`(갱신 `30초` 초과 시 `"정보 확인 중"` 표시) 및 `UC-06 A1`·`UC-11 A3/A4` 포함 여부가 드러나지 않음.<br>**권장**: `201행`에 부분 장애 응답 정책(예: 복제본 현황 우선 반환 + 장비 상태 `"확인 중"` 또는 오류 반환)과 `QA-11 ④` 지연 판정 포함을 1줄 보완. |
| m-2 | `QueryFrontController` 인증 경계 & `IQueryRequest`/`IStationQuery` 역할 차이<br>([200~201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L200-L201)) | **현재**: 직전 리뷰(`14:38`) #2·#3 미반영. `QueryFrontController`([200행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L200))는 `"인증을 확인"`한다지만 `IQueryRequest`는 `IStationQuery`와 5개 시그니처가 동일해 인증 토큰·권한(관제 시·도 범위 `UC-11`, 상담 권한 `UC-14`) 전달 경계가 모호함.<br>**권장**: `200행`에 `"HTTP 요청 헤더·세션의 인증 토큰과 역할을 확인해 전달(인증·권한 상세는 범위 밖)"`을 보완해 presentation 검증과 business 조회 분리 의도를 명확히 함(`대여·반납 노드` `79행`과 동일 기준). |
| m-3 | 양식 자유 서술 최소화 기준 & 4장·Deployment 추적 문구<br>([190~194행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L190-L194), [기준 19·194행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L19)) | **현재**: `설계 기법` 2 bullets + `Multiplicity` 1문단은 타 노드보다 간결하나 양식 지침(`제시된 Diagram 및 표 양식만 작성`)상 압축 여부 판단 대상. `4장 112행`의 복제 지연 `1초` 초과 경보와 `Deployment`(`305행`)의 `번갈아` 연결은 `191~194행`에 간략히만 적힘.<br>**권장**: 5.1 전체 자유 서술 방침 확정 시 타 노드와 함께 분량 조정. |
| m-4 | `Component List` 반환 필드 요약 및 `UC-13` 정비 사유·영상<br>([200~204행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L200-L204), [기준 89행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L89)) | **현재**: `StationList`, `StationStatusList`, `BikeList`, `UsageHistory` 등 반환 타입에 `UC-06` 마지막 갱신 시각·요금 포함 여부나 `UC-14` 개인·카드정보 마스킹(`결제 토큰` 미포함) 요약이 없고, `UC-13` 정비 자전거 조회(`queryMaintenanceBikes`)는 `[정비 대상 목록]`(위치·사유·판정 영상) 대신 `readBikesByStatus`만 연결됨.<br>**권장**: 주요 반환 타입 괄호 요약 및 `readBikesByStatus`의 정비 대상 사유·영상 포함 여부 1줄 보완. |
| m-5 | `Strict` 내부 Port `[n]`·`{…}` 한도·서두 그림 번호 오기(연관) & DOCX 확인<br>([그림 5-8](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_query_strict.png), [10·12행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L10-L12)) | **현재**: ① `QueryFrontController`/`QueryStation` `{3}`에 핵심 부하/목표(`초당 3,000건`, `P95 1초`)나 `Strict` 내부 Port `[n]` 표기 여부([기준 190행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L190))는 5장 전체 방침 확정 필요. ② `조회 노드`(`그림 5-7·5-8`) 삽입 뒤 서두 `10·12행`에 이전 번호(`5-14·5-13`, `5-9·5-8·5-9`)가 남아 있음. 제출 DOCX(`12-11`)는 `❓ 확인 불가`.<br>**권장**: 5장 공통 표기 방침과 함께 `{…}`·서두 `10·12행` 정정 및 DOCX 동기화 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **복수 원천 조회의 부분 장애 응답 정책 (Minor m-1)**: `queryStationStatus`나 `queryUsageHistory` 실행 중 부 원천(`EquipmentStatusDAC`·`SettlementDAC`)이 지연·실패할 때 ① 가용 원천만 반환하고 해당 필드는 `"확인 중"`으로 표시할지(가용성 우선, 권장), ② 전체 조회를 실패로 돌릴지 결정.
2. **5.1 자유 서술 압축·`Strict` 내부 Port `[n]` 표기 (`m-3`, `m-5`)**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L186-L194)의 미결 기준을 5장 전체 방침으로 확정.

---

## 8. 체크리스트

- [x] `조회 노드` Structure View(`그림 5-7·5-8`) 5개 컴포넌트, 3개 Layer(`system access` 생략 사유 명시), Port·stereotype·`[n]`, `8pt`+ 가독성, `Component List` 5열 형식 완비
- [x] `14:43` 반영 완료: 복수 원천 최신값 조합(복제 지연 `1초`, `QA-11 ②`) 및 조회 operation별 DAC 매핑([201행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L201))
- [ ] **Major M1**: `TransactionReplicaDAC.IStationView`에 `readNearbyStations(location, radius)` 추가, `201행` `UC-10` → `UC-11(A1)` 정정, `192행` `UC-14` 이력·차단 쓰기 범위 밖 생략 명시
- [ ] `m-1~m-5`: 부분 장애 정책·`QA-11 ④` `"정보 확인 중"`, `QueryFrontController` HTTP 인증 문맥(`IQueryRequest`/`IStationQuery` 구분), 반환 타입 필드 요약, 서두 `10·12행` 그림 번호 정정 및 DOCX 동기화 확인
