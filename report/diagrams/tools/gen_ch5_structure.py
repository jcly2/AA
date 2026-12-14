"""5장 Structure View(그림 5-1~5-6, Module View 표기)를 draw.io 파일로 만든다. 좌표를 직접 계산해 선을 수직·수평으로만 긋는다.

사용: python gen_ch5_structure.py   → ../draw_io/ch5_structure_<노드>_{simple,strict}.drawio
PNG는 draw.io에서 내보내거나 렌더 도구로 만든다(../draw_io/png/).

배치 규칙
- 층: presentation과 business logic은 위에서 아래로 쌓고, system access와 data access는 맨 아래에 나란히 둔다
  (둘 다 business logic 아래의 같은 단계이며 서로 호출하지 않는다). Layer 의존은 점선 화살표로 층 상자 바깥을 돌아 그린다.
- 노드 안의 제공·요구 연결은 결합 기호(ball과 socket이 맞물린 기호) 하나로 그린다. 기호는 제공 컴포넌트 바로 위에 두고,
  쓰는 컴포넌트가 여럿이면 기호 위의 수평선(인터페이스마다 높이가 다름)에서 갈라져 각 컴포넌트로 올라간다. 갈라지는 곳에 점을 찍는다.
  같은 줄의 이웃 컴포넌트끼리는 결합 기호를 옆으로 눕혀 잇는다. 수평선 순서는 선이 서로 가로지르는 수가 가장 적은 순서다.
- 노드 밖과의 연결: 위쪽 끝의 ball/socket은 노드 밖에서 오는 요청·주기 호출, 아래쪽 끝의 socket은 장치·외부 시스템·DB의 인터페이스다.
- Strict: 모든 연결 끝에 Port(작은 사각형)를 두고 이름을 컴포넌트 안에 적는다. 제공 Port는 p, 요구 Port는 r로 시작한다.
  Port 이름 아래에 인터페이스를 적고, 노드 밖과 통신하는 Port에만 통신 방식과 상대 수 [n]을 붙인다(노드 안 method call은 표시 없음).
- 컴포넌트 이름 아래 {…} = 컴포넌트 Multiplicity(인스턴스 수와 QA 근거 수).
- Simplified 오른쪽에 노드 안 제공 인터페이스의 정의(«interface», operation)를 둔다. operation은 5장 Component List에서 읽는다.
  큰 컴포넌트(MonitorEquipment)는 바깥 Port가 같은 이름의 부품 Port와 이어진다(Delegation).
"""
import html
import itertools
import os
import re

MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '05-Architectural_Design_Description',
                  'architectural_design_description.md')

FONT = 'fontFamily=Malgun Gothic;fontSize=14;'
INK = 'strokeColor=#181818;'
LINE = 'endArrow=none;html=1;rounded=0;' + INK
DEP = 'endArrow=open;endFill=0;dashed=1;html=1;rounded=0;' + INK
USE = DEP                 # Strict: 요구 socket → 제공 ball 의존(use)

CW, CH = 140, 56          # 컴포넌트 최소 폭·높이(Simplified)
PW, PH = 220, 84          # 부품(큰 컴포넌트 안) 최소 폭·높이
TAB = 48                  # 층 탭 높이
LANE_SP = {False: 20, True: 22}   # 수평선 간격 (Simplified, Strict)
GAP = 24                  # 아래 줄 컴포넌트 사이
SP_TOP = 132              # 위쪽 연결점(결합 기호) 간격
SP_BOT = {False: 26, True: 64}    # 아래쪽 연결점 간격 (Simplified, Strict)
SIDE_GAP = {False: 120, True: 230}
PT = 10                   # Port 크기
PFS = 12                  # Port 이름 글자 크기

SHORT = {}             # Port 이름 = p/r + 인터페이스 이름에서 I를 뺀 것


def short(i):
    return SHORT.get(i, i[1:])


