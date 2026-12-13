# 4·5장 전체 SW Architect 리뷰 (`2026 AA 11월 Final 리포트 작성안내 updated` · `양식 v4.2` 기준)

## 1. 대상과 기준

- **대상 본문**:
  - 4장: [architectural_design_decision.md](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md) (`2026-12-13 15:53`, 1,078행)
  - 5장: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 16:49`, 커밋 `306b791`, 355행)
- **대상 도식**:
  - 4장: `그림 4-1 ~ 4-25` ([node_overview_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/node_overview_deployment.png), [qa01_da1_structure.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/qa01_da1_structure.png) ~ `qa05_da2_behavior.png`)
  - 5장: `그림 5-1 ~ 5-8`([ch5_structure_rental_strict.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png) 등), `그림 5-9 ~ 5-16`([behavior_uc05_settle.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml) 등), `그림 5-17`([ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png), [gen_ch5_deployment.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py))
- **제출본(DOCX)**: [2026년 AA 4차 인증과제 Final 리포트 조창래.docx](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) (`2026-12-11 20:56:57`, 170,624자, 코멘트 67건, 변경 추적 `w:del=0`/`w:ins=0`) — 목차 기준 4장 `41~108쪽`(67쪽), 5장 `108~145쪽`(37쪽). 최신 `그림 4-25`, `5.1.4 조회 노드`, 최신 `5.2` 수정, `그림 5-17` 미반영.
- **교차 확인**: 1~3장([system_overview.md](file:///C:/Workspace/AA_git/report/02-System_Overview/system_overview.md), [architectural_driver.md](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md))
- **선행 리뷰**: [review_ch4_20261206.md](file:///C:/Workspace/AA_git/reviews/review_ch4_20261206.md), [review_ch5_20261210.md](file:///C:/Workspace/AA_git/reviews/review_ch5_20261210.md), [review_ch4_ch5_architecture_20261213.md](file:///C:/Workspace/AA_git/reviews/review_ch4_ch5_architecture_20261213.md) (`17:04`)
- **평가 기준**:
  - [2026 AA 11월 Final 리포트 작성안내 updated.pdf](file:///C:/Workspace/AA_git/references/lectures/feedback/2026%20AA%2011월%20Final%20리포트%20작성안내%20updated.pdf) ([전사본](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md) pp.15–97)
  - [2026 AA 인증과제-보고서-양식-v4.2.pdf](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf) (`pp.3–4, 19–31` `<작성 방법>`)
  - 보조 체크: [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md), [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md)

---

## 2. 총평

아키텍처 설계의 **공학적 깊이와 논리적 연결성**은 매우 높은 수준이다. 4장은 `QA-01`에서 노드·저장소 분리라는 가장 큰 골격을 먼저 정하고(멘토 M7), `QA-02~05`에서 lease·세대 펜싱·write-ahead·부분 고유 제약·적응형 조회·복제 큐를 정량 계산(core·연결 풀 상한·대역 상한·소요 시간)과 함께 구체화했으며, 5장은 이를 `Structure(Simplified/Strict + Component List)`·`Behavior(UC-01~05 + QA-02 장애 인수)`·`Deployment(C1~C18 + Specification)`로 추적 가능하게 실현했다.

반면 **보고서 양식·작성안내 준수 및 전 장 관점의 구조 일관성** 측면에서는 다음 핵심 위험이 남아 있다.
1. **분량·서식 규정 초과 및 제출본 미동기화 (Critical)**: 4장 페이지 제한(Goal `0.5쪽`·Approach `2쪽`·Decision `1쪽`) 대비 실제 [DOCX(12-11)](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) 기준 **4장 67쪽**(Approach List 각 `8~11쪽`, Decision 각 `3~5쪽`)이며, 5장은 **`(제시된 Diagram 및 표 양식만 작성)`** 규정에 비해 자유 서술·추가 표(`Comm. Path` 등)가 많다. 또한 `12-11` DOCX에는 최신 `그림 4-25`, `5.1.4 조회 노드`, 최신 `5.2` 수정, `그림 5-17`이 아직 반영되지 않았다.
2. **4장 설계 방법론·비교 일관성 틈**: ADD Iteration 1의 **Reference Architecture 선택/적합성 근거**(작성안내 p.60·65)가 빠져 있고, `QA-02 DA #2`가 목표 QA(이중 처리 0건)를 못 지키는 약점을 안은 채 비교 대상이 되었으며, 4장 내 **규모 기준(`200만 대 80초` vs `400만 대 200초`)** 과 **UML 표기(`Port 없음` vs `Port·○·반원`)** 가 절마다 혼용된다. `QA-05` 1단계 전술 필터링 표(`892~911행`)도 가용성 전술 일부만 붙여 불완전하다.
3. **5장 3-View 정합성 잔여 결함**: `5.1`의 `ProcessReservation` 고립(범위 기준 이중성), `5.2` 시퀀스의 **인자 `: Type`·계층 번호(`1.0, 1.1`) 생략** 및 `UC-05` 등록 lease 펜싱·취소 예약 매시간 대사 누락, `5.3` [그림 5-17](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png)의 `Netty` 빈 상자(`ProcessReturn`의 `Tomcat 10` 오배치)와 `C11b` 방향 역전이 남아 있다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 1 | 제출본 [DOCX(`12-11`)](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) 최신 4·5장 Markdown·도식(`그림 4-25`, `5.1.4 조회 노드`, `5.2`, `그림 5-17`) 미동기화 및 4장 분량 제한(`67쪽`) 대폭 초과 |
| Major | 8 | **[4장 4건]** ① ADD Iteration 1 Reference Architecture 근거 부재, ② `QA-02 DA #2` 목표 QA 미충족 및 불공정 비교, ③ `QA-05` 1단계 전술 표 불완전·전술 분류 혼용, ④ 4장 내 규모(`200만` vs `400만`) 및 UML 표기 불일치<br>**[5장 4건]** ⑤ 양식 p.23 `"Diagram 및 표 양식만 작성"` 대비 자유 서술·추가 표 과다, ⑥ `5.1` 범위 기준 이중성 및 `ProcessReservation` 고립, ⑦ `5.2` 인자 `: Type`·계층 번호 생략 및 `UC-05` `leaseEpoch`·취소 예약 대사 누락, ⑧ `5.3` `그림 5-17` `Netty` 빈 상자(`Tomcat 10` 오배치) 및 `C11b` 브로커 방향 역전 |
| Minor | 6 | ① 4장 `Decision` 설계 원칙 위반(Deviation) 명시 누락, ② `QA-04 DA #2` 현재 규모(`200만 대`) 장애+단절 여유 `1.5%` 및 `그림 4-25`와의 범위 차이, ③ `5.1` `«enumeration»` 미분리·컴포넌트 약어 혼용, ④ `5.3` Spec 단말 `[n]` 누락 및 `331행` `C2` 범위 밖 표현 부정확, ⑤ `5.2`/`5.3` 초대형 도식 축소 시 `6pt` 미만 가독성 위험, ⑥ md 제목 번호 계층(`4.1.1`~`5.3.2`) 평탄화 |

