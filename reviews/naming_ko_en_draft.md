# 5장 영문 이름표 초안 (검토용, 제출 대상 아님)

이 표가 정해지면 5장 md, `gen_ch5_structure.py`, `gen_ch5_deployment.py`, 시퀀스 원본 6개에 반영한다. 5장 첫머리에는 "4장 이름 → 5장 이름" 대응표(아래 1·2절의 첫 두 열)를 둔다.

## 0. 규칙

| 대상 | 규칙 | 예 |
| --- | --- | --- |
| 업무 컴포넌트(BL) | PascalCase 동사구. Handler·Service 같은 접미어를 쓰지 않는다 | ProcessReturn |
| Front Controller | 뒤에 오는 BL을 대표하는 이름 + FC | ReturnFC |
| Gateway | 장치·외부 시스템 + GW. 여러 장치에 같은 목적이면 목적 + GW | LockGW, StatusQueryGW |
| DAC | 관리 데이터 + DAC | TransactionDAC |
| 인터페이스 | I + PascalCase 명사구. 동작 결과를 나타내고 Client나 구현을 드러내지 않는다 | IReturnRecord |
| operation | lowerCamelCase 동사구. 여러 인터페이스에 같은 기능이 있으면 같은 이름을 쓴다 | startReturn, extendLease |
| 인자 | lowerCamelCase. 4절 용어표를 따른다 | dockId, bikeId |
| 반환 타입 | PascalCase 명사. 없으면 void | ReturnResult |
| Port | 제공 Port는 p, 요구 Port는 r + 인터페이스 이름에서 I를 뺀 것. 노드 밖 Port에도 같은 규칙을 쓴다(3절 참고) | pReturnNotice, rLock |
| 한글로 두는 것 | 노드 이름, 공유 데이터 이름(`[대여 정보]` 등), Gateway와 장치·외부 시스템 사이의 message(2장 External Interface operation: 잠금 명령, 표시 요청, 결제 승인 요청 등), 브로커와 FC 사이의 큐 동작(일반 큐에 적재, 판정 작업 전달), 자기 호출(이용 요금 계산), Responsibility·설명 문장 | |
| Sequence의 응답 | 응답 화살표에는 그 operation의 영문 반환 타입을 쓴다(예: 처리행 → WorkItem, 확정결과 → ConfirmResult) | |

## 1. 컴포넌트

| 노드 | Layer | 현재 이름 | 영문 이름 |
| --- | --- | --- | --- |
| 대여·반납 | presentation | 반납처리FC | ReturnFC |
| 대여·반납 | presentation | 대여처리FC | RentalFC |
| 대여·반납 | business logic | 반납처리 | ProcessReturn |
| 대여·반납 | business logic | 대여처리 | ProcessRental |
| 대여·반납 | business logic | 중단처리정리 | RecoverInterrupted |
| 대여·반납, 후속 처리 | system access | 키오스크GW | KioskGW |
| 대여·반납 | system access | 잠금장치GW | LockGW |
| 대여·반납, 후속 처리 | system access | 판정작업전달GW | InspectionQueueGW |
| 대여·반납, 후속 처리, 장비 감시 | system access | 앱푸시GW | PushGW |
| 대여·반납, 후속 처리, 장비 감시 | data access | 거래DAC | TransactionDAC |
| 대여·반납, 장비 감시 | data access | 장비상태DAC | EquipmentStatusDAC |
| 후속 처리 | presentation | 파손판정FC | InspectionFC |
| 후속 처리 | business logic | 파손판정 | InspectDamage |
| 후속 처리 | business logic | 판정재확인 | RecheckInspection |
| 후속 처리 | business logic | 정산결제 | SettleFees |
| 후속 처리 | business logic | 요금결제 | PayFee |
| 후속 처리 | system access | 거치대카메라GW | CameraGW |
| 후속 처리 | system access | 결제대행GW | PaymentGW |
| 후속 처리 | data access | 반납영상DAC | ReturnImageDAC |
| 후속 처리 | data access | 거래복제본DAC | TransactionReplicaDAC |
| 후속 처리 | data access | 정산DAC | SettlementDAC |
| 장비 감시 | business logic | 장비상태조회 | MonitorEquipment |
| 장비 감시 | (부품) | 주기스케줄러 | ScheduleCheck |
| 장비 감시 | (부품) | 재조회 | RecheckDevice |
| 장비 감시 | (부품) | 판정 | JudgeFault |
| 장비 감시 | system access | 상태조회GW | StatusQueryGW |
| 후속 작업 큐 브로커 | (배포 아티팩트) | 판정작업전달 (일반 큐, 재투입 큐) | InspectionQueue (main, requeue) |