NODES = {
    "rental": dict(
        title="대여·반납 노드 [3] (16 vCPU, 3대 모두 처리: 필요 1대분 + 장애 대비 2대)",
        count=3, md="## 대여·반납 노드",
        mult={"FC_DEV": "{3, 노드당 리더기 연결 약 17만}", "BL_RC": "{3, 2초 주기}",
              "DA_TX": "{3, 연결 반납 70·대여 80}"},
        presentation=[("FC_DEV", "ReturnFrontController"), ("FC_RN", "RentalFrontController")],
        business=[("BL_RT", "ProcessReturn"), ("BL_RN", "ProcessRental"), ("BL_RV", "ProcessReservation"), ("BL_RC", "RecoverInterrupted")],
        sp_top=160,                      # IReturnRecord·IRentalRecord 이름이 겹치지 않게
        pull=1.0,                        # 업무 컴포넌트를 쓰는 쪽 위로 당기고, 아래 줄 순서를 바꿔 선 교차를 28 → 22로 줄였다
        system=[("GW_MQ", "InspectionQueueGW"), ("GW_LK", "LockGW"), ("GW_KS", "KioskGW"), ("GW_PUSH", "PushGW")],
        data=[("DA_TX", "TransactionDAC"), ("DA_EQ", "EquipmentStatusDAC")],
        ext_top={"FC_DEV": ("ITagNotice", "ball", "pTagNotice «TCP» [1]"),
                 "FC_RN": ("IRentalRequest", "ball", "pRentalRequest «HTTP» [1]")},
        ext_bottom={"GW_MQ": ("IInspectionDelivery", "rInspectionDelivery «AMQP» [3]"), "GW_PUSH": ("IAppPush", "rAppPush «HTTPS» [1]"),
                    "GW_LK": ("ILockDevice", "rLockDevice «TCP» [*]"), "GW_KS": ("IKioskDevice", "rKioskDevice «TCP» [*]"),
                    "DA_TX": ("ITransactionData", "rTransactionData «SQL» [1]"), "DA_EQ": ("IEquipmentStatusData", "rEquipmentStatusData «SQL» [1]")},
        # (인터페이스, 제공 컴포넌트, [요구 컴포넌트]). 요구 컴포넌트가 없으면 위쪽 끝의 ball(노드 밖·주기 호출)
        links=[("IReturnNotice", "BL_RT", ["FC_DEV"]), ("IRental", "BL_RN", ["FC_RN"]), ("IReservation", "BL_RV", ["FC_RN"]),
               ("IInspectionJob", "GW_MQ", ["BL_RT"]), ("INotification", "GW_PUSH", ["BL_RT", "BL_RC"]),
               ("ILock", "GW_LK", ["BL_RT"]), ("IUnlock", "GW_LK", ["BL_RN"]),
               ("ILockStatus", "GW_LK", ["BL_RT", "BL_RN", "BL_RC"]), ("IDisplay", "GW_KS", ["BL_RT", "BL_RN", "BL_RC"]),
               ("IReturnRecord", "DA_TX", ["BL_RT"]), ("IRentalRecord", "DA_TX", ["BL_RN"]),
               ("ITakeover", "DA_TX", ["BL_RC"]), ("IDeviceFault", "DA_EQ", ["BL_RT", "BL_RN", "BL_RC"])]),
    "followup": dict(
        title="후속 처리 노드 [6] (16 vCPU, 5대 + 예비 1대, 모두 처리)",
        count=6, md="## 후속 처리 노드",
        mult={"DA_TX": "{6, 연결 상한 판정 20·정산 5}", "FC_MQ": "{6, 선취 150건}", "BL_DM": "{6, 동시 판정 32건}",
              "BL_RQ": "{6, 5초 주기}", "BL_ST": "{6, 대상 100건씩}", "GW_PG": "{6, 초당 50건}"},
        sp_top=170,                      # IPendingInspection·IRentalRestriction 등 긴 이름이 겹치지 않게
        pull=0.5,                        # 컴포넌트가 많아 업무 컴포넌트를 쓰는 쪽으로 당겨야 선이 덜 꼬인다
        presentation=[("FC_MQ", "InspectionFrontController")],
        business=[("BL_DM", "InspectDamage"), ("BL_RQ", "RecheckInspection"), ("BL_ST", "SettleFees"), ("BL_PAY", "PayFee")],
        system=[("GW_CM", "CameraGW"), ("GW_KS", "KioskGW"), ("GW_MQ", "InspectionQueueGW"), ("GW_PUSH", "PushGW"),
                ("GW_PG", "PaymentGW")],
        data=[("DA_IMG", "ReturnImageDAC"), ("DA_TX", "TransactionDAC"), ("DA_RP", "TransactionReplicaDAC"), ("DA_ST", "SettlementDAC")],
        ext_top={"FC_MQ": ("IInspectionDelivery", "socket", "rInspectionDelivery «AMQP» [3]")},
        ext_bottom={"GW_CM": ("ICameraDevice", "rCameraDevice «TCP» [*]"), "GW_KS": ("IKioskDevice", "rKioskDevice «TCP» [*]"),
                    "GW_PUSH": ("IAppPush", "rAppPush «HTTPS» [1]"), "GW_MQ": ("IInspectionDelivery", "rInspectionDelivery «AMQP» [3]"),
                    "GW_PG": ("IPaymentService", "rPaymentService «HTTPS» [1]"), "DA_IMG": ("IImageArchive", "rImageArchive «HTTPS» [1]"),
                    "DA_TX": ("ITransactionData", "rTransactionData «SQL» [1]"), "DA_RP": ("ITransactionQuery", "rTransactionQuery «SQL» [2]"),
                    "DA_ST": ("ISettlementData", "rSettlementData «SQL» [1]")},
        links=[("ISettlementCycle", "BL_ST", []), ("IInspection", "BL_DM", ["FC_MQ"]), ("IFeePayment", "BL_PAY", ["BL_ST"]),
               ("ICapture", "GW_CM", ["BL_DM"]), ("IDisplay", "GW_KS", ["BL_DM"]),
               ("INotification", "GW_PUSH", ["BL_DM", "BL_ST", "BL_PAY"]), ("IInspectionRequeue", "GW_MQ", ["BL_RQ"]),
               ("IPaymentApproval", "GW_PG", ["BL_PAY"]), ("IImageRecord", "DA_IMG", ["BL_DM"]),
               ("IInspectionRecord", "DA_TX", ["BL_DM"]), ("IPendingInspection", "DA_TX", ["BL_RQ"]),
               ("IRentalRestriction", "DA_TX", ["BL_ST"]),
               ("ISettlementSource", "DA_RP", ["BL_ST"]), ("ISettlementRecord", "DA_ST", ["BL_ST"]),
               ("IPaymentRecord", "DA_ST", ["BL_PAY"]), ("IBillingKey", "DA_ST", ["BL_PAY"])]),
    "monitor": dict(
        title="장비 감시 노드 [3] (16 vCPU, 2대 + 예비 1대, 구간 lease)",
        count=3, md="## 장비 감시 노드",
        mult={"BL_HC": "{3, 대여소 구간 lease로 나눔}", "DA_TX": "{3, 그룹 연결 상한 10}"},
        presentation=[],
        business=[("BL_HC", "MonitorEquipment")],
        parts={"BL_HC": [("SC", "ScheduleCheck\n(200초에 구간 장치 배치,\n구간 lease·주기 완료 기록)"),
                         ("JD", "JudgeFault\n(고장 응답 / 연속 3회 무응답,\n서비스 조정·알림 마무리)"),
                         ("RQ", "RecheckDevice\n(의심·복구 확인 30초, 복구 감시 60초,\n넘겨받은 구간 큐 재구성)")]},
        sp_top=200,                      # IEquipmentStatusRecord 등 긴 이름이 이웃 연결점과 겹치지 않게
        deleg_top={"BL_HC": "SC"},       # 큰 컴포넌트의 위쪽 바깥 Port가 이어지는 부품
        system=[("GW_DS", "StatusQueryGW"), ("GW_PUSH", "PushGW")],
        data=[("DA_EQ", "EquipmentStatusDAC"), ("DA_TX", "TransactionDAC")],
        ext_top={},
        ext_bottom={"GW_DS": ("IDeviceStatus", "rDeviceStatus «TCP» [*]"), "GW_PUSH": ("IAppPush", "rAppPush «HTTPS» [1]"),
                    "DA_EQ": ("IEquipmentStatusData", "rEquipmentStatusData «SQL» [1]"), "DA_TX": ("ITransactionData", "rTransactionData «SQL» [1]")},
        links=[("ICheckCycle", "BL_HC", []), ("IQueryResult", "JD", ["SC", "RQ"]), ("IRecheck", "RQ", ["JD", "SC"]),
               ("IStatusQuery", "GW_DS", ["SC", "RQ"]), ("INotification", "GW_PUSH", ["JD"]),
               ("ICheckAssignment", "DA_EQ", ["SC"]), ("IEquipmentStatusRecord", "DA_EQ", ["JD"]),
               ("IAbnormalDevice", "DA_EQ", ["RQ"]), ("IDockService", "DA_TX", ["JD"])]),
    "query": dict(
        title="조회 노드 [3] (16 vCPU, 2대 + 예비 1대, 모두 처리)",
        count=3, md="## 조회 노드",
        mult={"DA_RP": "{3, 복제본 2대에 번갈아}"},
        presentation=[("FC_Q", "QueryFrontController")],
        business=[("BL_Q", "QueryStation")],
        system=[],
        data=[("DA_RP", "TransactionReplicaDAC"), ("DA_ST", "SettlementDAC"), ("DA_EQ", "EquipmentStatusDAC")],
        ext_top={"FC_Q": ("IQueryRequest", "ball", "pQueryRequest «HTTP» [1]")},
        ext_bottom={"DA_RP": ("ITransactionQuery", "rTransactionQuery «SQL» [2]"),
                    "DA_EQ": ("IEquipmentStatusData", "rEquipmentStatusData «SQL» [1]"),
                    "DA_ST": ("ISettlementData", "rSettlementData «SQL» [1]")},
        links=[("IStationQuery", "BL_Q", ["FC_Q"]), ("IStationView", "DA_RP", ["BL_Q"]),
               ("IPaymentHistory", "DA_ST", ["BL_Q"]), ("IEquipmentView", "DA_EQ", ["BL_Q"])]),
}


