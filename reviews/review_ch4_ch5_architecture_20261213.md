# 4·5장 종합 아키텍처 리뷰

- **검토일**: 2026-12-13
- **대상**: `report/04-Architecture_Design_Decision/architectural_design_decision.md`, `report/05-Architectural_Design_Description/architectural_design_description.md` 및 관련 PlantUML·draw.io 원본
- **기준**: `2026 AA 11월 Final 리포트 작성안내 updated.pdf`(특히 pp. 82–83, 91–97), `2026 AA 인증과제-보고서-양식-v4.2.pdf`(4장 Design Decision 및 5장 Structure / Behavior / Deployment 양식), `guides/review_guide.md` §§3.0.2, 3.6, 8.2–8.3, `guides/report-template-analysis.md` §§5.4–5.6
- **범위 메모**: 1–3장은 QA·UC 요구사항 및 명칭·수치의 교차 기준으로만 활용했다. 이 리뷰는 문서 품질과 설계 정합성 검토이며 부하 시험 수행 결과를 대체하지 않는다.

## 1. 종합 판정

4장은 QA-01~05별로 문제 목표, 복수 설계 접근, 비교, 선택·위험 대응을 수치와 연결해 설명하고, 끝의 노드 구성 종합이 선택안을 5장으로 이어 주는 점이 좋다. 5장도 네 업무 노드의 Structure View와 Component List, 상세 UC 시퀀스, QA-02 장애 인수 흐름, Deployment View까지 갖추어 설계 추적성의 큰 틀은 마련되어 있다.

다만 현재 상태를 제출 가능 완료본으로 보기는 어렵다. **제출 폴더의 Final DOCX와 최신 Markdown이 실질적으로 다르며**, 5장 시퀀스/인터페이스에 남은 장애 복구·정산 일관성의 미정의, 일부 노드의 용량 여유가 얇거나 조건부인 점, Deployment 아티팩트와 인스턴스 역할 표기의 모호함을 정리해야 한다. 특히 최신 원본만 수정하고 제출본을 갱신하지 않으면 최종 평가 대상에 수정 사항이 반영되지 않을 수 있다.

| 등급 | 건수 | 요지 |
|---|---:|---|
| Critical | 1 | 제출 경로의 DOCX가 최신 4·5장 Markdown 및 그림과 불일치 |
| Major | 6 | 정산 등록 fencing·취소 환불 복구·24시간 수기 전환 미추적; failover 대여 무응답 결과와 인터페이스 불일치; QA-04 용량 여유 조건부; Deployment artifact/역할 표현의 불일치 |
| Minor | 4 | QA-05 큐 적체·prefetch 가정 검증, 시퀀스 타입 표기, 그림 축소 가독성, 템플릿 범위 밖 자유 서술 |

등급은 문서만으로 확인한 위험도다. Major는 설계 구현·운영 동작에 영향을 주거나 가이드 요구를 충족하는지 판정하기 어려운 사항을 뜻한다.

## 2. Critical — 제출본이 최신 설계와 불일치

### C1. Final DOCX를 최신 Markdown·그림으로 재생성해야 함

- **근거**: `submissions/final/2026년 AA 4차 인증과제 Final 리포트 조창래.docx` 내부 텍스트를 최신 4·5장 Markdown과 대조했다. DOCX에는 조회 노드를 Structure View 없이 Deployment View에만 둔다는 구 버전 서술이 있으나 최신 5장에는 조회 노드 Structure View 및 `QueryStation` Component List가 있다. DOCX는 이전 그림 번호(5-14, 5-15)를 가리키며 최신 Deployment 그림 5-17 참조가 없다. QA-01의 TransactionDAC 연결풀도 이전 값(통합 100)으로 남아 있고, 최신 QA-02 lease/fencing·QA-04 조건부 배치 등 최신 내용을 찾을 수 없었다.
- **영향**: 평가자가 읽는 제출본에 최신 구조·설계 결정이 반영되지 않아, 최신 Markdown에서 해결한 추적성·컴포넌트·배포 설명을 평가받지 못할 수 있다.
- **권고**: Markdown과 Diagram 원본을 기준 원본으로 확정하고 DOCX를 재생성한다. 그림 번호·목차·페이지 제한을 재확인한 후, 제출 폴더 DOCX에서 조회 노드, QA-01 수치, QA-02/04 변경, 5-17 배포도가 실제 반영됐는지 텍스트 대조한다.
- **제한**: DOCX 페이지 렌더러가 이 환경에 없어 페이지별 축소 가독성·페이지 수는 확인하지 못했다. 다만 내용 불일치는 직접 확인했다. 제출 DOCX가 실제 제출물이 아니라면 이를 제출 경로에서 제거하거나 최신 초안임을 분명히 해야 한다.