## 2. 제공 인터페이스와 operation

| 제공 컴포넌트 | 현재 인터페이스 | 영문 인터페이스 | 현재 operation | 영문 operation |
| --- | --- | --- | --- | --- |
| RentalFC | I대여처리요청 | IRentalRequest | 대여요청(이용자ID, 자전거ID, 요청ID): 대여결과 | requestRental(userId, bikeId, requestId): RentalResult |
| ReturnFC | I태그인식통보 | ITagNotice | 태그인식통보(거치대ID, 자전거ID, 인식시각, 통보일련번호): 수신확인 | notifyTag(dockId, bikeId, tagTime, noticeSeq): Ack |
| ProcessReturn | I반납통보 | IReturnNotice | 반납접수(거치대ID, 자전거ID, 인식시각, 통보일련번호): 반납결과 | acceptReturn(dockId, bikeId, tagTime, noticeSeq): ReturnResult |
| ProcessRental | I대여요청 | IRental | 대여(이용자ID, 자전거ID, 요청ID): 대여결과 | rentBike(userId, bikeId, requestId): RentalResult |
| LockGW | I잠금 | ILock | 잠금(거치대ID): 잠금결과 | lock(dockId): LockResult |
| LockGW | I잠금해제 | IUnlock | 해제(거치대ID): 해제결과 | unlock(dockId): UnlockResult |
| LockGW | I잠금상태조회 | ILockStatus | 잠금상태조회(장치ID): 잠금상태 | queryLockStatus(deviceId): LockStatus |
| KioskGW | I표시 | IDisplay | 표시요청(거치대ID, 표시내용): 표시결과 | requestDisplay(dockId, content): DisplayResult |
| InspectionQueueGW | I판정작업등록 | IInspectionJob | 판정작업등록(판정작업ID, 대여ID, 자전거ID, 거치대ID): 적재결과 | enqueueJob(jobId, rentalId, bikeId, dockId): EnqueueResult |
|  |  |  | 재투입등록(판정작업ID, 대여ID, 자전거ID, 거치대ID): 적재결과 | requeueJob(jobId, rentalId, bikeId, dockId): EnqueueResult |
| PushGW | I알림발송 | INotification | 알림발송요청(수신자, 알림유형, 알림키): 접수결과 | sendNotification(recipient, notificationType, notificationKey): AcceptResult |
| TransactionDAC | I반납기록 | IReturnRecord | 반납처리시작(자전거ID, 거치대ID, 인식시각, 통보일련번호, 노드ID): 처리행 | startReturn(bikeId, dockId, tagTime, noticeSeq, nodeId): WorkItem |
|  |  |  | 반납확정(대여ID, 버전, 잠금확인시각, 반납거치대ID): 확정결과 | confirmReturn(rentalId, version, lockedAt, returnDockId): ConfirmResult |
|  |  |  | 재배치거치확정(자전거ID, 버전, 거치대ID): 확정결과 | confirmRedeployDocking(bikeId, version, dockId): ConfirmResult |
|  |  |  | 반납처리해제(대여ID, 버전): 처리결과 | releaseReturn(rentalId, version): WorkResult |
|  |  |  | 반납확인필요기록(대여ID, 버전, 사유): 처리결과 | markReturnNeedsCheck(rentalId, version, reason): WorkResult |
|  |  |  | 이상태그기록(거치대ID, 자전거ID, 사유): void | recordAbnormalTag(dockId, bikeId, reason): void |
|  |  |  | lease연장(처리행ID, 버전): 만료시각 | extendLease(workId, version): ExpiresAt |
| TransactionDAC | I대여기록 | IRentalRecord | 대여처리시작(이용자ID, 자전거ID, 요청ID, 노드ID): 시작결과 | startRental(userId, bikeId, requestId, nodeId): StartResult |
|  |  |  | 대여확정(대여ID, 버전, 해제확인시각): 확정결과 | confirmRental(rentalId, version, unlockedAt): ConfirmResult |
|  |  |  | 대여취소(대여ID, 버전, 사유): 처리결과 | cancelRental(rentalId, version, reason): WorkResult |
|  |  |  | lease연장(처리행ID, 버전): 만료시각 | extendLease(workId, version): ExpiresAt |
| TransactionDAC | I처리행인수 | ITakeover | 만료처리행인수(노드ID, 최대건수): 처리행목록 | takeOverExpired(nodeId, maxCount): WorkItemList |
| EquipmentStatusDAC | I장치이상기록 | IDeviceFault | 장치이상기록(장치ID, 이상내용, 기록시각): void | recordDeviceFault(deviceId, fault, recordedAt): void |
| InspectDamage | I판정실행 | IInspection | 판정실행(판정작업ID, 대여ID, 자전거ID, 거치대ID): 처리결과 | runInspection(jobId, rentalId, bikeId, dockId): WorkResult |
| SettleFees | I정산주기 | ISettlementCycle | 정산주기실행(주기시각): void | runSettlementCycle(cycleTime): void |
| PayFee | I요금결제 | IFeePayment | 결제(요청ID, 결제대상ID, 이용자ID, 금액, 유형): 결제결과 | pay(requestId, targetId, userId, amount, type): PaymentResult |
|  |  |  | 결제결과확인(결제기록ID): 결제결과 | checkPayment(paymentId): PaymentResult |
|  |  |  | 환불(취소기록ID): 취소결과 | refund(cancelId): CancelResult |
|  |  |  | 환불결과확인(취소기록ID): 취소결과 | checkRefund(cancelId): CancelResult |
| CameraGW | I촬영 | ICapture | 촬영요청(거치대ID): 영상 | requestCapture(dockId): Image |
| PaymentGW | I결제승인 | IPaymentApproval | 결제승인요청(빌링키, 금액, 거래고유번호): 승인결과 | requestApproval(billingKey, amount, txNo): ApprovalResult |
|  |  |  | 거래결과조회(거래고유번호): 거래결과 | queryTransaction(txNo): TransactionResult |
|  |  |  | 결제취소요청(원거래고유번호, 취소거래ID, 취소금액): 취소결과 | requestCancel(originalTxNo, cancelTxId, cancelAmount): CancelResult |
| ReturnImageDAC | I영상기록 | IImageRecord | 영상저장(판정작업ID, 영상): 영상위치 | saveImage(jobId, image): ImageLocation |
| TransactionDAC | I판정결과기록 | IInspectionRecord | 거치대서비스상태조회(거치대ID): 서비스상태 | getDockServiceStatus(dockId): ServiceStatus |
|  |  |  | 판정결과반영(판정작업ID, 결과, 사유, 영상위치): 반영결과 | applyInspectionResult(jobId, result, reason, imageLocation): ApplyResult |
|  |  |  | 알림상태갱신(판정작업ID, 알림상태): void | updateNotificationState(jobId, notificationState): void |
|  |  |  | 미완료작업조회(현재시각, 최대건수): 판정작업목록 | findIncompleteJobs(now, maxCount): JobList |
|  |  |  | 투입시각갱신(판정작업ID, 이전투입시각): 성공여부 | updateEnqueuedAt(jobId, prevEnqueuedAt): Boolean |
| TransactionDAC | I대여제한기록 | IRentalRestriction | 대여제한갱신(이용자ID, 사유, 설정여부): void | updateRestriction(userId, reason, restricted): void |
| TransactionReplicaDAC | I정산대상읽기 | ISettlementSource | 확정대여읽기(시작시각, 끝시각): 대여목록 | readConfirmedRentals(from, to): RentalList |
|  |  |  | 귀책취소예약읽기(시작시각, 끝시각): 예약목록 | readFaultCancelledReservations(from, to): ReservationList |
| SettlementDAC | I정산기록 | ISettlementRecord | 정산대상등록(대여목록): 등록건수 | registerSettlements(rentals): Count |
|  |  |  | 환불대기등록(예약목록): 등록건수 | registerRefunds(reservations): Count |
|  |  |  | 대상가져가기(노드ID, 최대건수, lease): 처리대상목록 | claimTargets(nodeId, maxCount, lease): TargetList |
|  |  |  | 정산결과반영(대여ID, 버전, 결제결과): 반영결과 | applySettlementResult(rentalId, version, paymentResult): ApplyResult |
|  |  |  | 정산보류(대여ID, 버전, 사유): void | holdSettlement(rentalId, version, reason): void |
| SettlementDAC | I결제기록 | IPaymentRecord | 결제기록생성(요청ID, 결제대상ID, 유형, 금액): 결제기록 | createPayment(requestId, targetId, type, amount): Payment |
|  |  |  | 결제결과반영(결제기록ID, 결과): 결제기록 | applyPaymentResult(paymentId, result): Payment |
|  |  |  | 취소요청전환(취소기록ID): 취소기록 | startCancel(cancelId): Cancellation |
|  |  |  | 취소결과반영(취소기록ID, 결과): 취소기록 | applyCancelResult(cancelId, result): Cancellation |
| SettlementDAC | I결제토큰조회 | IBillingKey | 토큰조회(이용자ID): 빌링키 | getBillingKey(userId): BillingKey |
| MonitorEquipment | I점검주기 | ICheckCycle | 점검주기실행(주기시각): void | runCheckCycle(cycleTime): void |
| JudgeFault (부품) | I조회결과 | IQueryResult | 상태응답통보(장치ID, 상태응답, 응답시각): void | notifyStatus(deviceId, status, respondedAt): void |
|  |  |  | 시간초과통보(장치ID, 조회시각): void | notifyTimeout(deviceId, queriedAt): void |
| RecheckDevice (부품) | I재조회등록 | IRecheck | 재조회등록(장치ID, 간격, 횟수): void | registerRecheck(deviceId, interval, count): void |
|  |  |  | 재조회해제(장치ID): void | cancelRecheck(deviceId): void |
| StatusQueryGW | I조회요청 | IStatusQuery | 상태조회(장치ID, 장치종류, 대기제한): 조회결과 | queryStatus(deviceId, deviceType, timeout): QueryResult |
| EquipmentStatusDAC | I장비상태기록 | IEquipmentStatusRecord | 구간lease갱신(노드ID, 구간목록): 소유구간 | renewZoneLease(nodeId, zones): OwnedZones |
|  |  |  | 점검목록조회(구간, 주기시각): 장치목록 | listCheckTargets(zone, cycleTime): DeviceList |
|  |  |  | 점검결과기록(장치ID, 결과, 점검시각): 장치판정입력 | recordCheckResult(deviceId, result, checkedAt): JudgeInput |
|  |  |  | 판정기록(장치ID, 판정, 판정시각): void | recordJudgement(deviceId, judgement, judgedAt): void |
|  |  |  | 후속처리상태갱신(장치ID, 후속처리상태): void | updateFollowUpState(deviceId, followUpState): void |
|  |  |  | 재조회대상조회(구간): 장치목록 | listRecheckTargets(zone): DeviceList |
|  |  |  | 미완료표시(장치목록): void | markIncomplete(devices): void |
| TransactionDAC | I거치대서비스기록 | IDockService | 서비스상태변경(거치대ID목록, 서비스상태, 판정시각): 취소예약목록 | changeServiceStatus(dockIds, serviceStatus, judgedAt): CancelledReservations |