class Doc:
    def __init__(self):
        self.cells, self.n = [], 0

    def nid(self, p='v'):
        self.n += 1
        return '%s%d' % (p, self.n)

    def vertex(self, value, style, x, y, w, h, parent='1'):
        cid = self.nid()
        self.cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="%s"><mxGeometry x="%d" y="%d" '
                          'width="%d" height="%d" as="geometry"/></mxCell>'
                          % (cid, html.escape(value, quote=True), style, parent, x, y, w, h))
        return cid

    def line(self, pts, style=LINE):
        (sx, sy), (tx, ty), mid = pts[0], pts[-1], pts[1:-1]
        self.cells.append('<mxCell id="%s" style="%s" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                          '<mxPoint x="%d" y="%d" as="sourcePoint"/><mxPoint x="%d" y="%d" as="targetPoint"/>%s'
                          '</mxGeometry></mxCell>'
                          % (self.nid('e'), style, sx, sy, tx, ty,
                             '<Array as="points">%s</Array>' % ''.join('<mxPoint x="%d" y="%d"/>' % p for p in mid)
                             if mid else ''))

    def text(self, s, x, y, w=160, h=18, align='left', valign='middle', size=13):
        self.vertex(s, 'text;html=1;whiteSpace=nowrap;align=%s;verticalAlign=%s;spacing=0;fontFamily=Malgun Gothic;'
                    'fontSize=%d;' % (align, valign, size), x, y, w, h)

    def layer(self, name, x, y, w, h):
        self.vertex('<i>«layer»</i><br><b>%s</b>' % name,
                    'shape=folder;tabWidth=130;tabHeight=%d;tabPosition=left;html=1;verticalAlign=top;align=left;'
                    'spacingLeft=6;spacingTop=0;fillColor=none;' % TAB + INK + FONT, x, y, w, h)

    def component(self, label, x, y, w, h, top_pad, align='center'):
        c = self.vertex(label, 'rounded=0;html=1;whiteSpace=wrap;verticalAlign=top;align=%s;spacingTop=%d;'
                        'spacingLeft=8;spacingRight=8;fillColor=#FFFFFF;' % (align, top_pad) + INK + FONT, x, y, w, h)
        self.vertex('', 'shape=module;jettyWidth=6;jettyHeight=3;html=1;fillColor=#FFFFFF;' + INK, w - 24, 6, 14, 14, c)

    def joint(self, cx, cy, direction='north'):  # ball(제공 쪽)과 socket(요구 쪽)이 맞물린 기호
        self.vertex('', 'shape=providedRequiredInterface;html=1;fillColor=#FFFFFF;direction=%s;' % direction + INK,
                    cx - 10, cy - 10, 20, 20)

    def dot(self, cx, cy):  # 선이 갈라지는 점
        self.vertex('', 'ellipse;html=1;fillColor=#181818;' + INK, cx - 3, cy - 3, 6, 6)

    def ball(self, cx, cy):
        self.vertex('', 'ellipse;html=1;fillColor=#FFFFFF;' + INK, cx - 8, cy - 8, 16, 16)

    def socket(self, cx, y, opening='down'):  # y = 선이 닿는 끝
        if opening == 'down':
            self.vertex('', 'shape=requiredInterface;html=1;fillColor=none;direction=north;' + INK, cx - 10, y, 20, 12)
        else:
            self.vertex('', 'shape=requiredInterface;html=1;fillColor=none;direction=south;' + INK, cx - 10, y - 12, 20, 12)

    def side_socket(self, x, cy, opening):  # x = 선이 닿는 끝, opening = 열린 쪽
        self.vertex('', 'shape=requiredInterface;html=1;fillColor=none;direction=%s;'
                    % ('west' if opening == 'right' else 'east') + INK, x if opening == 'right' else x - 12, cy - 10, 12, 20)

    def port(self, cx, cy):
        self.vertex('', 'rounded=0;html=1;fillColor=#FFFFFF;' + INK, cx - PT // 2, cy - PT // 2, PT, PT)

    def xml(self, name):
        return ('<mxfile host="gen_ch5_structure"><diagram name="%s" id="%s"><mxGraphModel dx="1200" dy="800" grid="1" '
                'gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" math="0" '
                'shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel></diagram>'
                '</mxfile>\n' % (name, name, ''.join(self.cells)))


def order_lanes(segs):
    """segs: 이름 → ([위에서 내려오는 선의 x], 아래로 이어지는 선의 x). 가로지름이 가장 적은 수평선 순서(위→아래)."""
    def crossings(order):
        rank = {i: k for k, i in enumerate(order)}
        n = 0
        for i, (xs, bx) in segs.items():
            lo, hi = min(xs + [bx]), max(xs + [bx])
            for j, (xs2, bx2) in segs.items():
                if j != i:
                    n += sum(1 for x in xs2 if lo < x < hi and rank[i] < rank[j])
                    n += 1 if lo < bx2 < hi and rank[i] > rank[j] else 0
        return n
    names = sorted(segs, key=lambda i: segs[i][1])
    if len(names) <= 8:
        return list(min(itertools.permutations(names), key=crossings))
    best, cost = names, crossings(names)
    improved = True
    while improved:
        improved = False
        for a, b in itertools.combinations(range(len(best)), 2):
            cand = best[:]
            cand[a], cand[b] = cand[b], cand[a]
            c = crossings(cand)
            if c < cost:
                best, cost, improved = cand, c, True
        for a in range(len(best)):                # 하나를 빼서 다른 자리에 넣어 보기
            for b in range(len(best)):
                if a == b:
                    continue
                cand = best[:a] + best[a + 1:]
                cand.insert(b, best[a])
                c = crossings(cand)
                if c < cost:
                    best, cost, improved = cand, c, True
    return best


PLH = 50                  # Port 이름 상자 높이(3줄)


def iface_ops(spec):
    """5장 Component List 표에서 이 노드의 인터페이스별 operation을 읽는다. {인터페이스: [operation, ...]}"""
    text = open(MD, encoding='utf-8').read()
    if spec.get("_all"):
        sec = text
    else:
        sec = text[text.index(spec["md"] + "\n"):]
    if not spec.get("_all"):
        sec = sec[sec.index("## Component List"):]
        sec = sec[:sec.index("\n## ", 5)]
    ops = {}
    for line in sec.splitlines():
        cols = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cols) < 5 or not cols[3].startswith('I'):
            continue
        found = []
        for m in re.finditer(r'· ([A-Za-z]\w*\([^)]*\)(?:: [\w\[\]]+)?)', cols[4]):
            found.append(m.group(1))
        if found or cols[3] not in ops:
            ops[cols[3]] = found
    if not spec.get("_all"):                     # "대여·반납 노드와 같음"이면 다른 노드의 정의를 쓴다
        every = iface_ops({"_all": True})
        for i, o in ops.items():
            if not o:
                ops[i] = every.get(i, [])
    return ops