---

## 3. 이전 지적 반영 현황 (선행 리뷰 및 `17:04` 종합 리뷰 기준)

| 이전 지적 | 현재 Markdown 및 도식 (`12-13 16:49`, `306b791`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [ch4 12-06] 20개 도식 번호·캡션·범례·UML View 정리 | `그림 4-1 ~ 4-25` 번호·캡션·범례 및 draw.io·PUML PNG 생성 완료(단 절별 Port 표기법은 혼재 → Major #4) | `그림 4-25` 없음 | ⚠️ 부분 반영 / ❌ 미반영 |
| [17:04 M3] `UC-05 E1` 24시간 초과 `"수기 확인 대상"` DAC 호출 | [behavior_uc05_settle.puml 93~95행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L93-L95)(`16:08`)에 `applyPaymentResult(paymentId, "수기 확인 대상")` 반영(단 `137행`·`A5` 취소 측 정리 확인 필요) | `12-11` 이전 판 | ✅ 해결(결제 쪽) / ❌ 미반영 |
| [17:04 M1·M2] `UC-05` 등록 `leaseEpoch` 펜싱 & 취소 예약 매시간 대사 | `behavior_uc05_settle.puml 33~45행`과 `136행` 여전히 `leaseEpoch` 인자 및 취소 예약 대사 없음 | `12-11` 이전 판 | ❌ 미해결 / ❌ 미반영 |
| [17:04 M6] `Deployment Spec` N+k 평소 처리·공유 데이터 3종·`C11b` 설명 | 커밋 `96d37f7`·`306b791`(`313·341~349행`)에서 `예비도 평소 처리(N+k)`, `[정비 대상 목록]`·`[확인 필요 목록]`·`[요금 정책]`, `등록 lease 1대`, `C11b` Client 설명 반영 완료(단 `그림 5-17` 화살표 역전은 잔존 → Major #8) | `12-11` 이전 판 | ⚠️ 부분 반영 / ❌ 미반영 |

---

## 3-1. 장 간 연결 대조표 (`4장 ↔ 5장 ↔ 1~3장`)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A13 | 3.1 `[공유 데이터]` 13종 → 4장 저장소·5장 Spec | ✅ | 4장 `103~111행` 및 5장 `347~350행`(`306b791` 반영)에 `[정비 대상 목록]`·`[요금 정책]`·`[확인 필요 목록]` 포함 13종 모두 매핑됨 |
| A14 | 3.2 `QA-01~05` → 4장 `Design Goal` | ✅ | `QA-01~05` 각각 `Design Goal`에서 부하·예산·장애 요인을 구체화함(단 `QA-01`과 `QA-04`의 규모 기준 `200만 vs 400만`은 서두 통일 필요) |
| A15 | 4장 `Decision` → 5장 3-View | ⚠️ | 핵심 Tactic 대부분 5장에 반영되었으나, `UC-05` 등록 `leaseEpoch`·취소 예약 대사 누락(`M7`) 및 `4장 그림 4-1·4-25`의 `ProcessReservation` 결제 연결과 `5.1` 불일치(`M6`) |
| A16 | 3.1 `UC-01~05` → 5.2 `Sequence` | ⚠️ | `UC-01~05` 전체 + `QA-02` 장애 인수 작성 완료. 단 메시지 `: Type`·계층 번호(`1.0`) 생략(`M7`) |
| A17 | 5.1 BL 컴포넌트 → 5.3 `Deployment Spec` | ✅ | `대여·반납(4)`, `후속 처리(4)`, `장비 감시(1)`, `조회(1)`가 `341~344·355행` 및 `그림 5-17` `«artifact»`와 1:1 일치 |
| A18 | 2.1.1 Interface·5.1 Port → 5.3 `Comm. Path` | ⚠️ | `C1~C18` 프로토콜·방향 대응되나 `C11b` 브로커 전달 방향(`6 → 3` vs `그림 4-21·5-10`의 `3 → 6`) 및 `331행` `C2` 범위 밖 표현 보완 필요 |
| A19 | 전체 ID·명칭·번호 일관성 | ⚠️ | 영문 컴포넌트·인터페이스명 일관. 단 `md` 제목 계층 번호(`4.1.1`~`5.3.2`) 평탄화 및 [DOCX(`12-11`)](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) 미동기화 |

---

## 3-2. 멘토 코멘트 대조 (4·5장 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M6 | 약점을 비용으로 설명 | ✅ | 노드 수(`[3]·[6]·[3]·[3]`), 인프라(`LB [2]·브로커 [3]·DB 감시 [3]·DB 10대·영상 1식`), `1Gbps` 증설 등 비용 귀결 명확 |
| M7 | 큰 결정부터 순차 결정 | ✅ | `QA-01` 노드·DB 분리 결정 후 `QA-02~05` 순차 구체화. 단 `ADD Iteration 1` Reference Architecture 연결 서두 보완 필요 |
| M8~M10 | 관련 QA 평가·대책·면접 근거 | ✅ | `QA-01~05`·표 밖 QA·위험 대책·부하 시험 기준 상세 |
| M11~M13 | 흑백·범례·차이 강조 | ✅ | 흑백 통일·모든 그림 범례 완비(단 초대형 도식 가독성 검증 필요) |
| M14, M16 | Approach 2~3개, 구조 비교 | ⚠️ | 모두 2개 대안의 구조 비교이나, `QA-02 DA #2` 목표 QA 미충족(`M2`) 및 4장 내 UML 표기 불일치(`M4`) 해소 필요 |
| M15 | 정합성 | ⚠️ | `C11b`, `Tomcat/Netty`, `ProcessReservation`, `UC-05` `leaseEpoch`/대사 및 DOCX 동기화 필요 |

---

## 4. Critical

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| C1 | 제출본 [DOCX(`2026-12-11`)](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) 미동기화 및 4장 분량 제한 초과<br>([양식 v4.2 p.19–22](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf), [작성안내 p.82–84](file:///C:/Workspace/AA_git/references/lectures/feedback/2026%20AA%2011월%20Final%20리포트%20작성안내%20updated.pdf)) | **현재**: ① 평가 대상인 `DOCX`(`12-11`, 170,624자)는 목차 기준 4장 `41~108쪽`(67쪽), 5장 `108~145쪽`(37쪽)이나, 최신 Markdown의 `그림 4-25`·`5.1.4 조회 노드`·`5.2` 수정본·`그림 5-17`이 반영되어 있지 않다(`Has 그림 4-25: False`, `Has 그림 5-17: False`). ② 양식은 `Design Goal 0.5쪽`·`Approach별 2쪽`·`Decision 1쪽`을 요구하지만 DOCX 실제 분량은 Goal `~1쪽`, Approach List `8~11쪽`, Decision `3~5쪽`으로 3~5배 초과했다.<br>**문제**: 최신 설계 수정본(4장 종합·조회 노드·Behavior·Deployment)이 제출본에 없으면 평가 점수(4장 40% + 5장 35% + 추적성 10%)에 누락이 발생하며, 과도한 분량 초과는 양식 기준 감점 요인이다.<br>**권장**: 4장 각 절의 5장 중복 산문·세부 시험 서술을 압축해 분량 초과를 줄이고, 아래 Major 항목을 반영한 최신 Markdown·고해상도 PNG로 DOCX를 재구성한다(3장 Delta 형광펜·`[Pre-Final]` 메모 및 `6장 Epilogue 1쪽 이내` 함께 검증). |

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | **[4장]** ADD Iteration 1 Reference Architecture 검토 근거 부재<br>([4장 서두](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1-L5), [작성안내 p.60, p.65](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L592-L607)) | **현재**: `4.1 QA-01`에서 바로 노드 분리를 시작하며, `작성안내 p.65`(ADD 3.0 Iteration 1)의 **Reference Architecture + Deployment Pattern 기반 초기 전체 구조** 도출이나 적합성 판단이 4장·5.3 어디에도 없다.<br>**문제**: 평가 안내 흐름(초기 기준 구조 위에 Tactic/Pattern을 쌓는 과정)과의 연결 고리가 약해 전체 구조가 어떻게 도출되었는지 첫눈에 드러나지 않는다.<br>**권장**: 4장 첫머리 또는 5.3 서두에 후보 Reference Architecture(예: 계층 분산 웹/이벤트 서비스) 검토 결과 및 QA 기반 프로젝트 고유 기준 구조를 채택한 Fit/Gap 요약(3~4줄 표)을 추가한다(기존 설계를 바꾸지 않는 절충안). |
| M2 | **[4장]** `QA-02 DA #2` 목표 QA 미충족 및 불공정 비교<br>([4장 421·435·453행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L421), [양식 p.20](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf), [작성안내 p.78](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L742-L756)) | **현재**: `QA-02 DA #2`(Active-Passive 체크포인트) 설명(`421행`)과 Decision 표(`435행`)에서 *"기존 처리 노드의 늦은 잠금·해제 명령은 펜싱으로 막지 못해 대여 기록 없이 자전거가 풀릴 수 있다"*고 적었다.<br>**문제**: `DA #2` 스스로 목표 QA(QA-02 ③ 이중 처리/정합성 0건)를 지키지 못하는 후보안으로 남았다(`작성안내 p.78` "Design Goal을 달성할 수 있는 대안만 비교" 위반 위험). 또한 `DA #1`에 적용한 `"명령 직전 lease/heartbeat 유효시간 확인 후 차단"`을 `DA #2`에 넣지 않아 비교가 불공정하다.<br>**권장**: `DA #2`에도 heartbeat/시간창 만료 전 장치 명령 차단 조건을 동일하게 적용해 목표 QA를 만족시킨 상태에서 체크포인트 동기 지연·대기 노드 유휴 비용·split-brain 복구 복잡도로 공정 비교한다. |
| M3 | **[4장]** `QA-05` 1단계 전술 필터링 불완전 & 전술 분류 혼용<br>([4장 221·892~911·928행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L892-L911), [작성안내 p.75, p.88](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L695-L707)) | **현재**: ① `QA-05` 1단계 표(`892~911행`)가 "성능 전술을 Design Goal로 거르기" 표 끝에 `Availability(②)` 4행만 붙여, 브로커 3대 다중 복제의 근거인 **`Passive Redundancy`**, **`Heartbeat`**, **`Rollback`** 등 가용성 전술 전체 필터링이 빠져 있다(`905·928행`은 성능 전술 `Maintain Multiple Copies of Data`로 브로커 복제를 설명). ② `QA-01 DA #2`(`221행`)의 `"노드마다 P1 전용 core"`는 자원 증설(`Increase Resources`)보다 자원 배분(`Schedule Resources`)에 해당한다.<br>**문제**: Design Goal ②(작업 유실 0)가 가용성 이슈임에도 관련 전술 검토가 누락돼 보이며, 강의 전술 정의와 분류가 어긋난다.<br>**권장**: `QA-05` 1단계 표를 성능 전술과 가용성 전술 두 부분으로 나누어 `Passive Redundancy`(브로커 3대 복제) 등을 빠짐없이 판정하고, `QA-01 DA #2` P1 core 예약의 전술 표기를 바로잡는다. |
| M4 | **[4장]** 규모 기준(`200만 vs 400만`) 및 4장 내 UML 표기 불일치<br>([4장 17~26·122·666~826·1052~1078행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L17-L26), [작성안내 p.78](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L742-L756)) | **현재**: ① `QA-01`은 `200만 대·80초(50 core)`, `QA-04`는 `400만 대·80초/200초(100/40 core)`, `QA-02·03·05`는 `200만 대`로 비교해 `4.6 노드 구성 종합` 전까지 노드 대수가 앞뒤로 어긋난다. ② 같은 4장 안에서 Structure 그림(`그림 4-1·4-4` vs `4-15·4-18`)과 Deployment 그림(`그림 4-3·4-6·4-7·4-9·4-11` vs `4-13·4-16·4-19·4-21·4-23`)의 Port·○·반원·점선 화살표 표기법이 절마다 다르다.<br>**문제**: `작성안내 p.78`의 View 비교 일관성과 문서 전체 `Consistency` 원칙을 해쳐 독자가 노드 수와 인터페이스 의미를 일관되게 읽기 어렵다.<br>**권장**: 4장 비교 기준 규모(예: 현재 200만 대 + 확대 400만 대 검증)를 서두에 통일 선언하고, 4장 내 모든 Deployment·Structure 도식의 UML 표기 수준을 하나로 통일한다. |
| M5 | **[5장]** `"제시된 Diagram 및 표 양식만 작성"` 대비 자유 서술·추가 표 과다<br>([5장 2~48·66~73·110~115·232~289·300~331·355행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L2-L48), [양식 p.23](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf)) | **현재**: 양식 5장 제목 자체가 `(제시된 Diagram 및 표 양식만 작성)`인데, `5.1` 노드마다 `설계 기법`·`Multiplicity` 문단, `5.2` UC별 4장 반영 불릿, `5.3` 추가 표(`Comm. Path` 표 `300~320행`)·`연결 수`·`실행 환경` 불릿·7줄 범례가 포함되어 있다.<br>**문제**: 근거 설명 자체는 충실하나 4장과 내용이 겹치며, 양식의 `"Diagram 및 표 양식만 작성"` 지침을 엄격히 적용하는 평가자에게 감점 사유가 될 수 있다.<br>**권장**: 4장과 중복되는 기법/근거 서술을 대폭 줄여 그림 노트·컴포넌트/배포 표 칸 내부로 흡수하고, 5장은 Diagram + `Component List` + `Deployment Specification`(핵심 경로 표는 최소 보완) 중심으로 압축한다. |
| M6 | **[5장 5.1]** 범위 기준 이중성 및 `ProcessReservation` 고립 배치<br>([5장 4·83행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L4), [그림 5-2](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_structure_rental_strict.png), [양식 p.23](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf)) | **현재**: [4행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L4)은 `UC-01~05`와 `QA-01~05`만 그린다고 했으나 `조회 노드`(`UC-06~14` 전담)는 `QueryStation`과 요구 DAC Port를 전부 그린 반면, `대여·반납 노드`의 `ProcessReservation`은 `IReservation` 제공 Port만 있고 DB·결제 요구 Port가 전혀 없는 고립 컴포넌트로 남아 있다.<br>**문제**: Structure View에서 `ProcessReservation`의 역할·외부 의존성이 누락된 불완전 컴포넌트로 보이며(`양식 p.23` AD 달성 컴포넌트·인터페이스 식별 기준), `4장 그림 4-1·4-25`의 예약 수수료 결제 연결과도 일치하지 않는다.<br>**권장**: `조회 노드`와 동일 기준으로 `ProcessReservation`의 예약·결제 요구 포트를 추가하거나, 반대로 `4장`과 범위를 맞춰 `ProcessReservation`의 외부 연결 처리 기준을 통일한다. |
| M7 | **[5장 5.2]** 시퀀스 인자 `: Type`·계층 번호 생략 & `UC-05` `leaseEpoch`·취소 예약 대사 누락<br>([그림 5-9~5-16](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/), [behavior_uc05_settle.puml 33~45행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L33-L45), [양식 p.28](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf), [작성안내 p.45–48](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L426-L468)) | **현재**: ① `양식 p.28–29`·`작성안내 p.47–48` 예시는 **`1.1 엘리베이터배정(destFloor: int): int`** 형식으로 계층 번호(`1.0, 1.1`), 인자 `: Type`, 호출측 `: ReturnType`을 표기하나 `그림 5-9~5-16`은 순차 번호(`1, 2, 3…`)와 인자명만 적었다. ② `UC-05`([behavior_uc05_settle.puml 33~45행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc05_settle.puml#L33-L45), `136행`)는 `registerSettlements`·`registerRefunds`·`reconcileSettlements`에 `leaseEpoch` 펜싱이 없고, 매시간 대사가 확정 대여만 대조해 `UC-03 A2` 취소 예약 10분 초과 누락을 복구하지 못한다.<br>**문제**: 양식 p.28 시퀀스-인터페이스 일치 표기 규칙 미충족 및 `UC-05` 장애 인계 정합성 틈이 남는다.<br>**권장**: ① 모든 시퀀스 메시지에 `: Type`·반환 타입 및 계층 번호 표기 방침을 확정해 적용하고, ② `registerSettlements`·`registerRefunds`·`reconcileSettlements`에 `leaseEpoch` 검증과 취소 예약 대사를 추가한다. |
| M8 | **[5장 5.3]** `그림 5-17` `Netty` 빈 상자(`Tomcat 10` 오배치) & `C11b` 브로커 방향 역전<br>([그림 5-17](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png), [gen_ch5_deployment.py 76·277~280행](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py#L76), [양식 p.29–30](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf)) | **현재**: ① `대여·반납 노드`에서 `ProcessReturn`(TCP/Netty)·`RecoverInterrupted`(JRE 스케줄러) 포함 BL 아티팩트 4개 모두가 `«web server» Tomcat 10 («HTTP»)` 상자 안에만 들어가고 `«TCP server» Netty («TCP»)`는 비어 있다. ② [313행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L313)에 구독 연결 개시 설명을 추가했으나 `그림 5-17`에서는 `후속 작업 큐 브로커`로 들어오는 화살표(`C11a` 2개 + `C11b` 1개)만 있고 나가는 화살표가 없어 `4장 그림 4-21`·`5장 그림 5-10`(브로커 → 후속 처리 노드)과 방향이 반대다.<br>**문제**: 실행 환경과 아티팩트의 매핑 사실성이 어긋나며, 브로커 전달 경로가 4장·5.2와 시각적으로 충돌한다.<br>**권장**: ① 4개 BL 아티팩트를 공통 `JRE 17` 상자 안에 두거나 `Tomcat`(`HTTP`)·`Netty`(`TCP`)별로 분리 배치한다. ② `C11b`를 `브로커 → 후속 처리 노드`(`3 → 6`)로 통일하거나 연결 개시 기준을 4장·5.2와 재정렬한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | **[4장]** `Decision`의 설계 원칙 위반(Deviation) 명시 누락<br>([작성안내 p.79](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L757-L761)) | **현재**: 각 QA `선택` 문단에서 준수한 원칙(`Cohesion`, `Consistency` 등)은 잘 제시했으나, 작성안내 p.79가 함께 요구하는 **"트레이드오프로 위반/약화된 설계 원칙과 설명"** 은 원칙 명칭으로 정리되어 있지 않다.<br>**권장**: 각 Decision 선택 문단에 약화된 원칙(예: `QA-01 DA #1` 자원 공유 유연성/배포 단순성 약화, `QA-03 DA #1` 중앙 제어 일관성 약화 등)을 1문장 추가. |
| m-2 | **[4장]** `QA-04 DA #2` 현재 규모 `1.5%` 여유 & `그림 4-25` 범위 차이<br>([4장 817·1056·1065행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L817)) | **현재**: ① `200만 대·3대` 기준 지역 단절+노드 1대 장애 시 `22.1 / 22.4 core`로 여유가 `1.5%`(0.3 core)뿐이라 부하 시험 `5% 미만 시 4대 증설` 조건부다. ② `그림 4-25`는 `ProcessReservation`·결제 대행 경로를 그리나 5.1은 생략한다.<br>**권장**: 현재 규모 4대 고정 또는 시험 통과 게이트 명시 및 4·5장 범위 문구 통일. |
| m-3 | **[5장 5.1]** `«enumeration»` 미분리·명명 약어 혼용<br>([작성안내 p.32–33, p.37](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L291-L327), [5장 79~205행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L79-L205)) | **현재**: `작성안내 p.32–33` 예시와 달리 `FaultType`, `ServiceStatus`, `PaymentStatus`, `CancelStatus`, `BikeStatus` 등 상태/유형 집합이 별도 `«enumeration»` 정의 없이 설명 문자열(`"정비 필요"`, `"확인 필요"` 등)로만 흩어져 있으며, `FrontController`는 풀네임, `GW`·`DAC`는 약어를 혼용한다.<br>**권장**: 주요 열거형 정의 요약(표 또는 주석) 보완으로 타입 명세 완성도 제고. |
| m-4 | **[5장 5.3]** Spec 단말 `[n]` 누락 & `331행` `C2` 범위 밖 설명<br>([5장 331·337~338행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L331)) | **현재**: `337~338행` 단말 Name 열에 그림의 `[*]`·`[1..1,300]` 및 관리자 수량 근거가 빠졌고, `331행`은 `C2`를 `"범위 밖 기능만 쓰는 경로"`로 묶었으나 관리자 조회 요청은 `C4 → 조회 노드 QueryFrontController`로 연결된다(`대여·반납 노드의 C5 중 관리자 조치`가 범위 밖).<br>**권장**: 단말 행 `[n]`·수량 근거 추가 및 `331행` `C2` 문구 정정. |
| m-5 | **[5장 5.2/5.3]** 초대형 도식 축소 시 `6pt` 미만 가독성 위험<br>([작성안내 p.83](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L816-L819)) | **현재**: `그림 5-13`(1706×4078), `그림 5-14`(1835×4053), `그림 5-9`(1932×3313), `그림 5-4`(5954×3200), `그림 5-17`(5878×3822, 논리 폭 `2880 px`)을 Word 한 페이지 폭/높이에 축소 삽입하면 본문 글자가 약 `2~3 pt`로 줄어 판독이 어렵다.<br>**권장**: Word 실제 출력 200% 확대 판독성 점검 및 초대형 시퀀스 `ref` 분할·가로 배치/여백 축소 검토. |
| m-6 | **[4·5장]** Markdown 제목 번호 계층 평탄화<br>([양식 p.3–4](file:///C:/Workspace/AA_git/references/template/2026%20AA%20인증과제-보고서-양식-v4.2.pdf), [작성안내 p.86](file:///C:/Workspace/AA_git/guides/2026%20AA%2011월%20Final%20리포트%20작성안내.md#L846-L868)) | **현재**: `architectural_design_decision.md`와 `architectural_design_description.md` 모두 `4.1.1`~`4.6`, `5.1.1.1`~`5.3.2` 번호와 `###`/`####` 계층 없이 `##`로 평탄화되어 있어 Word 재변환 시 목차 계층을 수동 재적용해야 한다.<br>**권장**: DOCX 동기화 시 `Ctrl-F` 계층 목차와 jump 동작(`작성안내 p.83`)을 반드시 확인. |

---

## 7. 팀 협의가 필요한 사항

1. **4장 분량 압축 범위 (`C1`)**: 양식 제한(`Goal 0.5 / Approach 2 / Decision 1쪽`)을 엄수할지, 상세 수치 표는 유지하되 5장 중복 산문과 긴 부하 시험 절차를 부록/요약 표로 30~40% 감축할지 결정 필요.
2. **5장 `"제시된 Diagram 및 표 양식만 작성"` 준수 강도 (`M5`)**: 4장 결정 반영 요약 불릿, `Comm. Path` 추가 표, `Behavior` 인자 `: Type`·계층 번호(`M7`)를 양식 수준으로 엄격히 맞출지 결정 필요.
3. **`C11b` 브로커 전달 방향 & `ProcessReservation` 범위 (`M6`, `M8`)**: `C11b`를 `브로커 → 후속 처리 노드`로 통일할지, `ProcessReservation`에 요구 포트를 보태 `조회 노드`와 범위 기준을 맞출지 결정 필요.

---

## 8. 체크리스트

- [x] `4장` QA-01~05 `Design Goal → Design Approach(전술 1·2단계) → Decision(비교표·원칙·위험대책) → 노드 구성 종합` 구조 확인
- [x] `5장` 4종 노드 `Structure(Simplified/Strict + Component List)` · `UC-01~05 + QA-02` `Behavior` · `Deployment(Model + Spec)` 구조 확인
- [ ] **Critical C1**: 최신 4·5장 Markdown·고해상도 도식으로 [DOCX](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) 동기화 및 4장 분량 압축
- [ ] **Major M1~M4 (4장)**: ADD Iteration 1 Reference Architecture Fit/Gap, `QA-02 DA #2` 목표 QA 충족 비교, `QA-05` 1단계 가용성 전술 표 분리, 4장 규모·UML 표기 통일
- [ ] **Major M5~M8 (5장)**: 자유 서술 압축, `ProcessReservation` 고립 해소, `Behavior` `: Type`·계층 번호 및 `UC-05` `leaseEpoch`·취소 예약 대사 반영, `그림 5-17` `Tomcat/Netty` 배치·`C11b` 방향 정비
- [ ] **Minor m-1~m-6**: `Decision` 약화 원칙 명시, `«enumeration»`, `331행` `C2`·단말 `[n]`, 초대형 도식 `6pt+` 가독성 및 목차 jump 확인