## 3. 노드 경계 인터페이스와 노드 밖 Port

노드 밖 장치·외부 시스템·DB의 인터페이스(그림 아래쪽 socket)와 그 Port다. 지금은 GW·DAC의 노드 밖 Port가 요구 Port인데도 `pLock`처럼 p로 시작한다. 영문으로 바꿀 때 0절 규칙(요구 = r)에 맞춘다.

| 컴포넌트 | 현재 경계 인터페이스 | 영문 | 현재 Port | 영문 Port |
| --- | --- | --- | --- | --- |
| ReturnFC | (제공) I태그인식통보 | ITagNotice | pReader «TCP» [1] | pTagNotice «TCP» [1] |
| RentalFC | (제공) I대여처리요청 | IRentalRequest | pUserApp «HTTP» [1] | pRentalRequest «HTTP» [1] |
| InspectionFC | I판정작업큐 | IInspectionQueue | pQueue «AMQP» [3] | rInspectionQueue «AMQP» [3] |
| InspectionQueueGW | I판정작업큐 | IInspectionQueue | pQueue «AMQP» [3] | rInspectionQueue «AMQP» [3] |
| PushGW | I앱푸시 | IPushServer | pPush «HTTPS» [1] | rPushServer «HTTPS» [1] |
| LockGW | I잠금장치 | ILockDevice | pLock «TCP» [*] | rLockDevice «TCP» [*] |
| KioskGW | I키오스크 | IKioskDevice | pKiosk «TCP» [*] | rKioskDevice «TCP» [*] |
| CameraGW | I거치대카메라 | ICameraDevice | pCamera «TCP» [*] | rCameraDevice «TCP» [*] |
| StatusQueryGW | I장치상태 | IDeviceStatus | pDevice «TCP» [*] | rDeviceStatus «TCP» [*] |
| PaymentGW | I결제대행시스템 | IPaymentSystem | pPG «HTTPS» [1] | rPaymentSystem «HTTPS» [1] |
| TransactionDAC | I거래DB | ITransactionDB | pTxDB «SQL» [1] | rTransactionDB «SQL» [1] |
| EquipmentStatusDAC | I장비상태DB | IEquipmentStatusDB | pEqDB «SQL» [1] | rEquipmentStatusDB «SQL» [1] |
| SettlementDAC | I정산DB | ISettlementDB | pStDB «SQL» [1] | rSettlementDB «SQL» [1] |
| TransactionReplicaDAC | I조회용복제본 | IReplicaDB | pReplica «SQL» [2] | rReplicaDB «SQL» [2] |
| ReturnImageDAC | I영상저장소 | IImageStore | pImage «HTTPS» [1] | rImageStore «HTTPS» [1] |