def plabel(name):
    """Port 이름 · 인터페이스 · (노드 밖과 통신하는 Port만) 통신 방식과 상대 수.
    작성 안내 26쪽: 일반 method call/return은 stereotype을 붙이지 않는다. 32쪽: "Port 이름: 인터페이스"."""
    base, _, rest = name.partition(' «')
    label = '%s:<br>I%s' % (base, base[1:])
    return label + ('<br>«' + rest if rest else '')


def build(spec, strict):
    global SP_TOP
    SP_TOP = spec.get("sp_top", 132)      # 위쪽 연결점 간격(인터페이스 이름이 긴 노드는 넓힌다)
    LANE = LANE_SP[strict]
    d = Doc()
    names = {}
    for key in ("presentation", "business", "system", "data"):
        names.update(dict(spec[key]))
    parts = spec.get("parts", {})
    parent = {}
    for comp, ps in parts.items():
        for pid, pname in ps:
            names[pid] = pname
            parent[pid] = comp
    row = {c: 'P' for c, _ in spec["presentation"]}
    row.update({c: 'B' for c, _ in spec["business"]})
    row.update({c: 'B' for c in parent})
    row.update({c: 'L' for c, _ in spec["system"] + spec["data"]})
    order_in = {}
    for key in ("presentation", "business", "system", "data"):
        for k, (c, _) in enumerate(spec[key]):
            order_in[c] = k
    for comp, ps in parts.items():
        for k, (pid, _) in enumerate(ps):
            order_in[pid] = k

    # ---- 연결 분류와 연결점(slot)
    top, bot = {}, {}                         # 컴포넌트 → [(종류, 인터페이스)]

    def add(dct, c, item):
        if item not in dct.setdefault(c, []):
            dct[c].append(item)
    down, bus, side, free = [], [], [], []
    for c, (i, kind, _) in spec["ext_top"].items():
        add(top, c, ('ext', i))
    for i, prov, clients in spec["links"]:
        if not clients:
            free.append((i, prov))
            add(top, prov, ('free', i))
            if strict and prov in spec.get("deleg_top", {}):
                add(top, spec["deleg_top"][prov], ('dtop', i))
    for i, prov, clients in spec["links"]:
        if not clients:
            continue
        if row[clients[0]] != row[prov]:
            down.append((i, prov, clients))
            add(top, prov, ('prov', i))
            for c in clients:
                if strict and c in parent:
                    add(bot, c, ('dreq', i))
                    add(bot, parent[c], ('req', i))
                else:
                    add(bot, c, ('req', i))
        elif len(clients) == 1:
            side.append((i, prov, clients[0]))
        else:
            bus.append((i, prov, clients))
            add(top, prov, ('prov', i))
            for c in clients:
                add(top, c, ('breq', i))
    for c, (i, _) in spec["ext_bottom"].items():
        add(bot, c, ('ext', i))
    for c in names:
        top.setdefault(c, [])
        bot.setdefault(c, [])

    # ---- 크기
    def tiers(c):
        if not strict or c in parts:
            return 0
        return 2 if len(bot[c]) > 1 else len(bot[c])
    W, H = {}, {}
    for c in names:
        if c in parts:
            continue
        nt, nb = len(top[c]), len(bot[c])
        base = PW if c in parent else (CW + 30 if strict else CW)
        W[c] = max(base, SP_TOP * nt + 10 if nt > 1 else 0, SP_BOT[strict] * nb + 40)
        label = dict(spec["presentation"] + spec["business"] + spec["system"] + spec["data"]).get(c, "")
        W[c] = max(W[c], int(len(label) * 10.5) + 56)   # 영문 이름(굵게 14pt)과 아이콘
        m = spec["mult"].get(c, '{%d}' % spec["count"])
        W[c] = max(W[c], sum(12 if ord(ch) > 0x3000 else 7 for ch in m) + 40)   # Multiplicity(12pt)
        if strict and c in spec.get("ext_top", {}):
            W[c] = max(W[c], int(len(spec["ext_top"][c][2]) * 7.5) + 80)  # 위쪽 Port 이름과 아이콘
        body = PH - 20 if c in parent else CH - 20 + 18
        H[c] = body + 20 if not strict else (52 if nt else 10) + body + PLH * tiers(c) + 4
    side_pairs = {frozenset((p, c)) for _, p, c in side}

    def gap(a, b, base):
        return SIDE_GAP[strict] if frozenset((a, b)) in side_pairs else base
    for comp, ps in parts.items():
        ids = [p for p, _ in ps]
        inner = sum(W[p] for p in ids) + sum(gap(a, b, 50) for a, b in zip(ids, ids[1:]))
        W[comp] = max(inner + 60, (SP_TOP * len(bot[comp]) + 40) if strict else 0)

    # ---- 가로 위치: 아래 줄 → business → presentation
    lower = [c for c, _ in spec["system"] + spec["data"]]
    bl = [c for c, _ in spec["business"]]
    bl_natural = sum(W[c] for c in bl) + sum(gap(a, b, 60) for a, b in zip(bl, bl[1:])) + 80
    X = {}

    fixed = {}                                   # (컴포넌트, 위치, 순번) → 정해 둔 x

    def slot_x(c, k, n, where):
        x, w = X[c], W[c]
        if (c, where, k) in fixed:
            return fixed[(c, where, k)]
        if where == 'bot' and strict and c not in parts:
            return x + (w - SP_BOT[True] * n) // 2 + SP_BOT[True] * k + SP_BOT[True] // 2
        if where == 'top' and n > 1 and c in parent:          # 부품 위: 왼쪽에 모아 둔다(큰 컴포넌트 머리글과 겹치지 않게)
            return x + 30 + k * SP_TOP
        if where == 'top' and n > 1:                          # 결합 기호 이름이 겹치지 않게 일정 간격
            return x + (w - SP_TOP * n) // 2 + SP_TOP * k + SP_TOP // 2
        return x + w * (k + 1) // (n + 1)

    def place_lower(g):
        x, boxes = 40, {}
        for key in ("system", "data"):
            ids = [c for c, _ in spec[key]]
            if not ids:                                  # 장치·외부 시스템을 쓰지 않는 노드(조회)는 system access 층이 없다
                continue
            n0, w0 = len(top[ids[0]]), W[ids[0]]
            first_off = (w0 - SP_TOP * n0) // 2 + SP_TOP // 2 if n0 > 1 else w0 // 2
            left_pad = max(30, 150 - first_off)          # 첫 연결선이 층 탭 글자를 지나지 않게
            box_l = x
            x += left_pad
            for c in ids:
                X[c] = x
                x += W[c] + g
            boxes[key] = (box_l, x - g + 30)
            x = x - g + 30 + 24
        return boxes, x - 24
    low_boxes, low_w = place_lower(GAP)
    if bl_natural > low_w:
        low_boxes, low_w = place_lower(GAP + (bl_natural - low_w) // max(len(lower) - 2, 1))
    total_w = max(low_w, bl_natural)
    x0, span = 40, total_w - 80
    # business 컴포넌트는 고르게 놓은 자리에 두되, pull(0~1)만큼 자기가 부르는 아래 줄 결합 기호들의 가운데로 당긴다
    pull = spec.get("pull", 0)
    for k, c in enumerate(bl):
        even = x0 + span * (2 * k + 1) // (2 * len(bl))
        members = [p for p, _ in parts.get(c, [])] or [c]
        tx = []
        for i, prov, clients in down:
            if row[prov] == 'L' and any(m in clients for m in members):
                kk = [it[1] for it in top[prov]].index(i)
                tx.append(X[prov] + W[prov] * (kk + 1) // (len(top[prov]) + 1))
        centre = even + pull * (sum(tx) / len(tx) - even) if tx else even
        X[c] = int(centre) - W[c] // 2
    fcw = {}                                     # 업무 컴포넌트 위에 놓일 FrontController 폭(서로 겹치지 않게)
    for i, prov, clients in down:
        if row[clients[0]] == 'P' and prov in X:
            fcw[prov] = max(fcw.get(prov, 0), max(W[c] for c in clients))
    for a, b in zip(bl, bl[1:]):
        X[b] = max(X[b], X[a] + W[a] + gap(a, b, 60))
        if a in fcw and b in fcw:
            X[b] = max(X[b], X[a] + W[a] // 2 + (fcw[a] + fcw[b]) // 2 + 60 - W[b] // 2)
    over = X[bl[-1]] + W[bl[-1]] - (total_w - 40)
    if over > 0:
        X[bl[-1]] -= over
        for a, b in reversed(list(zip(bl, bl[1:]))):
            X[a] = min(X[a], X[b] - gap(a, b, 60) - W[a])
    for comp, ps in parts.items():
        x = X[comp] + 30
        ids = [p for p, _ in ps]
        for k, p in enumerate(ids):
            X[p] = x
            x += W[p] + (gap(p, ids[k + 1], 50) if k + 1 < len(ids) else 0)

    def top_x(c, i):
        items = [it for it in top[c]]
        k = [it[1] for it in items].index(i)
        return slot_x(c, k, len(items), 'top')
    fc_x = {}                                    # FrontController 아래로 가는 연결의 x
    for i, prov, clients in down:
        if row[clients[0]] == 'P':
            for c in clients:
                fc_x.setdefault(c, []).append(top_x(prov, i))
    for c, xs in fc_x.items():                   # 업무 컴포넌트 여럿을 부르면 그 연결들을 모두 덮도록 넓힌다
        if len(xs) > 1:
            W[c] = max(W[c], max(xs) - min(xs) + 120)
        X[c] = (min(xs) + max(xs)) // 2 - W[c] // 2
    for i, prov, clients in down:                # 그 연결의 요구 Port는 아래 업무 컴포넌트의 제공 Port와 같은 x
        if row[clients[0]] == 'P':
            for c in clients:
                fixed[(c, 'bot', [it[1] for it in bot[c]].index(i))] = top_x(prov, i)

    # ---- 세로 위치
    S = 18 if strict else 0
    Y = {}
    if spec["presentation"]:
        P_TOP = 0
        P_SYM = P_TOP + TAB + 34
        P_COMP = P_SYM + 50 + S
        for c, _ in spec["presentation"]:
            Y[c] = P_COMP
        P_BOT = P_COMP + max(H[c] for c, _ in spec["presentation"]) + (66 if strict else 30)
        B_TOP = P_BOT + (40 if strict else 50)
    else:
        B_TOP = 0
    has_free = any(row[p] == 'B' for _, p in free)
    B_COMP = B_TOP + TAB + 30 + (50 + S if has_free else 0)
    for c in bl:
        Y[c] = B_COMP
    comp_bus = {comp: [b for b in bus if b[1] in parent and parent[b[1]] == comp] for comp in parts}
    comp_deleg = {}
    for comp, ps in parts.items():
        bus_lanes = len(comp_bus[comp])
        y = Y[comp] + (64 if spec.get("mult", {}).get(comp) else 44)   # 이름 아래 {…} 줄과 겹치지 않게
        lane_y = {}
        for k, b in enumerate(comp_bus[comp]):
            lane_y[b[0]] = y + 6 + k * LANE
        joint_y = y + 6 + bus_lanes * LANE + 18 if bus_lanes else None
        p_top = (joint_y + 30 + S) if bus_lanes else y + 10
        for p, _ in ps:
            Y[p] = p_top
        p_bot = p_top + max(H[p] for p, _ in ps)
        if strict:
            dl = sorted({it[1] for it in bot[comp]})
            comp_deleg[comp] = dict(bus_lane=lane_y, joint_y=joint_y, d0=p_bot + 26)
            H[comp] = p_bot + 26 + len(dl) * LANE + 10 - Y[comp]
        else:
            comp_deleg[comp] = dict(bus_lane=lane_y, joint_y=joint_y)
            H[comp] = p_bot + 26 - Y[comp]
    B_COMP_BOT = max(Y[c] + H[c] for c in bl)
    B_BOT = B_COMP_BOT + (66 if strict else 30)
    low_down = [l for l in down if row[l[1]] == 'L']
    LANE0 = B_BOT + (30 if strict else 20)
    J_Y = LANE0 + len(low_down) * LANE + (20 if strict else 16)
    L_TOP = J_Y + 30
    L_COMP = L_TOP + TAB + 30 + S
    if strict:                                   # 제공 ball을 층 경계에 두고 수평선 바로 아래에 붙인다
        L_TOP = LANE0 + len(low_down) * LANE + 34 - TAB
        L_COMP = L_TOP + TAB + 44
    for c in lower:
        Y[c] = L_COMP
    L_BOT = L_COMP + max(H[c] for c in lower) + 30

    # ---- 아래쪽 연결점 순서(목표 x 순)
    target = {}
    for i, prov, _ in low_down:
        target[i] = top_x(prov, i)

    def bot_x(c, i, kind):
        return slot_x(c, bot[c].index((kind, i)), len(bot[c]), 'bot')
    for comp in parts:
        bot[comp].sort(key=lambda it: target.get(it[1], 0))
        for k, it in enumerate(bot[comp]):       # 바깥 Port를 결합 기호 바로 위에 두어 선을 곧게
            if X[comp] + 20 < target.get(it[1], -1) < X[comp] + W[comp] - 20:
                fixed[(comp, 'bot', k)] = target[it[1]]
        if strict and comp in spec.get("deleg_top", {}):
            p = spec["deleg_top"][comp]
            for k, it in enumerate(top[comp]):
                if it[0] == 'free':
                    fixed[(comp, 'top', k)] = top_x(p, it[1])
    for c in names:
        if c in parts:
            continue
        if c in parent and strict:
            bot[c].sort(key=lambda it: bot_x(parent[c], it[1], 'req'))
        else:
            bot[c].sort(key=lambda it: target.get(it[1], 0))

    # ---- 층
    if spec["presentation"]:
        d.layer("presentation", 10, P_TOP, total_w - 10, P_BOT - P_TOP)
    d.layer("business logic", 10, B_TOP, total_w - 10, B_BOT - B_TOP)
    if "system" in low_boxes:
        d.layer("system access", low_boxes["system"][0], L_TOP, low_boxes["system"][1] - low_boxes["system"][0],
                L_BOT - L_TOP)
    d.layer("data access", low_boxes["data"][0], L_TOP, low_boxes["data"][1] - low_boxes["data"][0], L_BOT - L_TOP)

    # ---- 컴포넌트
    for c in names:
        if c in parts:
            d.component('<b>%s</b><br><span style="font-size:12px">%s</span>'
                        % (names[c], html.escape(spec["mult"].get(c, '{%d}' % spec["count"]))), X[c], Y[c], W[c], H[c], 12)
            continue
        lines = names[c].split('\n')
        label = '<b>%s</b>' % lines[0]
        if c not in parent:                      # 컴포넌트 Multiplicity(작성 안내 32·34쪽 {…}, 36쪽)
            label += '<br><span style="font-size:12px">%s</span>' % html.escape(spec["mult"].get(c, '{%d}' % spec["count"]))
        if len(lines) > 1:
            label += '<br><span style="font-size:12px">%s</span>' % '<br>'.join(lines[1:])
        pad = (56 if top[c] else 12) if strict else (12 if c in parent else 20)
        d.component(label, X[c], Y[c], W[c], H[c], pad)

    ports = []                                   # (x, y, 이름, 위치)

    def port_top(c, i, name):
        if strict:
            ports.append((top_x(c, i), Y[c], name, 'top'))

    def port_bot(c, i, kind, name):
        if strict:
            ports.append((bot_x(c, i, kind), Y[c] + H[c], name, 'bot', bot[c].index((kind, i))))

    # ---- 노드 밖(위): FC의 ball/socket, 주기 호출 ball
    for c, (i, kind, pname) in spec["ext_top"].items():
        cx = top_x(c, i)
        sy = Y[c] - 50 - S
        if kind == 'ball':
            d.ball(cx, sy)
            d.line([(cx, sy + 8), (cx, Y[c])])
        else:
            d.socket(cx, sy + 6, 'up')
            d.line([(cx, sy + 6), (cx, Y[c])])
        d.text(i, cx + 14, sy - 9)
        port_top(c, i, pname)
    for i, prov in free:
        cx = top_x(prov, i)
        sy = Y[prov] - 44 - S
        d.ball(cx, sy)
        d.line([(cx, sy + 8), (cx, Y[prov])])
        d.text(i, cx + 14, sy - 9)
        if strict:
            port_top(prov, i, 'p' + short(i))
            if prov in parts:                        # Delegation: 바깥 Port → 부품 Port
                p = spec["deleg_top"][prov]
                px = top_x(p, i)
                mid = Y[prov] + 30
                d.line([(cx, Y[prov]), (cx, mid), (px, mid), (px, Y[p])] if px != cx else [(cx, Y[prov]), (cx, Y[p])])
                port_top(p, i, 'p' + short(i))

    # ---- presentation → business
    for i, prov, clients in down:
        if row[clients[0]] != 'P':
            continue
        cx = top_x(prov, i)
        c = clients[0]
        if strict:                               # 요구 socket - - -> 아래 층 경계의 제공 ball
            cb, by = Y[c] + H[c], B_TOP + TAB
            d.line([(cx, cb), (cx, cb + 14)])
            d.socket(cx, cb + 14)
            d.line([(cx, cb + 26), (cx, by - 8)], USE)
            d.ball(cx, by)
            d.line([(cx, by + 8), (cx, Y[prov])])
            d.text(i, cx + 12, by + 4)
        else:
            jy = (P_BOT + B_TOP) // 2
            d.line([(cx, Y[c] + H[c]), (cx, jy - 10)])
            d.joint(cx, jy)
            d.line([(cx, jy + 10), (cx, Y[prov])])
            d.text(i, cx + 14, jy - 18)
        port_bot(c, i, 'req', 'r' + short(i))
        port_top(prov, i, 'p' + short(i))

    # ---- 같은 줄 이웃: 옆으로 눕힌 결합 기호
    for i, prov, c in side:
        my = Y[c] + H[c] // 2 if c not in parent else Y[c] + min(H[c], H[prov]) // 2
        if X[prov] > X[c]:
            ex, px, direction = X[c] + W[c], X[prov], 'west'
        else:
            ex, px, direction = X[c], X[prov] + W[prov], 'east'
        jx = (ex + px) // 2
        if strict:
            sg = 1 if direction == 'west' else -1  # 제공 쪽 방향
            d.line([(ex, my), (ex + sg * 14, my)])
            d.side_socket(ex + sg * 14, my, 'right' if sg > 0 else 'left')
            d.line([(ex + sg * 26, my), (px - sg * 30, my)], USE)
            d.ball(px - sg * 22, my)
            d.line([(px - sg * 14, my), (px, my)])
            d.text(i, (ex + px) // 2 - 70, my + 12, 140, align='center')
        else:
            d.line([(ex, my), (jx - 10 if direction == 'west' else jx + 10, my)])
            d.joint(jx, my, direction)
            d.line([(jx + 10 if direction == 'west' else jx - 10, my), (px, my)])
            d.text(i, jx - 70, my + 14, 140, align='center')
        if strict:
            left, right = (ex, px) if direction == 'west' else (px, ex)
            rname, pname_ = 'r' + short(i), 'p' + short(i)
            lname, rlabel = (rname, pname_) if direction == 'west' else (pname_, rname)
            d.port(left, my)
            d.port(right, my)
            d.text(plabel(lname), left + 8, my - 56, 100, PLH, 'left', 'bottom', PFS)
            d.text(plabel(rlabel), right - 108, my - 56, 100, PLH, 'right', 'bottom', PFS)

    # ---- 큰 컴포넌트 안: 위쪽 수평선(여러 부품이 쓰는 인터페이스), Delegation(Strict)
    for comp in parts:
        info = comp_deleg[comp]
        for i, prov, clients in comp_bus[comp]:
            y, cx, jy = info["bus_lane"][i], top_x(prov, i), info["joint_y"]
            xs = [top_x(c, i) for c in clients]
            if strict:
                for c, ax in zip(clients, xs):
                    d.line([(ax, Y[c]), (ax, Y[c] - 14)])
                    d.socket(ax, Y[c] - 14, 'up')
                    d.line([(ax, Y[c] - 26), (ax, y), (cx, y), (cx, jy - 8)], USE)
                d.ball(cx, jy)
                d.line([(cx, jy + 8), (cx, Y[prov])])
                d.text(i, cx + 12, jy - 9)
            else:
                for c, ax in zip(clients, xs):
                    d.line([(ax, Y[c]), (ax, y)])
                lo, hi = min(xs + [cx]), max(xs + [cx])
                d.line([(lo, y), (hi, y)])
                for x in xs + [cx]:
                    if lo < x < hi:
                        d.dot(x, y)
                d.line([(cx, y), (cx, jy - 10)])
                d.joint(cx, jy)
                d.line([(cx, jy + 10), (cx, Y[prov])])
                d.text(i, cx + 14, jy - 2)
            port_top(prov, i, 'p' + short(i))
            for c in clients:
                port_top(c, i, 'r' + short(i))
        if strict:
            outer = [it[1] for it in bot[comp]]
            segs = {}
            for i in outer:
                xs = [bot_x(p, i, 'dreq') for p, _ in parts[comp] if ('dreq', i) in bot[p]]
                segs[i] = (xs, bot_x(comp, i, 'req'))
            for k, i in enumerate(order_lanes(segs)):
                y = info["d0"] + k * LANE
                xs, ox = segs[i]
                for p, _ in parts[comp]:
                    if ('dreq', i) in bot[p]:
                        ax = bot_x(p, i, 'dreq')
                        d.line([(ax, Y[p] + H[p]), (ax, y)])
                        port_bot(p, i, 'dreq', 'r' + short(i))
                lo, hi = min(xs + [ox]), max(xs + [ox])
                if hi > lo:
                    d.line([(lo, y), (hi, y)])
                for x in xs + [ox]:
                    if lo < x < hi:
                        d.dot(x, y)
                d.line([(ox, y), (ox, Y[comp] + H[comp])])

    # ---- business → 아래 줄
    def client_points(i, clients):
        pts = []
        for c in clients:
            owner = parent[c] if (strict and c in parent) else c
            pt = (bot_x(owner, i, 'req'), Y[owner] + H[owner], owner)
            if pt not in pts:
                pts.append(pt)
        return pts
    # 목표 x가 다른 인터페이스의 요구 쪽 세로선과 거의 겹치면(12 미만) 제공 컴포넌트 안에서 24 이상 떨어진 가장 가까운 x로 옮긴다
    for i, prov, cl in (low_down if not strict else []):
        others = [p[0] for j, _, cl2 in low_down if j != i for p in client_points(j, cl2)]
        if any(abs(x - target[i]) < 12 for x in others):
            mates = [target[j] for j, p2, _ in low_down if p2 == prov and j != i]   # 같은 컴포넌트의 이웃 결합 기호(이름 폭)
            cand = [x for x in range(X[prov] + 20, X[prov] + W[prov] - 19, 2) if all(abs(x - m) >= 120 for m in mates)] \
                or [target[i]]
            target[i] = max(cand, key=lambda nx: (min(min(abs(x - nx) for x in others), 24), -abs(nx - target[i])))
    segs = {i: ([p[0] for p in client_points(i, cl)], target[i]) for i, _, cl in low_down}
    for k, i in enumerate(order_lanes(segs)):
        prov = next(l[1] for l in low_down if l[0] == i)
        clients = next(l[2] for l in low_down if l[0] == i)
        y, cx = LANE0 + k * LANE, target[i]
        pts = client_points(i, clients)
        if not strict and len(pts) == 1 and 0 < abs(pts[0][0] - cx) < 12:     # 거의 같은 x면 곧게
            pts = [(cx,) + pts[0][1:]]
        if strict:                               # 요구 socket - - -> 아래 층 경계의 제공 ball
            body = L_TOP + TAB
            # 같은 ball로 가는 의존선은 겹치면 점선 무늬가 어긋나 실선처럼 보이므로 한 번씩만 긋는다
            xs = [p[0] for p in pts]
            lo, hi = min(xs + [cx]), max(xs + [cx])
            if hi > lo:
                d.line([(lo, y), (hi, y)], LINE.replace('endArrow=none;', 'endArrow=none;dashed=1;'))
            for x in xs + [cx]:
                if lo < x < hi:
                    d.dot(x, y)
            d.line([(cx, y if hi > lo else pts[0][1] + 26), (cx, body - 8)], USE)
            for ax, ay, owner in pts:
                d.line([(ax, ay), (ax, ay + 14)])
                d.socket(ax, ay + 14)
                if hi > lo:
                    d.line([(ax, ay + 26), (ax, y)], LINE.replace('endArrow=none;', 'endArrow=none;dashed=1;'))
                if owner in parts:
                    ports.append((ax, ay, 'r' + short(i), 'obot'))
                else:
                    port_bot(owner, i, 'req', 'r' + short(i))
            d.ball(cx, body)
            d.line([(cx, body + 8), (cx, Y[prov])])
            d.text(i, cx + 12, body + 4)
            port_top(prov, i, 'p' + short(i))
            continue
        for ax, ay, owner in pts:
            d.line([(ax, ay), (ax, y)])
        xs = [p[0] for p in pts]
        lo, hi = min(xs + [cx]), max(xs + [cx])
        if hi > lo:
            d.line([(lo, y), (hi, y)])
        for x in xs + [cx]:
            if lo < x < hi:
                d.dot(x, y)
        d.line([(cx, y), (cx, J_Y - 10)])
        d.joint(cx, J_Y)
        d.line([(cx, J_Y + 10), (cx, Y[prov])])
        d.text(i, cx + 14, J_Y - 2)
        port_top(prov, i, 'p' + short(i))

    # ---- 노드 밖(아래): 장치·외부 시스템·DB
    for c, (i, pname) in spec["ext_bottom"].items():
        cx = bot_x(c, i, 'ext')
        d.line([(cx, Y[c] + H[c]), (cx, L_BOT + 50)])
        d.socket(cx, L_BOT + 50)
        d.text(i, cx - 90, L_BOT + 66, 180, align='center')
        port_bot(c, i, 'ext', pname)

    # ---- Port와 이름(Strict)
    for pt in ports:
        x, y, name, where = pt[:4]
        d.port(x, y)
        if where == 'top':
            if any(x == q[0] and q[3] == 'top' and q[1] != y for q in ports):   # Delegation으로 위아래가 이어진 Port
                d.text(plabel(name), x + 10, y + 7, 120, PLH, 'left', 'top', PFS)
            else:
                d.text(plabel(name), x - 60, y + 7, 120, PLH, 'center', 'top', PFS)
        elif where == 'bot':
            t = pt[4] % 2 if len([q for q in ports if q[3] == 'bot' and q[1] == y and abs(q[0] - x) < 70 and q[0] != x]) else 0
            d.text(plabel(name), x - 60, y - 7 - PLH * (t + 1), 120, PLH, 'center', 'bottom', PFS)
        else:                                       # 큰 컴포넌트의 바깥 Port: 이름을 밖에 둔다
            d.text(plabel(name), x + 14, y + 4, 120, PLH, 'left', 'top', PFS)

    # ---- Layer 의존(점선 화살표, 층 상자 바깥)
    if spec["presentation"]:
        d.line([(total_w - 50, P_BOT), (total_w - 50, B_TOP + TAB)], DEP)
    bm = B_TOP + (B_BOT - B_TOP) // 2
    sl, _ = low_boxes.get("system", low_boxes["data"])
    _, dr = low_boxes["data"]
    d.line([(10, bm), (-20, bm), (-20, L_TOP + TAB + 40), (sl, L_TOP + TAB + 40)], DEP)
    if "system" in low_boxes:
        d.line([(total_w, bm), (max(total_w, dr) + 30, bm), (max(total_w, dr) + 30, L_TOP + TAB + 40),
                (dr, L_TOP + TAB + 40)], DEP)
    d.text(spec["title"], 0, (P_TOP if spec["presentation"] else B_TOP) - 36, total_w, align='center', size=15)
    if not strict and spec.get("iface_boxes", False):   # 인터페이스 정의(작성 안내 32·33쪽): 노드 안에서 제공하는 인터페이스
        ops = iface_ops(spec)
        order = [i for _, (i, kind, _) in spec["ext_top"].items() if kind == 'ball'] + [l[0] for l in spec["links"]]
        # 그림 아래에 줄지어 놓는다(한 줄이 그림 폭을 넘으면 다음 줄)
        right = max(total_w, low_boxes["data"][1])
        x, y, row_h = 10, L_BOT + 130, 0
        for i in order:
            lines = ['+ ' + o for o in ops.get(i, [])]
            w = max([int(len(i) * 8.5) + 30] + [int(len(t) * 6.6) + 24 for t in lines])
            h = 46 + 17 * max(len(lines), 1)
            if x + w > right and x > 10:
                x, y, row_h = 10, y + row_h + 24, 0
            body = '<br>'.join(html.escape(t) for t in lines)
            d.vertex('<i>«interface»</i><br><b>%s</b>' % i,
                     'swimlane;startSize=36;html=1;whiteSpace=nowrap;fillColor=#FFFFFF;swimlaneFillColor=#FFFFFF;'
                     + INK + 'fontFamily=Malgun Gothic;fontSize=12;fontStyle=0;', x, y, w, h)
            d.vertex(body, 'text;html=1;whiteSpace=nowrap;align=left;verticalAlign=top;spacingLeft=8;spacingTop=2;'
                     'fontFamily=Malgun Gothic;fontSize=12;', x, y + 36, w, h - 36)
            x += w + 24
            row_h = max(row_h, h)
    return d


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for key, spec in NODES.items():
        for strict in (False, True):
            kind = 'strict' if strict else 'simple'
            out = os.path.normpath(os.path.join(here, '..', 'draw_io', 'ch5_structure_%s_%s.drawio' % (key, kind)))
            with open(out, 'w', encoding='utf-8') as f:
                f.write(build(spec, strict).xml('structure_%s_%s' % (key, kind)))
            print('saved', out)
