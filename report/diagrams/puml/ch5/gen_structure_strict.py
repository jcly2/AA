"""5장 Structure View Strict 그림(그림 5-2·5-4·5-8)의 PlantUML을 만든다.

사용: python gen_structure_strict.py   (같은 폴더에 structure_{rental,followup,query}_strict.puml을 쓴다)
모든 컴포넌트에 Port를 둔다. 제공 Port는 p, 요구 Port는 r로 시작하고, 인터페이스마다 Port 1개다.
Layer는 «layer» package로, Layer 의존은 점선 화살표로, 노드 밖 요소는 인터페이스로만 그린다.
노드 밖과 통신하는 Port에는 통신 방식 stereotype과 상대 수 [n]을, 노드 안 Port에는 «call»을 붙인다.
그림 제목은 노드 이름과 대수(Multiplicity)다.
Simplified 그림은 structure_*.iuml(Simplified 본문)과 structure_*_simple.puml이 그린다.
장비 감시 노드(그림 5-6)는 복합 컴포넌트라 structure_monitor_strict.puml에 직접 쓴다.
"""
import os

HEADER = ["skinparam componentStyle uml2", 'skinparam defaultFontName "Malgun Gothic"', "skinparam shadowing false",
          "skinparam linetype ortho", "skinparam nodesep 25", "skinparam ranksep 60",
          "skinparam packageStyle folder", "skinparam portFontSize 9"]
# 노드 밖 요소는 상자로 그리지 않고 인터페이스만 둔다(Module View, 템플릿 표기)
EXT_IF = {"잠금장치": "I잠금장치", "키오스크": "I키오스크", "결제 대행 시스템": "I결제대행시스템", "앱 푸시 서버": "I앱푸시",
          "영상 저장소": "I영상저장소", "거래 DB": "I거래DB", "조회용 복제본": "I조회용복제본", "정산 DB": "I정산DB",
          "장비 상태 DB": "I장비상태DB", "거치대카메라": "I거치대카메라"}


def ext_if(name):
    return "I판정작업큐" if "후속 작업 큐 브로커" in name else EXT_IF[name]

LAYERS = [("L1", "presentation"), ("L2", "business logic"), ("L3", "system access"), ("L4", "data access")]