노드 안 Port는 위 규칙대로 만든다. 예: ProcessReturn의 `pReturnNotice «call»`, `rLock «call»`, `rLockStatus «call»`, `rReturnRecord «call»`. 지금 쓰는 줄임 이름(r알림, r판정작업, r잠금상태)은 쓰지 않는다.

## 4. 인자 용어표

| 한글 | 영문 | 한글 | 영문 |
| --- | --- | --- | --- |
| 거치대ID | dockId | 판정작업ID | jobId |
| 자전거ID | bikeId | 표시내용 | content |
| 인식시각 | tagTime | 수신자 | recipient |
| 통보일련번호 | noticeSeq | 알림유형 | notificationType |
| 이용자ID | userId | 알림키 | notificationKey |
| 요청ID | requestId | 결제대상ID | targetId |
| 노드ID | nodeId | 금액 / 유형 | amount / type |
| 대여ID | rentalId | 결제기록ID | paymentId |
| 버전 | version | 취소기록ID | cancelId |
| 잠금확인시각 | lockedAt | 빌링키 | billingKey |
| 해제확인시각 | unlockedAt | 거래고유번호 | txNo |
| 반납거치대ID | returnDockId | 주기시각 | cycleTime |
| 사유 | reason | 영상 / 영상위치 | image / imageLocation |
| 처리행ID | workId | 장치ID / 장치종류 | deviceId / deviceType |
| 최대건수 | maxCount | 대기제한 | timeout |
| 이상내용 | fault | 상태응답 / 응답시각 | status / respondedAt |
| 기록시각 | recordedAt | 조회시각 / 점검시각 | queriedAt / checkedAt |
| 시작시각 / 끝시각 | from / to | 판정 / 판정시각 | judgement / judgedAt |
| 구간 / 구간목록 | zone / zones | 간격 / 횟수 | interval / count |
| 설정여부 | restricted | 서비스상태 | serviceStatus |
| 알림상태 | notificationState | 후속처리상태 | followUpState |