## 3. Major — 우선 보완 권고

### M1. QA-03 정산 등록 lease는 세대 fencing까지 명시해야 함

- **위치**: 5장 UC-05 Component List의 `ISettlementRecord`; UC-05 시퀀스의 등록·대사 흐름.
- **근거**: lease 갱신은 `RegistrationLease`의 세대를 반환하지만, `registerSettlements`, `registerRefunds`, `reconcileSettlements` operation에는 `leaseEpoch`가 없다. 중복 행 방지용 고유 키만으로는 이전 lease 보유자가 뒤늦게 깨어나 오래된 기준으로 대사·확인필요 기록을 쓰는 일을 막지 못한다.
- **권고**: 쓰기·대사 operation에 `leaseEpoch`를 넘기고 DAC가 현재 세대를 원자적으로 검증하도록 명세한다. 시퀀스에 구 세대 요청의 거부·재시도 경로를 나타낸다.

### M2. 시스템 귀책 취소 예약의 환불 등록 복구 구간이 닫혀 있지 않음

- **위치**: 5장 UC-05 정산 대상 조회 및 매시간 완전성 대사.
- **근거**: `readFaultCancelledReservations`는 직전 조회 시각에서 10분 겹쳐 읽지만, 매시간 `reconcileSettlements`가 확정 대여만 대사한다. 등록 노드 중단 또는 조회 복제 지연이 겹침 구간을 넘으면 UC-03 A2로 취소된 예약의 환불 대기 건을 후속 대사가 발견하지 못할 수 있다.
- **영향**: 일시 장애가 영구 미등록 환불로 남을 가능성.
- **권고**: 완전성 대사에 취소 예약 소스도 포함하고, 미등록 취소 건을 재등록하는 `reconcileRefunds` 또는 동등한 복구 절차·워터마크 정책을 정의한다. 조회 복제본 지연 상한과 겹침 기간의 근거도 함께 적는다.

### M3. 24시간 초과 수기 검토 전환의 저장 동작이 추적되지 않음

- **위치**: UC-05 E1 및 `IPaymentRecord`/SettlementDAC.
- **근거**: 3장 시나리오는 24시간 초과 시 결제·취소 기록을 `수기 확인 대상`으로 바꾸고 `[확인 필요 목록]`에 넣도록 한다. 5장에는 시간 조건 노트만 있고 이 상태를 실제 기록하는 DAC 호출·operation이 없다. `applySettlementResult`와 이후 대여 제한 조건도 이 상태를 명확히 다루지 않는다.
- **권고**: 상태 전환 operation 및 `[확인 필요 목록]` 동시 갱신을 Component List와 시퀀스에 추가한다. 수기 검토 중 재조회 중단, 사용자 대여 제한 여부, 검토 완료 후 상태 전이도 정의한다.

### M4. QA-02 failover 대여의 “상태 조회 무응답” 처리가 계약과 어긋남

- **위치**: `behavior_qa02_failover.puml` 마지막 노트와 5장 Rental Component List.
- **근거**: 그림은 잠금 상태 조회 무응답 시 `cancelRental(..., "잠금 응답 없음")`이 자전거 및 확인 필요 목록을 `확인 필요`로 기록하고 관제자에게 알린다고 설명한다. 그러나 Component List의 `ProcessRental.cancelRental`은 예약을 시스템 귀책 취소로 바꾸는 UC-02 흐름으로 설명되어 있고, 그 operation 계약에 장치 응답 불명 처리 및 확인 필요 기록이 없다. 확정·취소·확인 필요가 같은 이름의 동작에 섞이면 예약 취소·환불까지 잘못 트리거될 수 있다.
- **권고**: 대여 결제/예약 취소와 장치 잠금 불명 상태 보정을 분리한다. 예: `markRentalNeedsReview`와 같은 명시 operation을 TransactionDAC/EquipmentStatusDAC 책임에 맞춰 정의하고, 시퀀스의 상태·목록·알림 쓰기를 실제 호출로 표시한다.

### M5. QA-04 감시 노드 수는 명시된 고장 조합에서 여유가 1.5%뿐이며 최종 배치는 시험 조건부