# 노드별 정의
#  ifaces: 인터페이스 별칭 → 이름
#  ext_in: 노드 밖 요청자 (별칭, 이름, 연결할 인터페이스 별칭 또는 "port:<컴포넌트 별칭>")
#  timers: (별칭, 이름, 인터페이스 별칭)
#  comps: (별칭, 이름, layer, [(제공 Port 이름, [인터페이스 별칭])], [(요구 Port 이름, 인터페이스 별칭 또는 X_ 외부 별칭)])
#  ext_out: 노드 밖 대상 X_별칭 → 이름
#  hints: 배치 순서 힌트(hidden 연결)
#  groups: layer 안의 «package» 업무 묶음 (별칭, 이름, [컴포넌트 별칭])
NODES = {
    "rental": dict(
        title="대여·반납 노드 [3] (16 vCPU, 1대 + 예비 2대, 모두 처리)",
        ifaces={
            "I_UAPP": "I대여예약결제요청", "I_AAPP": "I운영조치요청", "I_RDR": "I태그인식통보",
            "I_RN": "I대여요청", "I_RV": "I예약요청", "I_RVX": "I예약만료", "I_UP": "I이용자결제", "I_OPC": "I관제조치",
            "I_OPM": "I정비조치", "I_RT": "I반납통보", "I_PAY": "I요금결제",
            "I_LK": "I잠금제어", "I_KS": "I표시", "I_MQ": "I판정작업등록", "I_PGK": "I빌링키발급", "I_PG": "I결제승인",
            "I_PUSH": "I알림발송",
            "I_TXR": "I반납기록", "I_TXN": "I대여기록", "I_TXP": "I처리행인수", "I_TXV": "I예약기록",
            "I_TXC": "I관제조치기록", "I_TXM": "I정비완료기록", "I_TXL": "I대여제한기록", "I_STP": "I결제기록",
            "I_STU": "I미결제조회", "I_STT": "I결제토큰조회", "I_STW": "I결제토큰저장", "I_EQR": "I장비복구기록"},
        ext_in=[("EXT_UAPP", "이용자 앱", "I_UAPP"), ("EXT_AAPP", "관리자 앱", "I_AAPP"),
                ("EXT_RDR", "인식리더기", "I_RDR")],
        timers=[("TM", "예약만료Timer", "I_RVX")],
        comps=[
            ("FC_RNV", "대여예약결제FC", "L1", [("pUserApp «HTTP»", ["I_UAPP"])],
             [("r대여요청", "I_RN"), ("r예약요청", "I_RV"), ("r이용자결제", "I_UP")]),
            ("FC_OPS", "운영조치FC", "L1", [("pAdminApp «HTTP»", ["I_AAPP"])],
             [("r관제조치", "I_OPC"), ("r정비조치", "I_OPM")]),
            ("FC_DEV", "반납처리FC", "L1", [("pReader «TCP»", ["I_RDR"])], [("r반납통보", "I_RT")]),
            ("BL_RC", "중단처리정리", "L2", [],
             [("r잠금", "I_LK"), ("r표시", "I_KS"), ("r알림", "I_PUSH"), ("r처리행인수", "I_TXP"),
              ("r반납기록", "I_TXR"), ("r대여기록", "I_TXN")]),
            ("BL_RN", "대여처리", "L2", [("p대여요청", ["I_RN"])],
             [("r잠금", "I_LK"), ("r표시", "I_KS"), ("r대여기록", "I_TXN")]),
            ("BL_RT", "반납처리", "L2", [("p반납통보", ["I_RT"])],
             [("r잠금", "I_LK"), ("r표시", "I_KS"), ("r판정작업", "I_MQ"), ("r알림", "I_PUSH"),
              ("r반납기록", "I_TXR")]),
            ("BL_OC", "관제조치처리", "L2", [("p관제조치", ["I_OPC"])],
             [("r잠금", "I_LK"), ("r표시", "I_KS"), ("r관제조치기록", "I_TXC"), ("r장비복구기록", "I_EQR")]),
            ("BL_OM", "정비완료처리", "L2", [("p정비조치", ["I_OPM"])], [("r정비완료기록", "I_TXM")]),
            ("BL_RV", "예약처리", "L2", [("p예약요청", ["I_RV"]), ("p예약만료", ["I_RVX"])],
             [("r요금결제", "I_PAY"), ("r알림", "I_PUSH"), ("r예약기록", "I_TXV")]),
            ("BL_UP", "이용자결제관리", "L2", [("p이용자결제", ["I_UP"])],
             [("r요금결제", "I_PAY"), ("r빌링키발급", "I_PGK"), ("r대여제한기록", "I_TXL"), ("r결제토큰저장", "I_STW"),
              ("r미결제조회", "I_STU")]),
            ("BL_PAY", "요금결제", "L2", [("p요금결제", ["I_PAY"])],
             [("r결제승인", "I_PG"), ("r알림", "I_PUSH"), ("r결제기록", "I_STP"), ("r결제토큰조회", "I_STT")]),
            ("GW_MQ", "판정작업전달GW", "L3", [("p판정작업", ["I_MQ"])], [("pQueue «AMQP» [3]", "X_MQ")]),
            ("GW_PUSH", "앱푸시GW", "L3", [("p알림", ["I_PUSH"])], [("pPush «HTTPS» [1]", "X_PUSH")]),
            ("GW_LK", "잠금장치GW", "L3", [("p잠금", ["I_LK"])], [("pLock «TCP» [*]", "X_LK")]),
            ("GW_KS", "키오스크GW", "L3", [("p표시", ["I_KS"])], [("pKiosk «TCP» [*]", "X_KS")]),
            ("GW_PG", "결제대행GW", "L3", [("p빌링키발급", ["I_PGK"]), ("p결제승인", ["I_PG"])], [("pPG «HTTPS» [1]", "X_PG")]),
            ("DA_ST", "정산DAC", "L4", [("p결제토큰조회", ["I_STT"]), ("p결제토큰저장", ["I_STW"]), ("p결제기록", ["I_STP"]),
                                       ("p미결제조회", ["I_STU"])],
             [("pStDB «SQL» [1]", "X_ST")]),
            ("DA_EQ", "장비상태DAC", "L4", [("p장비복구기록", ["I_EQR"])], [("pEqDB «SQL» [1]", "X_EQ")]),
            ("DA_TX", "거래DAC", "L4",
             [("p관제조치기록", ["I_TXC"]), ("p정비완료기록", ["I_TXM"]), ("p예약기록", ["I_TXV"]),
              ("p반납기록", ["I_TXR"]), ("p처리행인수", ["I_TXP"]), ("p대여기록", ["I_TXN"]),
              ("p대여제한기록", ["I_TXL"])], [("pTxDB «SQL» [1]", "X_TX")]),
        ],
        ext_out={"X_MQ": "판정작업전달\\n(후속 작업 큐 브로커)", "X_PUSH": "앱 푸시 서버", "X_LK": "잠금장치", "X_KS": "키오스크",
                 "X_PG": "결제 대행 시스템", "X_ST": "정산 DB", "X_EQ": "장비 상태 DB", "X_TX": "거래 DB"},
        groups=[("G_RR", "반납·대여", ["BL_RT", "BL_RN", "BL_RC"]),
                ("G_RP", "예약·결제", ["BL_RV", "BL_UP", "BL_PAY"]),
                ("G_OP", "운영 조치", ["BL_OC", "BL_OM"])],
        hints=["L3 -[hidden]right- L4"]),
    "followup": dict(
        title="후속 처리 노드 [6] (16 vCPU, 5대 + 예비 1대, 모두 처리)",
        ifaces={
            "I_DM": "I판정실행", "I_ST": "I정산주기", "I_PAY": "I요금결제", "I_RB": "I추천주기",
            "I_CM": "I촬영", "I_KS": "I표시", "I_MQ": "I판정작업등록", "I_PUSH": "I알림발송", "I_PG": "I결제승인",
            "I_IMG": "I영상기록", "I_TXJ": "I판정결과기록", "I_TXL": "I대여제한기록", "I_RPS": "I정산대상읽기",
            "I_RPC": "I현황조회", "I_STS": "I정산기록", "I_STP": "I결제기록", "I_STT": "I결제토큰조회",
            "I_EQB": "I재배치추천기록"},
        ext_in=[("EXT_MQIN", "판정작업전달\\n(후속 작업 큐 브로커)", "port:FC_MQ")],
        timers=[("TM_ST", "결제처리Timer", "I_ST"), ("TM_RB", "재배치추천Timer", "I_RB")],
        comps=[
            ("FC_MQ", "파손판정FC", "L1", [("pQueue «AMQP» [3]", [])], [("r판정실행", "I_DM")]),
            ("BL_DM", "파손판정", "L2", [("p판정실행", ["I_DM"])],
             [("r촬영", "I_CM"), ("r표시", "I_KS"), ("r알림", "I_PUSH"), ("r영상기록", "I_IMG"),
              ("r판정결과기록", "I_TXJ")]),
            ("BL_RQ", "판정재확인", "L2", [], [("r판정작업", "I_MQ"), ("r판정결과기록", "I_TXJ")]),
            ("BL_ST", "정산결제", "L2", [("p정산주기", ["I_ST"])],
             [("r요금결제", "I_PAY"), ("r정산대상읽기", "I_RPS"), ("r정산기록", "I_STS"), ("r대여제한기록", "I_TXL")]),
            ("BL_PAY", "요금결제", "L2", [("p요금결제", ["I_PAY"])],
             [("r결제승인", "I_PG"), ("r알림", "I_PUSH"), ("r결제기록", "I_STP"), ("r결제토큰조회", "I_STT")]),
            ("BL_RB", "재배치추천", "L2", [("p추천주기", ["I_RB"])],
             [("r알림", "I_PUSH"), ("r현황조회", "I_RPC"), ("r재배치추천기록", "I_EQB")]),
            ("GW_CM", "거치대카메라GW", "L3", [("p촬영", ["I_CM"])], [("pCamera «TCP» [*]", "X_CM")]),
            ("GW_KS", "키오스크GW", "L3", [("p표시", ["I_KS"])], [("pKiosk «TCP» [*]", "X_KS")]),
            ("GW_PUSH", "앱푸시GW", "L3", [("p알림", ["I_PUSH"])], [("pPush «HTTPS» [1]", "X_PUSH")]),
            ("GW_MQ", "판정작업전달GW", "L3", [("p판정작업", ["I_MQ"])], [("pQueue «AMQP» [3]", "X_MQ")]),
            ("GW_PG", "결제대행GW", "L3", [("p결제승인", ["I_PG"])], [("pPG «HTTPS» [1]", "X_PG")]),
            ("DA_IMG", "반납영상DAC", "L4", [("p영상기록", ["I_IMG"])], [("pImage «HTTPS» [1]", "X_IMG")]),
            ("DA_TX", "거래DAC", "L4", [("p판정결과기록", ["I_TXJ"]), ("p대여제한기록", ["I_TXL"])],
             [("pTxDB «SQL» [1]", "X_TX")]),
            ("DA_RP", "거래복제본DAC", "L4", [("p정산대상읽기", ["I_RPS"]), ("p현황조회", ["I_RPC"])],
             [("pReplica «SQL» [2]", "X_RP")]),
            ("DA_ST", "정산DAC", "L4",
             [("p정산기록", ["I_STS"]), ("p결제기록", ["I_STP"]), ("p결제토큰조회", ["I_STT"])],
             [("pStDB «SQL» [1]", "X_ST")]),
            ("DA_EQ", "장비상태DAC", "L4", [("p재배치추천기록", ["I_EQB"])], [("pEqDB «SQL» [1]", "X_EQ")]),
        ],
        ext_out={"X_CM": "거치대카메라", "X_KS": "키오스크", "X_PUSH": "앱 푸시 서버", "X_MQ": "판정작업전달\\n(후속 작업 큐 브로커) ",
                 "X_PG": "결제 대행 시스템", "X_IMG": "영상 저장소", "X_TX": "거래 DB", "X_RP": "조회용 복제본",
                 "X_ST": "정산 DB", "X_EQ": "장비 상태 DB"},
        hints=["L3 -[hidden]right- L4"]),
    "query": dict(
        title="조회 노드 [3] (16 vCPU, 2대 + 예비 1대)",
        ifaces={"I_UQ": "I대여소조회요청", "I_AQ": "I관제현황조회요청", "I_HR": "I이력조회요청", "I_SQ": "I대여소조회", "I_CQ": "I관제현황",
                "I_HQ": "I이력조회", "I_RPC": "I현황조회", "I_RPH": "I이력읽기", "I_EQV": "I장비현황읽기",
                "I_STH": "I결제이력읽기"},
        ext_in=[("EXT_UAPP", "이용자 앱", ["I_UQ", "I_HR"]), ("EXT_AAPP", "관리자 앱", ["I_AQ", "I_HR"])],
        timers=[],
        comps=[
            ("FC_Q", "현황이력조회FC", "L1", [("pApp «HTTP»", ["I_UQ", "I_AQ", "I_HR"])],
             [("r대여소조회", "I_SQ"), ("r관제현황", "I_CQ"), ("r이력조회", "I_HQ")]),
            ("BL_SQ", "대여소조회", "L2", [("p대여소조회", ["I_SQ"])], [("r현황조회", "I_RPC")]),
            ("BL_CQ", "관제현황조회", "L2", [("p관제현황", ["I_CQ"])],
             [("r현황조회", "I_RPC"), ("r장비현황읽기", "I_EQV"), ("r결제이력읽기", "I_STH")]),
            ("BL_HQ", "이력조회", "L2", [("p이력조회", ["I_HQ"])], [("r이력읽기", "I_RPH"), ("r결제이력읽기", "I_STH")]),
            ("DA_RP", "거래복제본DAC", "L4", [("p현황조회", ["I_RPC"]), ("p이력읽기", ["I_RPH"])],
             [("pReplica «SQL» [2]", "X_RP")]),
            ("DA_EQ", "장비상태DAC", "L4", [("p장비현황읽기", ["I_EQV"])], [("pEqDB «SQL» [1]", "X_EQ")]),
            ("DA_ST", "정산DAC", "L4", [("p결제이력읽기", ["I_STH"])], [("pStDB «SQL» [1]", "X_ST")]),
        ],
        ext_out={"X_RP": "조회용 복제본", "X_EQ": "장비 상태 DB", "X_ST": "정산 DB"},
        hints=[]),
}