## 5. 정해야 할 것

1. **처리행 → WorkItem**: "행"은 DB 구현을 드러낸다(리뷰 Minor m-12). 영문에서는 `I처리행인수 → ITakeover`, `처리행 → WorkItem`, `처리행ID → workId`로 구현 중립 이름을 제안한다.
2. **RentalFC와 ProcessRental의 operation**: 지금 `대여요청`과 `대여`는 인자·반환이 같고 이름만 다르다(Minor m-1). 앱 요청을 받는 쪽(requestRental)과 대여를 처리하는 쪽(rentBike)으로 기능을 구분해 두는 안을 제안한다. 같은 이름으로 맞추려면 둘 다 `rentBike`로 한다. ReturnFC(notifyTag)와 ProcessReturn(acceptReturn)도 같은 기준을 쓴다.
3. **노드 밖 Port 이름**: 3절처럼 p/r 규칙을 노드 밖 Port에도 적용한다(지금 `pLock` 등은 요구 Port인데 p로 시작한다). 이렇게 하면 가이드 7절의 "5장 Structure 표기" 결정에 있는 Port 예시도 함께 고쳐야 한다.
4. **가이드 7절 "5장 컴포넌트 명명" 결정**: 한글 예시(반납처리FC, 상태조회GW 등)를 영문으로 바꾸고, 4장 이름과의 대응을 5장 첫머리 대응표로 밝힌다는 줄을 추가한다.
5. **노드 이름**: 4장·Deployment와 맞추기 위해 한글로 둔다(대여·반납 노드 등). 영문 병기가 필요하면 Deployment 그림에만 붙인다.