- **위치**: 4장 노드 구성 종합 QA-04 행 및 5장 Deployment multiplicity/C8.
- **근거**: 3개 감시 노드에서 지역 단절과 노드 1대 장애가 함께 발생할 경우 약 22.1 core를 나머지 2대의 22.4 core 상한으로 처리한다고 계산해 여유가 약 1.5%다. 4장은 부하 시험 여유가 5% 미만이면 4대로 늘린다고 적지만, 5장 배치는 현재 3대로 고정되어 있다.
- **영향**: 작은 추정 오차·재시도·GC/OS 비용으로 목표 부하를 넘을 수 있다. 시험 전에는 선택 배치가 QA를 만족한다고 확정할 수 없다.
- **권고**: 장애 조합에서의 실측 CPU·응답시간·재조회 backlog 기준을 통과 게이트로 정의하고, 실패 시 4노드 multiplicity와 C8 및 모든 연계 표/그림을 함께 갱신한다. 3노드를 최종안으로 유지한다면 유효 여유와 안전계수를 계산 근거와 함께 제시한다.

### M6. Deployment View의 Artifact 정책과 N+1 역할 표기가 4장/가이드와 모호하게 엇갈림

- **위치**: 5장 그림 5-17, Deployment Specification; 4장 종합 그림 4-25.
- **근거**: `review_guide.md` §8.2는 노드 내 Artifact와 Structure 컴포넌트(FC/GW/DAC 포함)를 1:1로 대응시키도록 요구한다. 한편 같은 가이드 §8.2 Deployment Specification 설명 및 4장 그림 범례는 BL 중심 목록/주요 처리 Artifact만 표시하고 Gateway·DAC는 생략한다고 한다. 문서 안의 작성 규칙이 서로 다르다. 또한 4장 표의 “예비”는 평상시에도 모두 처리하는 N+1 여유분이라고 설명하지만, 5장 Specification 일부 노드에는 “필요 N + 예비 k”로 적혀 실제 standby처럼 읽힐 수 있다.
- **권고**: Artifact 범위를 과제 양식/강사 안내에 맞춰 하나로 정하고 가이드와 도식을 함께 정리한다. 모든 구성요소를 그릴지 주요 배포 단위만 그릴지 범례로 못 박고, 생략하는 경우 Artifact와 Component의 대응을 별도 표로 제공한다. 각 multiplicity 행은 “모든 인스턴스가 평상시 처리, 장애 시 잔여 용량” 또는 실제 standby 역할을 분명히 적고 4장·5장의 표현을 통일한다.

## 4. Minor — 제출 전 다듬을 사항

### m1. QA-05 150개 선취·32개 동시 판정과 1분 지연 계산을 운영 부하로 확인

4장 계산은 150개가 촬영 대기를 포함한 선취 건수이고, 32개는 CPU 판정 동시 실행 상한이라고 구분한다. 그러나 그림/구현 명세에서 선취 버퍼 고갈, 오래된 메시지 재전달, 카메라 지연 꼬리값이 큐 대기·1분 SLA에 반영되는지는 시험으로 확인해야 한다. 특히 장애 시 30초 lease 만료와 재촬영 최대 15초가 겹치는 경우 45초에 재투입·재전달 지연을 더해도 99% 1분을 지키는지 검증한다. 실제 시험 결과가 없는 계산은 설계 추정치로 표시한다.

### m2. Sequence Diagram 인자 타입과 인터페이스 계약을 전체 통일

5장 기준은 Component Diagram의 인터페이스 operation, 인자 타입, 반환 타입과 Behavior 메시지의 대응을 요구한다. 최신 그림은 여러 내부 message에서 값은 적지만 `: Type` 표기가 생략된 경우가 있다. 모든 call/return의 타입이 Component List/interface 명세와 일치하는지 일괄 점검하고, 브로커 메시지에는 operation 대신 payload 필드를 명시한다.

### m3. 5장 자유 서술을 양식의 Diagram·표 중심 구조에 맞춰 압축

템플릿은 5장을 제시된 다이어그램·표 양식 중심으로 구성하도록 안내한다. 현재 노드별 설명과 4장 종합 표 주석은 중요한 설계 의도를 담고 있지만 서술이 길어, 동일 내용이 Diagram·Component List·Deployment Specification에서 반복된다. 핵심 rationale·가정은 캡션이나 짧은 주석으로 남기고, 중복 설명은 줄여 양식 준수 및 읽기 흐름을 개선한다.

### m4. 큰 그림의 최종 축소 크기에서 글자·선 가독성 확인

Deployment View 원본은 큰 캔버스에 많은 통신 경로와 라벨이 모여 있다. 화면 확대 PNG만으로 제출 페이지의 판독성을 보장할 수 없다. 최신 DOCX에서 페이지 크기로 출력/렌더링해 글자 6pt 이상, 경로 라벨 겹침, Component/Node 이름 판독을 확인한다. 동일 기준으로 밀도가 큰 시퀀스 그림도 점검하고 필요하면 페이지를 나눈다.