def build(spec):
    owner = {}
    for alias, _, layer, prov, _ in spec["comps"]:
        for _, ifs in prov:
            for i in ifs:
                owner[i] = layer
    used_layers = {c[2] for c in spec["comps"]}
    out = ["@startuml"] + HEADER + ["title " + spec["title"], ""]

    def pname(n):  # 노드 안 Port는 «call»(같은 프로세스 안의 메서드 호출)
        return n if "«" in n else n + "\\n«call»"
    for lid, lname in LAYERS:
        if lid not in used_layers:
            continue
        out.append('package "%s" <<layer>> as %s {' % (lname, lid))
        grouped = {a: g for g in spec.get("groups", []) for a in g[2]}

        def emit(c, ind):
            alias, name, _, prov, req = c
            out.append('%scomponent "%s" as %s {' % (ind, name, alias))
            for k, (pn, _) in enumerate(prov):
                out.append('%s  portin "%s" as %s_p%d' % (ind, pname(pn), alias, k))
            for k, (rn, _) in enumerate(req):
                out.append('%s  portout "%s" as %s_r%d' % (ind, pname(rn), alias, k))
            out.append(ind + "}")
        for gid, gname, members in spec.get("groups", []):
            cs = [c for c in spec["comps"] if c[0] in members and c[2] == lid]
            if not cs:
                continue
            out.append('  package "%s" <<package>> as %s {' % (gname, gid))
            for c in cs:
                emit(c, "    ")
            out.append("  }")
        for c in spec["comps"]:
            if c[2] == lid and c[0] not in grouped:
                emit(c, "  ")
        for i, lab in spec["ifaces"].items():
            if owner.get(i) == lid:
                out.append('  () "%s" as %s' % (lab, i))
        out.append("}")
    for x, name in spec["ext_out"].items():
        out.append('() "%s" as %s' % (ext_if(name), x))
    out.append("")
    for alias, name, layer, prov, req in spec["comps"]:
        for k, (_, ifs) in enumerate(prov):
            for i in ifs:
                out.append("%s_p%d -up- %s" % (alias, k, i))
        for k, (_, target) in enumerate(req):
            if target.startswith("X_"):
                out.append("%s_r%d -down-( %s" % (alias, k, target))
            else:
                out.append("%s_r%d -down-( %s" % (alias, k, target))
    # 노드 밖 요청자·Timer는 그리지 않는다(FC·업무 컴포넌트의 제공 인터페이스만 남음).
    # 큐에서 받는 FC는 브로커 인터페이스를 요구한다.
    for alias, name, target in spec["ext_in"]:
        for t in (target if isinstance(target, list) else [target]):
            if t.startswith("port:"):
                out.append('() "%s" as %s' % (ext_if(name.replace("\\n", " ")), alias))
                out.append("%s_p0 -up-( %s" % (t[5:], alias))
    # Layer 의존(Module View의 depends-on)
    if "L1" in used_layers:
        out.append("L1 ..> L2")
    out += ["L2 ..> %s" % low for low in ("L3", "L4") if low in used_layers]
    out += spec["hints"] + ["@enduml", ""]
    return "\n".join(out)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for key, spec in NODES.items():
        path = os.path.join(here, "structure_%s_strict.puml" % key)
        with open(path, "w", encoding="utf-8") as f:
            f.write(build(spec))
        print("saved", path)