## 6. 4장에만 나오는 이름 (12-10 추가)

4장도 5장과 같은 영문 이름을 쓴다(12-11부터 4장 컴포넌트는 "한글 (영문)", 7절). 4장에만 나오는 이름(탈락한 DA, 5장에서 나눈 인터페이스)은 다음과 같이 정했다. Timer Actor(결제처리Timer, 장비점검Timer)와 외부 장치·시스템 이름은 2·3장 이름이라 한글로 둔다.

| 4장 한글 | 영문 | 비고 |
| --- | --- | --- |
| 대여소조회 / I대여소조회 | QueryStation / IStationQuery | |
| 예약처리 / I예약요청 | ProcessReservation / IReservation | |
| 공유작업자풀 | SharedWorkerPool | QA-01 DA #2 |
| 메시지수신 / I앱요청 / p앱 | ReceiveMessage / IAppRequest / pApp | QA-01 DA #2 |
| 작업스케줄러 / I작업등록 / I작업배정 | ScheduleWork / IWorkRegister / IWorkAssign | QA-01 DA #2 |
| 우선순위큐 / I큐적재 | PriorityQueue / IEnqueue | QA-01 DA #2 |
| 원본DAC / I원본기록 | PrimaryDAC / IPrimaryRecord | QA-01 DA #2 |
| 상태복제 | ReplicateState | QA-02 DA #2 |
| 정산마스터 / I결제작업 / I결제작업보고 | SettlementMaster / IPaymentJob / IPaymentJobReport | QA-03 DA #2 |
| I거래기록 | ITransactionRecord | 5장에서 ISP로 나눔 |
| I잠금제어 | ILockControl | 5장에서 ILock·IUnlock·ILockStatus로 나눔 |
| I현황조회 | IReplicaQuery | |
| I장치상태 | IDeviceStatus | |
| p장치 / p통보 | rDevice / pReturnNotice | 요구 Port는 r |

## 7. 4장 한글 병기 (12-11 추가)

문서 일관성을 위해 장마다 이름 표기를 다음과 같이 나눈다. 한글 이름은 1절 "현재 이름"과 6절 "4장 한글" 열을 쓴다.

| 장 | 표기 | 예 |
| --- | --- | --- |
| 3장 | 기능·컴포넌트를 한글로 둔다(바꾸지 않음) | – |
| 4장 컴포넌트 | 한글 (영문). 표는 행마다, 본문은 QA 절(Design Decision for …, 노드 구성 종합)마다 처음 한 번, 이후는 한글만. 괄호 안 문장에서는 한글만. 조사는 한글 이름 받침에 맞춘다(DAC은 "닥"으로 읽음) | 반납처리 (ProcessReturn)는 … 반납처리가 … |
| 4장 그림 | 상자 안 두 줄: 한글, (영문). «artifact»는 세 줄: «artifact», 한글, (영문) | 거래DAC<br>(TransactionDAC) |
| 4장 인터페이스·Port | 영문 그대로 | ITransactionRecord, rDevice |
| 5장 | 영문 그대로(1·2절) | ProcessReturn |

반영 범위: 4장 md, PlantUML 원본 20개(`puml/qa0*.puml`), draw.io 원본 12개(`draw_io/qa0*.drawio`)와 PNG. 5장 "4장 이름과의 대응" 문단과 가이드 7절 "5장 컴포넌트 명명"에 이 규칙을 적었다.