## 5. 장별 평가 및 좋은 점

| 영역 | 평가 | 근거 및 보완 방향 |
|---|---|---|
| 4장 QA-01~05 Design Goal | 대체로 적절 | QA 문장을 반복하는 대신 처리 지연·장애 감지·중복·정합성 등 설계 문제와 측정 목표를 구체화한다. 목표의 측정 시작/종료점, workload 가정, 성공률 분모를 3장 Scenario와 용어까지 맞춘다. |
| 4장 Approach List | 좋은 편 | 같은 설계 문제에 대한 여러 접근을 비교하고, 자원 분리/우선순위, Active/Standby 방식, 브로커/DB 작업분배 등 학습한 tactic·pattern에 초점을 둔다. 외부 장치나 사용자 API 선정처럼 요구사항인 인터페이스를 설계 대안으로 오인하지 않는 방향이다. |
| 4장 Decision·Risk | 대체로 적절 | 선택안의 QA 효과, 부작용, 비용·위험과 완화책을 표/계산으로 설명한다. 다만 계산 전제는 시험 결과와 분리해 “가정/추정/검증 완료” 상태를 구분해야 한다. |
| 4장→5장 traceability | 양호하나 일부 조건부 | QA별 설계결정이 네 노드 그룹·인프라로 이어지고 종합 구성이 있다. M5의 감시 노드 수 및 M6의 역할·Artifact 표기 규칙을 해소한 뒤 4장 표, 5장 diagram, specification의 수치를 동기화한다. |
| 5.1 Structure / Component List | 큰 틀 충족 | 대여·반납, 후속 처리, 장비 감시, 조회 노드를 구조와 책임으로 나누고 Component List를 둔다. 각 BL의 책임·interface·operation 및 strict diagram의 계층·포트가 UC 흐름과 같은지 계속 추적한다. |
| 5.2 Behavior | 범위 충족, 일부 operation 연결 보완 | UC-01/02/03/05 시퀀스, UC-04 참조, QA-02 failover 흐름이 있어 핵심 시나리오가 표현된다. 다만 M1–M4의 persistence·재처리 분기가 그림 노트만으로 남지 않게 호출과 저장 효과를 명시한다. |
| 5.3 Deployment | 골격 양호, 완결성 보완 필요 | 외부 연결, 프로토콜, 통신 경로, 노드 사양·Multiplicity, 배포 명세를 연결했다. Artifact 정책·역할 표기, 전체 경로와 아티팩트의 대응 및 실제 제출 크기 가독성을 정리해야 한다. |

## 6. 수정 순서 제안

1. 최신 4·5장 Markdown/Diagram을 단일 기준으로 정하고 Final DOCX를 갱신한다(C1).
2. QA-03 stale lease fencing, 환불 완전성 대사, 24시간 수기 전환을 Component List와 UC-05 Sequence에 반영한다(M1–M3).
3. QA-02 장애 인수의 대여 무응답 동작을 별도 operation으로 모델링해 상태 기록, 예약/환불 부작용, 관리자 알림을 명확히 한다(M4).
4. QA-04 고장 조합 용량 시험을 통과 게이트로 설정하고 결과에 따라 3/4대 최종 multiplicity를 확정한다(M5).
5. Artifact/N+1 규칙을 한 가지 표현으로 통일한 뒤 4장·5장 그림과 표를 갱신한다(M6).
6. QA-05 부하·시퀀스 타입·그림 가독성 검증을 하고 페이지 제한/양식 준수를 최종 확인한다(m1–m4).

## 7. 기준 문서 매핑

- Final 작성안내 updated: p.82의 배점(4장 40%, 5장 35%; Structure 15, Behavior 10, Deployment 10), p.83의 제출 그림·원본 요구, pp.91–97의 5장 View 작성 항목을 기준으로 구조·행동·배포의 완결성과 제출본을 확인했다.
- 보고서 양식 v4.2: 4장의 Design Goal / Approach List / Decision 및 5장의 5.1 Structure, 5.2 Behavior, 5.3 Deployment 틀에 맞춰 검토했다.
- 프로젝트 리뷰 기준: `guides/review_guide.md` §§3.0.2, 3.6, 8.2–8.3 및 `guides/report-template-analysis.md` §§5.4–5.6. 작성안내·양식에 명시되지 않은 기술 결함은 아키텍처 일관성 관점의 추가 검토 항목으로 구분했다.

