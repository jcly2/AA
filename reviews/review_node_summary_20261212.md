# 노드 구성 종합 (QA-01~05) 및 5장 Deployment 리뷰 (`2026-12-12 20:2x` 수정본 기준)

> **대상 안내**: 요청 경로는 `05-Architectural_Design_Description/architectural_design_description.md`(5장)로 지정되었으나, `노드 구성 종합 (QA-01~05 Design Decision 반영)` 본문과 종합 도식(`그림 4-25`)은 [architectural_design_decision.md](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1052-L1078)(4장, `12-12 20:2x`)에 있고 [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md)(5장, `12-12 19:4x`)은 이를 받아 [Deployment Model·Comm. Path·Deployment Specification](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L252-L322)으로 구체화한다. 따라서 **4장 `노드 구성 종합`과 5장 `Deployment View` 전체를 아키텍처·용량·정합성 관점에서 함께 검토**했다.

## 1. 대상과 기준

- **4장 대상**: [architectural_design_decision.md](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md)의 `노드 구성 종합 (QA-01~05 Design Decision 반영)`, [1052~1078행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1052-L1078) (교차: `QA-01` [86~112행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L86-L112), `QA-02` [345~400행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L345-L400), `QA-04` [810~825행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L810-L825), `QA-05` [975~985행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L975-L985))
- **5장 대상**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md)의 총괄 [2~13행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L2-L13), Structure Multiplicity [52~54·77·118·162행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L52-L54), Deployment View [252~322행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L252-L322)
- **도식 대조**:
  - 4장: [node_overview_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png) (`그림 4-25`, `12-12 20:04`)
  - 5장: [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`그림 5-15`, `12-12 12:15`), 생성 스크립트 [gen_ch5_deployment.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py) (`12-12 12:16`)
