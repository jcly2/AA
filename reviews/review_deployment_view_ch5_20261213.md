# 5장 Deployment View 리뷰 (`2026-12-13 16:38` 커밋 `96d37f7` 기준)

## 1. 대상과 기준

- **대상 본문**: [architectural_design_description.md](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md) (`2026-12-13 16:37:59`, 커밋 `96d37f7`), `Deployment View` (`Deployment Model` [291~331행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L291-L331), `Deployment Specification` [333~355행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L333-L355))
- **대상 도식**:
  - `그림 5-17`: [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png) (`2026-12-12 23:35`, `5878×3822 px`), [ch5_deployment.drawio](file:///C:/Workspace/AA_git/report/diagrams/draw_io/ch5_deployment.drawio) (`197 cells`, 최상위 박스 겹침 `0건`), 생성 스크립트 [gen_ch5_deployment.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py) (`2026-12-12 23:33`)
- **교차 확인**:
  - 2장: [system_overview.md](file:///C:/Workspace/AA_git/report/02-System_Overview/system_overview.md) (`External Entity 10종`, `External Interface 9종`), [system_context.mmd](file:///C:/Workspace/AA_git/report/diagrams/system_context.mmd)
  - 3장: [architectural_driver.md](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md) (`공유 데이터 13종` [137~151행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L137-L151), `QA-01~05`)
  - 4장: [architectural_design_decision.md](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md) (`노드 구성 종합` [1052~1078행](file:///C:/Workspace/AA_git/report/04-Architecture_Design_Decision/architectural_design_decision.md#L1052-L1078), `그림 4-25`, `그림 4-21`)
  - 5장: `5.1 Structure View`([1~205행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L1-L205), [gen_ch5_structure.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_structure.py)), `5.2 Behavior View`([behavior_uc01_inspect.puml](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_inspect.puml))
- **제출본(DOCX)**: [2026년 AA 4차 인증과제 Final 리포트 조창래.docx](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx) (`2026-12-11 20:56:57`) — 내부 XML 확인 결과 `Deployment View` 텍스트(`ProcessReturn` 등)는 있으나 최신 `그림 5-17`은 미반영(`Has 그림 5-17: False` → 본문·도식 최신본과 미동기화)
- **선행 리뷰**: 본 문서 직전 초판(`2026-12-13 16:30:40`), [review_node_summary_20261212.md](file:///C:/Workspace/AA_git/reviews/review_node_summary_20261212.md)
- **기준**: [ch5_writing_review_criteria.md](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md) (`2026-12-13`), [review_guide.md](file:///C:/Workspace/AA_git/guides/review_guide.md) `3.0(A10, A13, A15, A17~A19)·3.0.1·3.0.2·3.5·7절·8.2·8.3·9절`

---

## 2. 총평

커밋 `96d37f7`(`2026-12-13 16:38`)은 직전 리뷰(`16:30`)에서 지적된 **애플리케이션 노드 4종 Spec의 `예비도 평소 처리에 참여(모두 처리 N+k)` 명시([341~344행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L341-L344))**, **앱 푸시 서버 행의 이용자 알림 보완([353행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L353))**, **그림 5-17 범례의 `«artifact»` 범위 설명 추가([298행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L298))** 를 깔끔하게 반영했다. 아울러 `DB 감시 노드 [3]`이 `거래·정산·장비 상태 DB` 모두에 `C18`(`3 → 3, 3 → 2`)로 연결되어 4장·5장 간 구조 일관성도 확보되었다.

전체 배치는 2장 External Entity 10종과 External Interface 9종, 4장 `노드 구성 종합`의 노드 대수(`15대` 업무 노드 + `LB [2]·브로커 [3]·DB 감시 [3]·DB 4종 [10대]·영상 저장소 [1식]`), 5.1 Structure View의 BL 컴포넌트(`4+4+1+1`), Protocol·상시/동시 연결 수·실행 환경 QA 근거(`Tomcat 10`, `Netty`, `JRE 17`, `HAProxy`, `keepalived`, `PostgreSQL 16`, `AMQP`, `Ceph RGW`, `RHEL 9`)를 빠짐없이 연결한다. 다만 **리뷰 가이드 8.2절의 `C11b` 브로커 전달 방향 규칙 불일치(Major 1건)** 와 **`대여·반납 노드`의 `Tomcat 10` 내부 아티팩트 집중 배치·`«artifact»` 가이드 기준 불일치·3장 `[공유 데이터]` 3종 누락·`6pt` 가독성 위험 등 Minor 6건**이 남아 있다.

| 등급 | 건수 | 요약 |
| --- | ---: | --- |
| Critical | 0 | 확인된 Critical 없음 (단 제출 DOCX `12-11`에는 최신 `그림 5-17` 미반영) |
| Major | 1 | `C11b`가 `후속 처리 노드 → 브로커`(`6 → 3`)로 그려져 브로커에서 나가는 경로가 없음([review_guide.md 574행](file:///C:/Workspace/AA_git/guides/review_guide.md#L574)·4장 `그림 4-21`·5장 `그림 5-10`과 방향 불일치) |
| Minor | 6 | ① `대여·반납 노드` `ProcessReturn`·`RecoverInterrupted`가 `Tomcat 10 («HTTP»)` 안에만 배치됨(`Netty` 빈 상자), ② `«artifact»` 범위·조회 노드에 대한 `review_guide.md` 479·573행과 `ch5_writing_review_criteria.md` 32·188행 불일치, ③ 3장 `[공유 데이터]` 3종(`[정비 대상 목록]`·`[요금 정책]`·`[확인 필요 목록]`) DB 매핑 누락, ④ Spec의 단말 Multiplicity·`후속 처리` 등록 lease 전담 1대·`조회용 복제본` 2대 근거·`조회 노드` `QA-11`/`C13·C14`·`LB` 전환 시간 용어 차이, ⑤ `331행` `C2` 표현 부정확·`C6·C7` 분기 `*` 누락·`gen_ch5_deployment.py` `그림 5-15` 잔존·자유 서술 압축 검토, ⑥ `그림 5-17`(`5878×3822 px`) 축소 시 `6pt` 미만(`~1.9~2.9 pt`) 우려 및 DOCX(`12-11`) 미동기화 |

---

## 3. 이전 지적 반영 현황 (`2026-12-13 16:30` 리뷰 및 `12-12` 노드 종합 리뷰 기준)

| 이전 지적 | 현재 Markdown 및 도식 (`2026-12-13 16:38`, `96d37f7`) | 제출 DOCX (`12-11 20:56`) | 판정 (md / docx) |
| --- | --- | --- | --- |
| [16:30 M1] `그림 5-17` Artifact가 BL만 표시해 `review_guide.md` 573행과 불일치 | [298행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L298) 범례에 `FC·GW·DAC`는 `Structure View`와 같음을 명시(`ch5_writing_review_criteria.md` 188행과 정합). 단 `review_guide.md` 573행은 아직 미개정(m-2·7절) | `그림 5-17` 없음 | ⚠️ 부분 반영 / ❌ 미반영 |
| [16:30 M2] `Deployment Specification`에서 `N+k` 평소 처리 참여 불명확 | [341~344행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L341-L344) 4개 애플리케이션 노드 모두에 `"예비도 평소 처리에 참여한다(모두 처리 N+k)"` 추가 완료 | `12-11` 이전 판 | ✅ 해결 / ❌ 미반영 |
| [16:30 Minor #1] 중앙·하단 경로 밀집 및 축소 판독성 | `ch5_deployment.png` 논리 폭 `2880 px` 유지로 축소 시 `6pt` 미만 위험 잔존(m-6) | `그림 5-17` 없음 | ❌ 미해결 / ❌ 미반영 |
| [16:30 Minor #2] `앱 푸시 서버` Spec에 이용자 알림 누락 | [353행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L353)에 `반납 확정·예약 취소·결제 실패·환불 완료 알림을 이용자에게 전달` 추가 완료 | `12-11` 이전 판 | ✅ 해결 / ❌ 미반영 |
| [16:30 Minor #3] `C4/C5` 업무 전달 vs `health check` 구분 | [305~306행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L305-L306) `상대 선택` 열에 `health check` 구분되어 있으며 표 유지 | — | ✅ 유지 |
| [12-12 M2] `장비 상태 DB [2]`의 `DB 감시 노드` 연결(`C18`) 누락 | `그림 5-17` `DW → EDB` (`C18 «SQL» 3 → 2`), [320·346행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L320) 반영 완료 | `그림 5-17` 없음 | ✅ 해결 / ❌ 미반영 |

---

## 3-1. 장 간 연결 대조표 (`Deployment View` 범위)

| # | 연결 | 판정 | 근거 (직접 확인한 내용) |
| --- | --- | --- | --- |
| A10 | 2.1.2 EE 품질 수준 → 5.3 경로·사양 | ✅ | 장치 4종 `[각 50만..100만]`, 응답 시간(`잠금 1초·촬영 2초·상태 0.5초`), 결제 대행 `500건/s`, 이용자 동시 `10만`, 관리자 `1..1,300`(`100+1,000+200`) 일치 |
| A13 | 3.1 `[공유 데이터]` → 5.3 DB 서버 매핑 | ⚠️ | `[대여 정보]`·`[자전거 상태]`·`[정산]`·`[장비 상태]` 등 10종(4~5장 추가 포함)은 매핑됐으나, 3장 13종의 **`[정비 대상 목록]`·`[요금 정책]`·`[확인 필요 목록]`** 이 347~350행 DB Description에서 누락(m-3) |
| A15 | 4장 Decision·종합 → 5.3 View | ✅ | `QA-01~05` 선택안, 업무 노드 `3·6·3·3`, 인프라 대수·역할(`N+k`, `Primary/warm spare`, `Active/Standby`, `리더/복제`), `C18` `장비 상태 DB` 감시, `1Gbps` 내 `500/300Mbps` 일치 |
| A17 | 5.1 BL 컴포넌트 → 5.3 Spec·Artifact | ✅ | `대여·반납(4)`, `후속 처리(4)`, `장비 감시(1)`, `조회(1)`가 `5.1` BL 층·`그림 5-17` `«artifact»`·`341~344·355행`과 1:1 일치(`FC·GW·DAC`는 범례에 따라 생략) |
| A18 | 2.1.1 Interface·5.1 Port → 5.3 Comm. Path | ⚠️ | 2장 9종 External Interface와 5.1 Port stereotype이 `C1~C18`과 대응되나, **`C11b` 방향**(`6 → 3` vs `3 → 6`, M1)과 **`331행` `C2` 범위 밖 설명**(m-5) 보완 필요 |
| A19 | 전체 ID·명칭 일관성 | ⚠️ | 노드·컴포넌트 영문명·인터페이스명 일관. 단 [gen_ch5_deployment.py](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py#L1) 1행 주석에 구 번호 `그림 5-15` 잔존(m-5) |

---

## 3-2. 멘토 코멘트 대조 (`Deployment View` 범위)

| # | 멘토 코멘트 | 판정 | 위치 및 근거 |
| --- | --- | --- | --- |
| M6 | 약점을 비용으로 설명 | ✅ | 노드 수(`[3]·[6]·[3]·[3]`), 인프라(`LB [2]·브로커 [3]·DB 감시 [3]·DB 10대·영상 1식`)와 `1Gbps` 상한을 모두 드러냄 |
| M12 | 그림 색 최소화 | ✅ | `그림 5-17` 흑백(`#F1F1F1` 채움) 통일 |
| M13 | 모든 그림에 범례 | ✅ | [298행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L298)에 노드·실행 환경·`[n]`·`{…}`·`«artifact»`·실선·점선·갈림 범례 완비 |
| M15 | 장 간 정합성 | ⚠️ | `C11b` 방향(`M1`), `Tomcat 10` 내부 아티팩트 배치(`m-1`), `[공유 데이터]` 3종(`m-3`) 보완 시 완전 정합 |

---

## 4. Critical

- 확인된 Critical 결함 없음. (단 제출본 [2026년 AA 4차 인증과제 Final 리포트 조창래.docx](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx)는 `12-11` 버전으로 최신 `그림 5-17`이 반영되어 있지 않음)

---

## 5. Major

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| M1 | `C11b` 브로커 전달 경로 방향 불일치<br>([그림 5-17](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png), [313행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L313), [gen_ch5_deployment.py 277~280행](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py#L277-L280)) | **현재**: `그림 5-17`과 표 `313행`이 `C11b`를 **`후속 처리 노드 → 후속 작업 큐 브로커`** (`AF → MQ`, `6 → 3`, `구독, 큐 리더`)로 그렸다. 그 결과 `후속 작업 큐 브로커`에는 들어오는 화살표만 3개(`C11a` 2개 + `C11b` 1개) 있고 **나가는 경로가 하나도 없다**.<br>**문제**: [review_guide.md 574행](file:///C:/Workspace/AA_git/guides/review_guide.md#L574)(§8.2)은 *"방향은 먼저 보내는 쪽 → 받는 쪽이다. 브로커가 소비자가 맺은 구독 연결 위에서 작업을 보내면 브로커 → 소비자로 그리고, 적재(C11a)와 전달(C11b)을 다른 경로로 나눈다. 4장 그림과 Sequence의 방향이 같아야 한다. 브로커에 들어오는 경로만 있고 나가는 경로가 없으면 지적한다"*고 명시한다. 4장 `그림 4-21`과 5장 `그림 5-10`([behavior_uc01_inspect.puml 27행](file:///C:/Workspace/AA_git/report/diagrams/puml/ch5/behavior_uc01_inspect.puml#L27))도 작업 전달은 `브로커 → 후속 처리 노드` 방향이다(반면 `그림 5-4` Structure View는 `InspectionFrontController`에 요구 Port `rInspectionDelivery`를 두어 연결 개시 기준과 충돌).<br>**권장**: 리뷰 기준에 맞추려면 `C11b` 방향을 **`후속 작업 큐 브로커 → 후속 처리 노드` (`3 → 6`)** 로 바꾸고 비고에 *"후속 처리 노드가 연 구독 연결 위 전달·연장·ack"*를 명시한다. 만약 연결 개시(`Client → Server`) 기준을 유지하기로 결정하면 `review_guide.md` 574행과 4장 `그림 4-21`의 기준 차이를 7절 결정으로 문서화한다. |

---

## 6. Minor

| # | 위치 | 현재 → 문제 → 권장 |
| --- | --- | --- |
| m-1 | `대여·반납 노드` 내 BL 아티팩트 실행 환경 오배치<br>([그림 5-17](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png), [gen_ch5_deployment.py 76·203~205행](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py#L76-L77)) | **현재**: 생성 스크립트 76행(`k == 0`에만 `inner` 호출) 때문에 `ProcessReturn`, `ProcessRental`, `ProcessReservation`, `RecoverInterrupted` **4개 아티팩트 모두 `«web server» Tomcat 10 («HTTP»)` 상자 안에만** 그려지고 `«TCP server» Netty («TCP»)` 상자는 비어 있다. `ProcessReturn`은 리더기 TCP(`Netty`)로, `RecoverInterrupted`는 내부 2초 스케줄러(`JRE 17`)로 실행된다.<br>**권장**: `Tomcat 10`과 `Netty`를 프로토콜 수신 층으로 두고 4개 BL 아티팩트는 그 아래 공통 `«Java runtime» JRE 17` 위에 두거나, 처리 경로(`HTTP` vs `TCP`)에 맞춰 아티팩트를 분리 배치한다. |
| m-2 | `«artifact»` 범위·조회 노드 기준 문서 간 불일치<br>([298행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L298), [review_guide.md 479·573행](file:///C:/Workspace/AA_git/guides/review_guide.md#L573), [criteria 32·188행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L188)) | **현재**: `그림 5-17`은 BL 컴포넌트만 `«artifact»`로 그리고 `298행` 범례에 `FC·GW·DAC`는 `Structure View`와 같다고 명시해 `ch5_writing_review_criteria.md` 188행과는 일치한다. 그러나 `review_guide.md` 573행은 여전히 `FC·GW·DAC 포함 1:1`을 요구하며, `479행` 역시 `조회 노드`를 Structure View 없는 노드로 적고 있다.<br>**권장**: 현재 5장 방식을 유지할 경우 `review_guide.md` 479·573행을 `ch5_writing_review_criteria.md` 32·188행과 일치하도록 갱신한다(7절 협의 연동). |
| m-3 | `Deployment Specification`의 3장 `[공유 데이터]` 3종 누락<br>([347~350행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L347-L350), [3장 137~151행](file:///C:/Workspace/AA_git/report/03-Architectural_Drivers/architectural_driver.md#L137-L151)) | **현재**: 3장 `[공유 데이터]` 13종 중 **`[정비 대상 목록]`**, **`[요금 정책]`**, **`[확인 필요 목록]`** 이 `거래 DB`·`정산 DB`·`장비 상태 DB` Description(`347·349·350행`)에 빠져 있다.<br>**권장**: `Component List`와 일치하게 거래 DB(`347행`)에 `[정비 대상 목록]`·`[확인 필요 목록]`(이상 태그·반납/자전거 확인 필요)을, 정산 DB(`349행`)에 `[확인 필요 목록]`(대사 불일치·수기 확인 대상)과 `[요금 정책]` 소관 DB를 명시한다. |
| m-4 | Spec의 단말 Multiplicity·인스턴스 역할·근거·용어 보완<br>([328·337~348행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L337-L348)) | **현재**: ① `이용자 단말`(`337행`)·`관리자 단말`(`338행`) Name 열에 `[*]`·`[1..1,300]`이 없고 `관리자 단말` 설명에 수량/역할 근거가 없다. ② `후속 처리 노드 [6]`(`342행`)에 평소 **"등록 lease(10초)를 가진 1대가 등록·대사 전담"** 이라는 인스턴스 역할 구분([review_guide.md 581행](file:///C:/Workspace/AA_git/guides/review_guide.md#L581))이 약하다. ③ `조회용 복제본 서버 [2]`(`348행`)에 왜 2대인지(읽기 분산·1대 장애 대비) 근거가 빠졌다. ④ `조회 노드 [3]`(`344행`)은 `QA-11`도 적었으나 그림에는 `QA-01`만 있고, Spec에 `정산·장비 상태 DB` 읽기가 생략되었다. ⑤ `Load Balancer` 전환이 `328행`("약 1초 안에")과 `340행`("3초 무응답이면", 그림은 `Standby(warm spare)`)에서 표현이 다르다.<br>**권장**: Spec 행 이름과 설명의 수량·인스턴스 역할·구성 근거·용어를 그림 5-17 및 4장과 맞춘다. |
| m-5 | `331행` `C2` 설명 부정확, `C6·C7` 끝 `*`·스크립트 주석 번호·자유 서술<br>([294~355행](file:///C:/Workspace/AA_git/report/05-Architectural_Design_Description/architectural_design_description.md#L294-L355), [gen_ch5_deployment.py 1·250~253행](file:///C:/Workspace/AA_git/report/diagrams/tools/gen_ch5_deployment.py#L250-L253)) | **현재**: ① `331행`이 `C2`를 `"범위 밖 기능(UC-06~15)만 쓰는 경로"`로 묶었으나 관리자 조회 요청은 `C4`를 거쳐 `조회 노드` `pQueryRequest «HTTP»`를 탄다(`200~201행`). ② `그림 5-17`에서 `C6·C7`의 `키오스크` 분기선 끝에 `*`가 생략되었다(`label=''`). ③ `gen_ch5_deployment.py` `1행` docstring에 `그림 5-15`가 남아 있다. ④ `294·322·324~329·331·355행` 자유 서술과 `298행` 7줄 범례는 양식("제시된 Diagram 및 표 양식만 작성") 대비 분량을 압축할 여지가 있다.<br>**권장**: `331행`에서 `C2` 대신 `대여·반납 노드의 C5 중 관리자 조치`로 정리하고, 분기선 `*`·스크립트 주석 `그림 5-17`·문장 압축을 정비한다. |
| m-6 | `그림 5-17` 축소 가독성(`6pt` 미만 우려) 및 제출 DOCX(`12-11`) 미반영<br>([ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png), [기준 245행](file:///C:/Workspace/AA_git/guides/ch5_writing_review_criteria.md#L245)) | **현재**: [ch5_deployment.png](file:///C:/Workspace/AA_git/report/diagrams/draw_io/png/ch5_deployment.png)는 `5878×3822 px`(논리 폭 `2880 px`, `fontSize=12`)로 A4 세로 폭(`~450 pt`) 삽입 시 약 `1.9 pt`, 가로 페이지(`~700 pt`)에서도 약 `2.9 pt`로 줄어 `6pt 이상` 기준(`245행`)에 못 미칠 위험이 크다. 또한 [제출 DOCX](file:///C:/Workspace/AA_git/submissions/final/2026년%20AA%204차%20인증과제%20Final%20리포트%20조창래.docx)(`12-11`)에는 `그림 5-17`이 아직 없다.<br>**권장**: Word 내보내기 기준 가독성(`6pt` 이상, 필요 시 글자 확대·가로 배치·노드 간격 압축)을 확인하고 최신본으로 DOCX를 갱신한다. |

---

## 7. 팀 협의가 필요한 사항

1. **`C11b` 브로커 전달 방향 기준 확정 (Major M1)**:
   - **선택지 A (권장, 가이드·4장·Sequence 일치)**: [review_guide.md 574행](file:///C:/Workspace/AA_git/guides/review_guide.md#L574), 4장 `그림 4-21`, 5장 `그림 5-10`에 맞추어 `C11b`를 **`후속 작업 큐 브로커 → 후속 처리 노드` (`3 → 6`)** 로 바꾼다(구독 연결 위 전달임을 비고에 명시).
   - **선택지 B (연결 개시 `Client → Server` 기준 유지)**: `그림 5-4` `rInspectionDelivery`와 동일하게 연결 개시 기준을 택한다면 `review_guide.md` 574행의 *"브로커에 들어오는 경로만 있고 나가는 경로가 없으면 지적"* 문구를 팀 결정으로 수정한다.
2. **`«artifact»` 범위 및 `조회 노드` 가이드 문서 동기화 (`m-2`)**:
   - `ch5_writing_review_criteria.md` `32·188행`과 현재 5장(`BL`만 아티팩트 표시, `조회 노드` Structure View 포함)으로 확정했다면 `review_guide.md` `479·573행`을 함께 갱신한다.

---

## 8. 체크리스트

- [x] 커밋 `96d37f7` 반영 확인 (`N+k 모두 처리`, `앱 푸시` 이용자 알림, `«artifact»` 범례, `DB 감시 → 장비 상태 DB` `C18`)
- [x] `그림 5-17` ↔ `2장 External Entity 10종 / External Interface 9종` 및 `5.1 Structure View` BL 컴포넌트 일치 확인
- [ ] **Major M1**: `C11b` 브로커 전달 방향(`브로커 → 후속 처리 노드` `3 → 6` vs 가이드 개정) 결정 및 수정
- [ ] **Minor m-1~m-5**: `대여·반납 노드` `Tomcat/Netty` 아티팩트 배치, `[공유 데이터]` 3종 DB 매핑, Spec 단말 수량·인스턴스 역할·근거·용어 통일, `331행` `C2`·`C6/C7 *`·스크립트 주석 `그림 5-17` 정비
- [ ] **Minor m-6**: `그림 5-17` Word 축소 가독성(`6pt`+) 검증 및 제출 DOCX(`12-11`) 최신본 동기화