- **교차 확인**: [system_overview.md](file:///C:/Workspace/AA_git/report/02-System_Overview/system_overview.md) (EE 수량 [55~64행](file:///C:/Workspace/AA_git/report/02-System_Overview/system_overview.md#L55-L64), 가정 5·7·13), [architectural_driver.md](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md) (`QA-01~05`, `QA-12`)
- **제출본(DOCX)**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` (`2026-12-11 20:56:57`, 파일 접근 제약으로 내부 열람 불가 → `❓ 확인 불가`)
- **선행 리뷰**: [review_qa01_05_node_inventory_20261212.md](file:///C:/Workspace/AA_git/reviews/review_qa01_05_node_inventory_20261212.md) (`2026-12-12 20:25`)
- **기준**: [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) (`2026-12-12 17:1x`) 3.0(A9~A19), 3.0.2, 3.5, 3.6, 5절, 7절, 8.2~8.3절, 9절

---

## 2. 총평

**Architect 관점 총평**: `QA-01~05`의 설계안을 통합한 노드 구성(`업무 노드 소계 15대 / 확대 23대` + 인프라 `브로커 [3]`, `LB [2]`, `DB 감시 [3]`, DB 4종 `10대`, `영상 저장소 1식`, `장치망 1Gbps/2Gbps+`)은 **성능·가용성·확장성·자원 격리를 균형 있게 맞춘 타당한 토폴로지**다. ① 지연 민감 경로(`대여·반납 3대`, `N+2`)를 CPU/I/O-대기 집약 경로(`후속 처리 6대 51 core`, `장비 감시 3대 20 core`, `조회 3대 15 core`)와 물리 노드로 분리하고, ② `16 vCPU × 70% = 11.2 core` 가용 기준에 따라 모든 업무 노드 산정식이 1대 장애 조건(`5대 × 11.2 = 56 > 51`, `10대 × 11.2 = 112 > 102`, `3대 × 11.2 = 33.6 > 30`)까지 정확히 들어맞으며, ③ 선행 리뷰([review_qa01_05_node_inventory_20261212.md](file:///C:/Workspace/AA_git/reviews/review_qa01_05_node_inventory_20261212.md))의 `업무 노드 소계` 분리, `"예비 = 평소에도 처리하는 N+1 여유분"` 정의, `QA-04 4대 증설 조건`, `"1식"` 정의도 `4장 1059~1078행`에 깔끔하게 반영되었다.

다만 **새로 추가된 종합 배치도(`그림 4-25`)와 `DB 감시/확대 규모 DB 용량`·`5장 Deployment` 간 정합성을 교차 검증한 결과, Major 2건과 Minor 4건**이 확인되었다.
1. **(Major M1 — `그림 4-25`의 `연결 상한 150` 표기 및 `후속 처리 → 키오스크` 경로 누락)**:
   - `그림 4-25`([node_overview_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png))가 `대여·반납 노드 → 거래 DB` 선을 **`연결 상한 150`**으로 합쳐 적어, `QA-01 ③`([95~100행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L95-L100))·`5장 272행`이 반납 연결 고갈 방지를 위해 **`반납 전용 70`과 `대여·예약 80` DB 계정을 분리**한 핵심 격리 원칙과 어긋난다.
   - 또한 `그림 4-25`에서 `후속 처리 노드 → 대여소 장치망` 선(`촬영·표시 / 영상 상한 500Mbps`)이 **`거치대 카메라`에만 연결되고 `키오스크` 갈래(`C7`, `UC-01 단계 13·A3`)가 빠져** `4장 1057행` 범례("거치대 카메라·키오스크는 후속 처리 노드가 직접 연결")·`그림 5-15`와 어긋난다.
2. **(Major M2 — `장비 상태 DB [2]` 장애 감시·승격 주체 누락 및 확대 규모 `정산·장비 상태 DB` 용량 근거 부족)**:
   - `5장 317행`은 `장비 상태 DB 서버 [2]`(`Primary 1 + 비동기 대기 1`)가 `"원본이 멈추면 승격된다(QA-02)"`고 적었으나, `DB 감시 노드 [3]`(`C18`, `5장 278·313행`, `그림 4-25`, `그림 5-15`)은 **`거래·정산 DB`에만 연결**되어 있어 `장비 상태 DB` 원본 장애를 누가 다수결로 판정·승격하고 2노드 split-brain을 막는지 정의되지 않았다(구간 lease와 장비 상태가 담긴 DB이므로 승격 경로가 비면 `QA-04` 복구가 불완전해진다).
   - 아울러 `4장 1078행`은 확대 규모(2배) DB 수직 확장 조건을 **`거래 DB`(`560→1,120건/s`)에 대해서만** 적고, 똑같이 단일 원본 구성인 **`정산 DB` (`260→약 520건/s` + 매시간 대사)**와 **`장비 상태 DB` (`2만/s` 조회 연계 부하)**의 확대 규모 용량·대기 사양·시험 통과 기준을 누락했다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (제출 DOCX 내부는 `❓ 확인 불가`) |
| Major | 2 | ① `그림 4-25`의 `연결 상한 150` 표기(`반납 70·대여·예약 80` 분리 위반) 및 `후속 처리 → 키오스크` 연결 누락([그림 4-25](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png), [4장 1057행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1057)), ② `장비 상태 DB [2]` 장애 감시·승격 주체(`C18`) 누락 및 확대 규모 `정산 DB`·`장비 상태 DB` 수직 확장·시험 기준 누락([4장 1070~1078행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1070-L1078), [5장 278·313·317행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L278)) |
| Minor | 4 | ① `그림 4-25` `Load Balancer → 대여·반납` `관리자 조치` 누락 및 `5장` 공용 `1Gbps` 장치망 회선 총량 연결 보완, ② `대여·반납 노드` 최악 2대 동시 장애 시 1대당 `50만~100만` 상시 TCP 연결 자원 검증 보완([5장 265·308행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L265)), ③ `그림 5-15`(`12:15`) vs `gen_ch5_deployment.py`(`12:16`) 최신 재생성 확인 및 `그림 4-25`와의 차이 안내, ④ 4장 `노드 구성 종합` 추가 분량·`그림 4-25` 가독성(`6pt`+)·DOCX(`12-11`) 동기화 확인 |

---

## 3. 이전 지적 반영 현황 (`review_qa01_05_node_inventory_20261212.md` 기준)

| 이전 지적 (`2026-12-12 20:25` 리뷰) | Markdown 및 도식 최신본 (`2026-12-12 20:2x`) | 제출 DOCX (`2026-12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| 1. [중간] `애플리케이션 노드 합계`에 큐 브로커 포함(18/26대) | `4장 1059·1067~1068행`에서 `업무 노드 소계(15대/23대)`로 분리하고 브로커 3대를 인프라 행으로 이동 | 직접 대조 불가 | ✅ 해결 / ❓ 확인 불가 |
| 2. [중간] `"예비"` 의미(대기 vs N+1 여유분) 혼재 | `4장 1059행` 표 위에 `"예비 = 평소에도 처리하는 N+1 여유분, 대기 서버 아님"`과 `"1대 + 예비 2대"` 뜻 명시(`5장 256·308~311행`과 일치) | 직접 대조 불가 | ✅ 해결 / ❓ 확인 불가 |
| 3. [중간] QA-04 1.5% 조건부 4대 증설 명확화 | `4장 1065행`에 `"총 4대로 늘려 모두 처리. 이때 5장 C8 노드당 상한·Multiplicity·그림 5-15도 함께 바꾼다"` 명시(`5장 310행`과 일치) | 직접 대조 불가 | ✅ 해결 / ❓ 확인 불가 |
| 4. [중간] 확대 규모 DB 수직 확장 가정 및 대기 DB 사양 | `4장 1078행`에 `거래 DB` 동기 대기 동등 사양 및 확대 시험 통과 조건(`70%`, `P95 50ms`, `복제 지연 1초`) 추가. 단 `정산 DB`·`장비 상태 DB` 확대 용량과 `장비 상태 DB` 감시 주체는 누락 → 신규 Major M2 | 직접 대조 불가 | ⚠️ 부분 반영 / ❓ 확인 불가 |
| 5. [낮음] `"1식"` 저장소·브로커 장애 도메인 | `4장 1059·1075행`에 `"저장소 서비스 단위라 대수로 세지 않음, 3중 복제를 서로 다른 랙에 둠"` 명시 | 직접 대조 불가 | ✅ 해결 / ❓ 확인 불가 |

---

## 3-1. 장 간 연결 대조표 (A9~A19 중 노드 구성 종합 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A9 | 2.3 Assumptions → 노드·저장소 수치 | ✅ | `16 vCPU·70%(11.2 core)`, `200만/400만 대`, `30일` 보관(`130TB/260TB`), `1Gbps/2Gbps+` 회선이 `4장 1053~1078행`·`5장 265~318행`과 일치 |
| A10 | 2.1.2 EE 품질 수준 → 노드·경로 | ✅ | `결제 대행 500/s` vs `후속 300/s + 대여·반납`, `관제·정비·상담 1..1,300`, `이용자 동시 10만`, `장치 50만..100만`이 `그림 4-25`·`그림 5-15`와 일치 |
| A11 | 1.3 BG 목표치 → 4·5장 용량 산정 | ✅ | `대여·반납 2.3 core(3대)`, `후속 처리 51/102 core(6/11대)`, `장비 감시 20/40 core(3/5대)`, `조회 15/30 core(3/4대)` 모두 `1대 장애 시 70% 상한` 검증 통과(단 `장비 감시` 1.5% 여유 조건부 4대 명시) |
| A13 | 3.1 공유 데이터 → 4개 DB·저장소 배치 | ✅ | 4개 DB 서버(`거래`·`정산`·`장비 상태`·`조회용 복제본`) + `영상 저장소` + `InspectionQueue` 브로커에 13종 공유 데이터가 누락 없이 배치(`5장 312~318행`) |
| A15 | 4장 종합 → 5장 Deployment View | ⚠️ | 업무 노드 `3·6·3·3`·인프라 대수·`N+1`/`Primary`/`warm spare`/`Active·Standby` 표기가 1:1 일치. 단 `그림 4-25`의 `연결 상한 150`과 `키오스크` 누락(Major M1), `장비 상태 DB` 감시 주체(Major M2) 보정 필요 |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec | ✅ | `대여·반납(3)`, `후속 처리(4)`, `장비 감시(1)`, `조회(없음, 범위 밖)`가 `5장 308~311·322행`과 1:1 일치(`그림 4-25`는 Ch4 수준이라 `예약처리` 포함, 범례로 구분) |
| A18 | 2.1.1 Interface → 5.3 Comm. Path | ✅ | `C1~C18` 방향(`Client → Server`)·Protocol·Multiplicity가 Port stereotype 및 `3·6·3·3` 대수와 일치(`C18`의 `장비 상태 DB` 제외 여부는 Major M2) |
| A19 | 전체 ID·명칭 일관성 | ✅ | `그림 4-25` `"한글 (영문)"`, `그림 5-15`·`5장 302~322행` `"영문"` 및 노드 이름(`대여·반납 노드`, `후속 처리 노드`, `장비 감시 노드`, `조회 노드` 등) 일관 |

---

## 3-2. 멘토 코멘트 대조 (노드 구성 종합 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M6 | 약점을 비용으로 설명 | ✅ | `업무 노드(15→23대)`·`브로커(3대)`·`DB/LB/감시(13대)`·`회선(1→2Gbps+)`까지 인프라 단위로 분리해 비용 영향이 투명함 |
| M7 | 큰 결정부터 순차적 결정 | ✅ | `QA-01~05`의 개별 결정을 최종 노드/DB/네트워크 통합 표([1061~1076행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1061-L1076))와 `그림 4-25`로 수렴한 뒤 `5장 Deployment`로 연결 |
| M8~M10 | 근거·시험·질문 방어 | ⚠️ | `N+1` 여유, `1.5% → 4대` 조건, `거래 DB` `70%·50ms`·분할 기준(`자전거 ID`) 방어는 우수하나, `장비 상태 DB [2]` 감시·승격 주체와 확대 규모 `정산·장비 상태 DB` 사양 근거는 보완 필요(Major M2) |
| M11~M13, M16 | 흑백·범례·구조 비교 | ⚠️ | `그림 4-25`·`그림 5-15` 모두 흑백·범례 완비. 단 `그림 4-25`의 `연결 상한 150`과 `후속 처리 → 키오스크` 선 누락 보완 필요(Major M1) |

---

## 4. Critical

- 확인된 Critical 결함 없음. (제출 DOCX 내부는 접근 권한 제약으로 미확인 → `❓ 확인 불가`)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `그림 4-25`의 `연결 상한 150` 표기 및 `후속 처리 → 키오스크` 연결 누락<br>([그림 4-25](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png), [4장 95~100·1057행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1057), [5장 73·266·272행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L272)) | **현재**: ① `그림 4-25`에서 `대여·반납 노드 [3] → 거래 DB 서버 [3]` 선의 라벨이 **`반납·대여 커밋 / 연결 상한 150`**으로 하나로 합쳐 적혀 있다. ② `그림 4-25`의 `후속 처리 노드 [6] → 대여소 장치망` 선(`촬영·표시 / 영상 상한 500Mbps`)은 **`거치대 카메라 [50만..100만]`에만 연결**되고 `키오스크 [50만..100만]`로 가는 갈래가 없다.<br>**문제**: ① `QA-01 ③`([95~100행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L95-L100))과 `5장 73·272행`은 대여·예약 폭주 시에도 반납 연결이 고갈되지 않도록 DB 접속 계정을 **`반납 전용 70`과 `대여·예약 80`으로 분리**했으나, `연결 상한 150` 표기는 단일 공용 풀처럼 보여 설계 의도와 충돌한다. ② `4장 1057행` 범례("거치대 카메라·키오스크는 후속 처리 노드가 직접 연결") 및 `5장 그림 5-15`(`C7` 두 갈래)와 도식이 불일치한다.<br>**권장**: `그림 4-25`(`node_overview_deployment.drawio`)에서 ① 해당 선 라벨을 **`반납 전용 70 · 대여·예약 80`**(또는 `연결 상한 반납 70·대여 80`)으로 고치고, ② `대여·반납 노드`처럼 `후속 처리 노드`의 `촬영·표시` 선도 **`거치대 카메라`와 `키오스크` 양쪽에 갈라 연결**해 범례·`그림 5-15`와 일치시킨다. |
| M2 | `장비 상태 DB [2]` 장애 감시·승격 주체 누락 및 확대 규모 `정산·장비 상태 DB` 수직 확장 근거 부족<br>([4장 1070~1078행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1070-L1078), [5장 278·313·316~317행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L278), [그림 4-25](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png), [그림 5-15](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png)) | **현재**: ① `4장 1073행`·`5장 317행`은 `장비 상태 DB 서버 [2]`를 `원본 1 + 비동기 대기 1`로 두고 `"원본이 멈추면 승격된다(QA-02)"`고 적었으나, `DB 감시 노드 [3]`(`C18`, `5장 278·313행`, `그림 4-25`, `그림 5-15`)은 **`거래·정산 DB`에만 연결**되어 있다. ② `4장 1078행`은 확대 규모(2배) DB 수직 확장 전제·성능 시험 통과 기준(`쓰기 70% 이하·P95 50ms·복제 1초`)·분할 기준을 **`거래 DB`(`560→1,120건/s`)에 대해서만** 적고, 똑같이 단일 원본 구성인 `정산 DB`(`260→약 520건/s`+매시간 대사)와 `장비 상태 DB`(`2만/s` 감시 연계 부하)의 확대 규모 기준을 빠뜨렸다.<br>**문제**: ① 2대뿐인 `장비 상태 DB` 쌍에는 다수결 증인(`DB 감시 노드`) 연결이 없어 원본 장애 시 누가 승격을 판정하고 split-brain을 막는지(`QA-04` 구간 lease와 상태가 저장된 DB의 복구 경로)가 비어 있다. ② 확대 규모에서 `정산 DB`·`장비 상태 DB` 단일 원본의 처리 용량 한계와 대기 DB 동등 사양 여부가 검증되지 않았다.<br>**권장**: ① `DB 감시 노드 [3]`(`C18`)이 `장비 상태 DB 서버 [2]`도 함께 감시·승격한다면 `C18`(`5장 278·313행`, `그림 4-25`, `그림 5-15`)에 `장비 상태 DB`를 포함하고(원본이 비동기 대기 1대보다 앞선 로그가 일부 유실될 수 있는 점도 명시), 별도 방식이면 승격 주체를 밝힌다. ② `4장 1078행`에 확대 규모 `정산 DB`·`장비 상태 DB`의 대기 DB 동등 사양 및 쓰기/읽기 사용률 70% 이하 시험 기준을 함께 추가한다. |

---

## 6. Minor

| 위치 | 현재 → 문제 → 권장 |
| --- | --- |
| `그림 4-25` `Load Balancer` `관리자 조치` 라벨 & `5장` 공용 `1Gbps` 장치망 총량 연결<br>([그림 4-25](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png), [4장 1076행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1076), [5장 265~268·306행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L265)) | **현재**: ① `그림 4-25`의 `Load Balancer → 대여·반납 노드` 선이 `«HTTP·TCP» 대여·예약 요청, 태그 통보 연결`만 적어 `관리자 조치`(`C2→C5`)가 빠졌고, `앱 푸시` 선 라벨(`반납 확정 알림`)은 `E1·E3` 확인 필요 알림까지 포괄하지 못한다. ② `5장 266~268·306행`은 `C7 상한 500Mbps`와 `C8 상한 300Mbps`만 적고 이 둘이 **공용 `1Gbps` 장치망 회선** 안에 들어가는 근거(`4장 1076행`)를 적지 않았다.<br>**권장**: `그림 4-25` 라벨에 `관리자 조치`를 보태고, `5장 267행`(`C7`/`C8` 비고)에 `"장치망 수신 회선 1Gbps 안의 상한(확대 시 2Gbps+)"`을 한 줄 연결. |
| `대여·반납 노드` 2대 동시 장애 시 1대당 `50만~100만` 상시 TCP 연결 검증<br>([4장 1063행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1063), [5장 265·308행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L265)) | **현재**: `5장 265행`(`C5`)은 1대 장애 시 남은 2대가 `약 25만(확대 50만)`개씩 받는다고 적었으나, `대여·반납 노드 [3]`은 교체 전 **2대 동시 장애(`1대 + 예비 2대`)**를 전제하므로 최악 1대 생존 시 `50만(확대 100만)`개 상시 TCP 연결을 받아야 한다.<br>**권장**: `5장 265·293행`에 2대 장애 시 1대당 최대 `50만(확대 100만)` 연결을 위한 OS 파일 디스크립터·Netty 소켓 메모리 사양 확인을 부기. |
| `그림 5-15`(`12:15`) 재생성 확인 및 `그림 4-25`·`그림 5-15` 관계 명확화<br>([그림 5-15](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png), [gen_ch5_deployment.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py)) | **현재**: `gen_ch5_deployment.py`(`12-12 12:16:14`)가 `ch5_deployment.png`(`12-12 12:15:49`)보다 뒤 시각이며, `그림 4-25`는 `UC-01~05` 외 `예약처리`를 포함하고 `C15`(후속→복제본)·`C11a`(재투입)를 생략하는 등 `5장` 상세도와 의도적으로 추상화 차이를 둔다(범례에 이유 기재됨).<br>**권장**: `gen_ch5_deployment.py`로 `ch5_deployment.png`를 최종 재생성하고, Major M1·M2 수정 시 `그림 4-25`·`그림 5-15`를 함께 반영. |
| 4장 끝 분량·`그림 4-25` 가독성(`6pt`+)·제출 DOCX(`12-11`) 확인 필요 | **현재**: `그림 4-25` 추가로 4장 `노드 구성 종합`([1052~1078행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1052-L1078))의 Word 쪽 수 증가 및 `16:9` 폭 축소 시 글자 크기(`6pt` 이상) 확인이 필요하며, 제출 DOCX(`12-11 20:56`)는 내부 열람 불가(`❓ 확인 불가`)다.<br>**권장**: 최신 `md`·도식 반영 후 제출 DOCX 갱신 및 Word 내보내기 기준 가독성·쪽수 최종 점검. |

---

## 7. 팀 협의가 필요한 사항

1. **`장비 상태 DB [2]`의 장애 감시·승격 방식 (Major M2)**:
   - **선택지 A (권장)**: `DB 감시 노드 [3]`(`C18`)이 `거래·정산 DB`와 함께 `장비 상태 DB [2]`도 감시해 다수결로 `비동기 대기 1대`를 승격하도록 `5장 278·313행`·`그림 4-25`·`그림 5-15`를 보완한다(단 비동기 복제라 최근 수 건 유실·다음 주기 회복을 명시).
   - **선택지 B**: `장비 상태 DB`는 자동 승격 대신 운영자 수동 전환(그동안 `QA-04` 감시 일시 중단 허용)으로 두고, `5장 317행`의 `"원본이 멈추면 승격된다(QA-02)"`를 `"운영자 전환"` 또는 잔여 위험으로 수정한다.

---

## 8. 체크리스트

- [x] `업무 노드 소계(15대/23대)` 분리, `"예비 = 평소에도 처리하는 N+1 여유분"` 정의, `"1식"` 의미, `QA-04 4대 조건` 반영 완료
- [x] `16 vCPU × 70% = 11.2 core` 기준 `대여·반납(3)`, `후속 처리(6/11)`, `장비 감시(3/5)`, `조회(3/4)` 산술 및 `1대 장애` 수용 검증 통과
- [x] 4장 `노드 구성 종합`과 5장 `Deployment Specification` 노드·인프라 대수·역할(`N+1`, `Primary`, `warm spare`, `Active·Standby`, `리더·복제`) 1:1 일치
- [ ] **Major M1**: `그림 4-25` `연결 상한 150` → `반납 전용 70 · 대여·예약 80` 수정 및 `후속 처리 → 키오스크` 연결 추가
- [ ] **Major M2**: `장비 상태 DB [2]` 승격·감시 주체(`C18` 연결 여부) 명확화 및 `4장 1078행` 확대 규모 `정산·장비 상태 DB` 용량·시험 기준 보완
- [ ] `그림 4-25` `관리자 조치`·`5장 1Gbps` 총량·`N+2` 최대 소켓 수 부기 및 `ch5_deployment.png`·제출 DOCX·Word 가독성(`6pt`+) 최종 확인

---

## 반영 결과

| 항목 | 판단 | 반영 내용 |
| --- | --- | --- |
| M1-① 연결 상한 150 | 동의 | 그림 4-25 대여·반납 → 거래 DB 선 글을 "연결 상한 반납 70·대여 80"으로 수정 |
| M1-② 후속 처리 → 키오스크 누락 | 동의하지 않음 | 그림 4-25(20:04 이후 판)에 촬영 선에서 갈라져 키오스크로 가는 선이 이미 있음. 수정 없음 |
| M2-① 장비 상태 DB 승격 주체 | 동의 | 선택지 A 채택: DB 감시 노드가 장비 상태 DB도 감시·승격. 5장 C18(3 → 3, 3 → 2)·DB 감시 노드·장비 상태 DB 설명, 4장 노드 구성 종합 표, 그림 4-25·그림 5-15(C18 선 추가)에 반영. 비동기 대기라 마지막 몇 건이 빠질 수 있으나 다음 조회 주기와 구간 lease 재획득으로 회복됨을 명시 |
| M2-② 확대 규모 정산·장비 상태 DB | 부분 동의 | 4장 표 아래 문단에 대기 DB 동일 사양과 확대 시험의 처리 용량 70% 이하 확인을 한 문장으로 추가 |
| Minor ① 관리자 조치·확인 필요·1Gbps | 동의 | 그림 4-25 Load Balancer 선에 관리자 조치, 앱 푸시 선에 확인 필요 추가. 5장 C7·C8에 장치망 수신 회선 1Gbps 안의 몫 명시 |
| Minor ② 2대 장애 시 리더기 연결 | 동의 | 5장 C5에 남은 1대가 약 50만(확대 100만) 연결을 받는 경우와 연결 수 상한의 부하 시험 확인 추가 |
| Minor ③ 그림 5-15 재생성 | 동의 | gen_ch5_deployment.py에 C18(장비 상태 DB) 추가 후 재생성 |
| Minor ④ 쪽수·DOCX | 보류 | 이번에 다루지 않음 |

## 그림 5-15 추가 검토 반영 (2026-12-12)

| 항목 | 반영 내용 |
| --- | --- |
| C11b 화살표 방향 | 5장 그림 5-15 범례에 "C11b는 작업이 흐르는 방향(브로커 → 후속 처리 노드)으로 그렸고 구독 연결은 후속 처리 노드가 연다" 예외 추가 |
| 원통 범례 | "원통 = DB·큐·저장소"를 "원통 = DB·저장소"로 수정(큐는 아티팩트로 표기) |
| 장치망 테두리 연결 | "대여소 장치망 테두리에 닿는 선 = 그 안의 장치 모두(C8, 장치 4종)" 추가 |
| 그림 4-25와의 차이 | 4장 그림 4-25 범례에 "예약처리·대여소조회는 UC-01~05 범위 밖이라 그림 5-15에는 그리지 않는다" 추가 |
| 라벨 배치(선택) | 보류: 생성 스크립트의 선 배치 조정이 필요해 이번에는 하지 않음 |
