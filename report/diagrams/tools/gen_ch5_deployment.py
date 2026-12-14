"""5장 Deployment Model(그림 5-17)을 draw.io 파일로 만든다.

사용: python gen_ch5_deployment.py   → ../draw_io/ch5_deployment.drawio
노드 위치는 40 격자로 직접 정한다(자동 배치는 연결이 많아 읽기 어렵다).
연결선 라벨은 Comm. Path 번호와 Protocol·Multiplicity만 두고, 내용은 5장 본문의 Comm. Path 표에 적는다.
애플리케이션 노드에서 아래 줄(DB·브로커·저장소)로 가는 선은 선마다 자기 높이(lane)를 주어 라벨이 겹치지 않게 한다.
"""
import html
import re
import os

FONT = 'fontFamily=Malgun Gothic;fontSize=12;'
FILL = 'fillColor=#F1F1F1;strokeColor=#181818;'
EDGE = ('strokeColor=#181818;strokeWidth=1;html=1;edgeStyle=orthogonalEdgeStyle;rounded=0;jumpStyle=arc;jumpSize=6;'
        'endArrow=open;endFill=0;labelBackgroundColor=#FFFFFF;' + FONT)
CUBE = ('shape=cube;size=10;flipH=1;boundedLbl=1;html=1;whiteSpace=wrap;container=1;collapsible=0;'
        'recursiveResize=0;strokeColor=#181818;' + FONT)

cells = []
GEO = {}  # 맨 위 수준 노드의 (x, y, w, h). lane 선의 꺾이는 점 계산에 쓴다


def esc(s):
    return html.escape(s, quote=True)


def vertex(cid, value, style, x, y, w, h, parent='1'):
    cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="%s"><mxGeometry x="%d" y="%d" '
                 'width="%d" height="%d" as="geometry"/></mxCell>' % (cid, esc(value), esc(style), parent, x, y, w, h))


def node(cid, stereo, name, x, y, w, h, parent='1', filled=False):
    if parent == '1':
        GEO[cid] = (x, y, w, h)
    val = '<i>«%s»</i><br>%s' % (esc(stereo), esc(name))
    st = CUBE + ('fillColor=#F1F1F1;' if filled else
                 'fillColor=none;verticalAlign=top;align=left;spacingLeft=6;spacingTop=4;fontStyle=1;')
    cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="%s"><mxGeometry x="%d" y="%d" '
                 'width="%d" height="%d" as="geometry"/></mxCell>' % (cid, esc(val), esc(st), parent, x, y, w, h))


def artifact(cid, name, x, y, w, parent):
    vertex(cid, '<i>«artifact»</i><br>' + esc(name), 'html=1;whiteSpace=wrap;rounded=1;arcSize=6;absoluteArcSize=1;'
           + FILL + FONT, x, y, w, 40, parent)
    vertex(cid + '_i', '', 'shape=note;size=5;html=1;' + FILL, w - 18, 5, 12, 14, cid)


def database(cid, name, x, y, w, h, parent):
    vertex(cid, esc(name), 'shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=8;html=1;whiteSpace=wrap;'
           + FILL + FONT, x, y, w, h, parent)


OS = 'RHEL 9'
EE_H, EE_GAP, TOP = 50, 26, 56  # 실행 환경 상자 높이, 층 사이 간격, 노드 이름 아래 시작 y


def stack_h(layers, top_h=EE_H):
    return TOP + top_h + (len(layers) - 1) * (EE_H + EE_GAP) + 16


def stack(cid, layers, w, top_h=EE_H, inner=None, heights=None):
    """노드 안에 실행 환경을 층마다 따로 그리고, 위 층 → 아래 층을 점선 의존 화살표로 잇는다(교수님 예시와 같게).
    layers: 위에서 아래로 층 목록, 층마다 상자 이름 목록. inner(ee_id, ew, eh): 맨 위 층 첫 상자 안에 그릴 것."""
    y, prev, ew_all = TOP, None, w - 40
    for li, row in enumerate(layers):
        h = heights[li] if heights else (top_h if li == 0 else EE_H)
        # 맨 위 층에 상자가 둘이면 아티팩트를 담는 첫 상자를 넓게(70%) 한다. 층마다 높이를 주면(상자마다 아티팩트) 반씩 나눈다
        fr = [1.0] if len(row) == 1 else ([0.7, 0.3] if li == 0 and inner and not heights else [0.5, 0.5])
        avail, bx = ew_all - 20 * (len(row) - 1), 20
        ids = []
        for k, name in enumerate(row):
            bw = int(avail * fr[k])
            eid = '%s_ee%d_%d' % (cid, li, k)
            node(eid, ee_stereo(name), name, bx, y, bw, h, parent=cid)
            ids.append(eid)
            if inner and heights:
                inner(eid, bw, h, li, k)
            elif li == 0 and k == 0 and inner:
                inner(eid, bw, h)
            bx += bw + 20
        if prev:
            deps.extend((pid, ids[0], '%.3f' % ((j + 0.5) / len(prev))) for j, pid in enumerate(prev))
        prev, y = ids, y + h + EE_GAP


EE_STEREO = [('RHEL', 'OS'), ('Tomcat', 'web server'), ('Netty', 'TCP server'), ('JRE', 'Java runtime'),
             ('HAProxy', 'proxy server'), ('keepalived', 'failover daemon'), ('PostgreSQL', 'database system'),
             ('AMQP', 'message broker'), ('Ceph', 'object storage'), ('DB 고가용성', 'DB HA manager'),
             ('이용자 앱', 'mobile app'), ('관리자', 'web browser')]


def ee_stereo(name):
    """실행 환경 종류별 stereotype(작성 안내 54쪽). 모두 «executionEnvironment»의 하위 종류다."""
    return next(st for key, st in EE_STEREO if key in name)


deps = []  # 실행 환경 사이 의존(점선 화살표). 연결선을 다 그린 뒤 그린다


def app_node(cid, name, layers, x, y, w, arts):
    """맨 위 층 첫 실행 환경 안에 노드가 맡는 기능(Structure View business logic 컴포넌트)마다 «artifact»를
    2열로 둔다(작성 안내 52·54쪽). 5장 Deployment Specification의 Deployed BL Components와 같다."""
    if isinstance(arts, dict):  # 실행 환경마다 그 환경에서 도는 컴포넌트를 1열로 둔다
        heights = [max([48 + len(arts.get((li, k), [])) * 48 + 2 if arts.get((li, k)) else EE_H
                        for k in range(len(row))]) for li, row in enumerate(layers)]

        def inner_box(eid, ew, eh, li, k):
            for i, a in enumerate(arts.get((li, k), [])):
                artifact('%s_art%d_%d_%d' % (cid, li, k, i), a, 20, 48 + i * 48, ew - 40, eid)
        h = TOP + sum(heights) + (len(layers) - 1) * EE_GAP + 16
        node(cid, 'application server', name, x, y, w, h)
        stack(cid, layers, w, inner=inner_box, heights=heights)
        return
    rows = (len(arts) + 1) // 2
    top_h = 48 + rows * 48 + 2

    def inner(eid, ew, eh):
        aw = (ew - 60) // 2
        for i, a in enumerate(arts):
            artifact('%s_art%d' % (cid, i), a, 20 + (i % 2) * (aw + 20), 48 + (i // 2) * 48, aw, eid)
    node(cid, 'application server', name, x, y, w, stack_h(layers, top_h))
    stack(cid, layers, w, top_h=top_h, inner=inner)


def store_node(cid, stereo, name, ee, db, x, y, w, art=None):
    def inner(eid, ew, eh):
        if art:  # 직접 정의해 배포하는 것(큐 정의)은 artifact로 그린다 (4장 그림 4-21과 같게)
            artifact(cid + '_art', art, 20, 48, ew - 40, eid)
        else:
            database(cid + '_db', db, 40, 48, ew - 80, 40, eid)
    layers = [[ee], [OS]]
    node(cid, stereo, name, x, y, w, stack_h(layers, 100))
    stack(cid, layers, w, top_h=100, inner=inner)


n_edge = [0]


def end_off(pt, is_src):
    """끝 multiplicity 라벨의 위치: 노드 면에서 선을 따라 조금 떨어진 곳, 선 오른쪽(세로) 또는 위(가로)."""
    if pt is None:
        return (10, 14 if is_src else -14)
    x, y = pt
    if y == '1':
        return (10, 14)
    if y == '0':
        return (10, -14)
    return (-14 if x == '0' else 14, -10)


def edge(src, dst, label, dashed=False, exit_=None, entry=None, pts=None, lpos=None, loff=None):
    # 라벨 "C12 «SQL·JDBC» 3 → 1 {원본}" → 가운데 "C12 «SQL·JDBC» {원본}", 양끝 "3", "1" (작성 안내 56쪽)
    m = re.match(r'^(.*?) (\S+) → (\S+)(.*)$', label)
    ends = None
    if m:
        label, ends = (m.group(1) + m.group(4)).strip(), (m.group(2), m.group(3))
    n_edge[0] += 1
    eid = 'c%d' % n_edge[0]
    st = EDGE + ('dashed=1;' if dashed else '')
    if exit_:
        st += 'exitX=%s;exitY=%s;exitDx=0;exitDy=0;' % exit_
    if entry:
        st += 'entryX=%s;entryY=%s;entryDx=0;entryDy=0;' % entry
    cells.append('<mxCell id="c%d" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s">'
                 '<mxGeometry %srelative="1" as="geometry">%s%s</mxGeometry></mxCell>'
                 % (n_edge[0], esc(label), esc(st), src, dst, ('x="%s" ' % lpos) if lpos is not None else '',
                    '<Array as="points">%s</Array>' % ''.join('<mxPoint x="%d" y="%d"/>' % q for q in pts)
                    if pts else '',
                    '<mxPoint x="%d" y="%d" as="offset"/>' % loff if loff else ''))
    if ends:
        for k, (txt, gx, pt) in enumerate(((ends[0], -1, exit_), (ends[1], 1, entry))):
            ox, oy = end_off(pt, k == 0)
            cells.append('<mxCell id="%s_m%d" value="%s" style="edgeLabel;html=1;align=center;verticalAlign=middle;'
                         'labelBackgroundColor=#FFFFFF;%s" vertex="1" connectable="0" parent="%s">'
                         '<mxGeometry x="%d" relative="1" as="geometry"><mxPoint x="%d" y="%d" as="offset"/>'
                         '</mxGeometry></mxCell>' % (eid, k, esc(txt), FONT, eid, gx, ox, oy))


LANE_STEP = 24  # lane 사이 간격


def lane_edges(specs, top, step=LANE_STEP):
    """아래쪽(exitY=1)에서 위쪽(entryY=0)으로 가는 선들에 lane 높이를 하나씩 준다.
    가로로 짧은 선을 위쪽 lane에 둬 교차를 줄인다."""
    rows = []
    for src, dst, label, ex, en, *lp in specs:
        sx = GEO[src][0] + float(ex) * GEO[src][2]
        tx = GEO[dst][0] + float(en) * GEO[dst][2]
        rows.append((abs(sx - tx), sx, tx, src, dst, label, ex, en, lp[0] if lp else None, lp[1] if len(lp) > 1 else None))
    rows.sort(key=lambda r: r[0])
    for k, (_, sx, tx, src, dst, label, ex, en, lpos, loff) in enumerate(rows):
        y = top + k * step
        edge(src, dst, label, exit_=(ex, '1'), entry=(en, '0'), pts=[(sx, y), (tx, y)], lpos=lpos, loff=loff)


# ---- 외부 장치·시스템
# 단말: 교수님 예시(관리자 PC 안의 HTML5 Browser)처럼 C1·C2의 Client 쪽 실행 환경을 둔다
node('UAPP', 'external device', '이용자 단말 [*] {동시 접속 최대 10만}', 0, 0, 320, 130)
node('UAPP_ee', 'mobile app', '이용자 앱 (Android·iOS)', 20, 56, 280, 50, parent='UAPP')
node('AAPP', 'external device', '관리자 단말 [1..1,300] {관제·정비·상담}', 360, 0, 320, 130)
node('AAPP_ee', 'web browser', '관리자 웹 앱 (PC·모바일 브라우저)', 20, 56, 280, 50, parent='AAPP')
node('DEV', 'external device', '대여소 장치망 {운영기관 전용 사설망(유선 VPN·LTE 사설 APN), 2장 가정 9}', 1360, 0, 1120, 200)
for k, d in enumerate(['인식 리더기', '잠금 장치', '거치대 카메라', '키오스크']):
    node('DEV%d' % k, 'external device', '%s [50만..100만]' % d, 40 + k * 270, 80, 240, 80, parent='DEV', filled=True)
node('PG', 'external system', '결제 대행 시스템 [1]', 2560, 0, 320, 80, filled=True)
node('PUSH', 'external system', '앱 푸시 서버 [1]', 2560, 160, 320, 80, filled=True)

# ---- Load Balancer
LB_L = [['HAProxy (L7, TLS 종료)', 'keepalived (VRRP, IPVS)'], [OS]]
node('LB', 'load balancer', 'Load Balancer [2] {Active 1, Standby(warm spare) 1, 가상 IP, QA-02}', 160, 200, 560, stack_h(LB_L))
stack('LB', LB_L, 560)

# ---- 애플리케이션 노드
app_node('QR', '조회 노드 [3] {16 vCPU, 3대 모두 처리(N+1), QA-01}', [['Tomcat 10 («HTTP»)'], ['JRE 17'], [OS]], 0, 500, 520,
         ['QueryStation'])
app_node('TX', '대여·반납 노드 [3] {16 vCPU, 3대 모두 처리(N+2), QA-01·02}',
         [['Tomcat 10 («HTTP»)', 'Netty («TCP»)'], ['JRE 17'], [OS]], 600, 500, 600,
         # HTTP 요청(대여·예약)은 Tomcat, 리더기 TCP 통보(반납)는 Netty, 2초 주기 정리는 JRE 위 스케줄러에서 돈다
         {(0, 0): ['ProcessRental', 'ProcessReservation'], (0, 1): ['ProcessReturn'], (1, 0): ['RecoverInterrupted']})
app_node('AF', '후속 처리 노드 [6] {16 vCPU, 6대 모두 처리(N+1), QA-01·03·05}', [['JRE 17'], [OS]], 1240, 500, 560,
         ['InspectDamage', 'RecheckInspection', 'SettleFees', 'PayFee'])
app_node('MON', '장비 감시 노드 [3] {16 vCPU, 3대 모두 처리(N+1), 구간 lease, QA-04}', [['JRE 17'], [OS]], 1880, 500, 560, ['MonitorEquipment'])

# ---- 저장소·브로커·감시 (아래 줄). 위 노드와의 사이에 lane 15개를 둔다
APP_BOTTOM = max(GEO[k][1] + GEO[k][3] for k in ('QR', 'TX', 'AF', 'MON'))
LANE_TOP = APP_BOTTOM + 40  # 애플리케이션 노드 바로 아래부터 lane 15개
Y = LANE_TOP + 14 * LANE_STEP + 40
DBMS = 'PostgreSQL 16'
store_node('RP', 'database server', '조회용 복제본 서버 [2] {비동기 복제, 2대 모두 읽기, QA-01·11}', DBMS, '거래 DB 복제본', 0, Y, 400)
store_node('TDB', 'database server', '거래 DB 서버 [3] {Primary 1, 동기 대기(warm spare) 2, QA-02}', DBMS, '거래 DB', 480, Y, 400)
store_node('MQ', 'message server', '후속 작업 큐 브로커 [3] {리더 1 + 복제 2, 2대 기록, QA-05}', 'AMQP 메시지 브로커 (3중 복제 큐)',
           None, 960, Y, 400, art='InspectionQueue (main·requeue)')
store_node('SDB', 'database server', '정산 DB 서버 [3] {Primary 1, 동기 대기(warm spare) 2, QA-02·03}', DBMS, '정산 DB', 1440, Y, 400)
store_node('IMG', 'storage server', '영상 저장소 [1식] {3중 복제, 약 130TB, QA-05}', 'Ceph RGW (S3 API, 3중 복제 풀)',
           '반납 영상 (30일)', 1920, Y, 400)
store_node('EDB', 'database server', '장비 상태 DB 서버 [2] {Primary 1, 비동기 대기(warm spare) 1, QA-02·04}', DBMS, '장비 상태 DB', 2400, Y, 480)
# DB 감시 노드: 상용 DB 고가용성 관리 소프트웨어만 두므로 아티팩트가 없다(Structure View 대상 아님)
DW_L = [['DB 고가용성 관리 SW (다수결 감시·자동 승격)'], [OS]]
DW_Y = Y + GEO['TDB'][3] + 120
node('DW', 'application server', 'DB 감시 노드 [3] {3대 모두 감시, 다수결, QA-02}', 960, DW_Y, 400, stack_h(DW_L))
stack('DW', DW_L, 400)

# ---- Comm. Path (번호는 본문 표와 같다)
edge('UAPP', 'LB', 'C1 «HTTPS» * → 1', exit_=('0.5', '1'), entry=('0.2', '0'))
edge('AAPP', 'LB', 'C2 «HTTPS» * → 1', exit_=('0.5', '1'), entry=('0.7', '0'))
edge('DEV0', 'LB', 'C3 «TCP» * → 1', exit_=('0.5', '0'), entry=('1', '0.4'))
edge('LB', 'QR', 'C4 «HTTP» 1 → 3 {health check}', exit_=('0.2', '1'), entry=('0.5', '0'))
edge('LB', 'TX', 'C5 «HTTP»·«TCP» 1 → 3 {health check}', exit_=('0.8', '1'), entry=('0.5', '0'))
# 위쪽(장치·외부 시스템)으로 가는 선: 선마다 자기 높이(lane)를 주고, 교차가 가장 적은 순서로 둔다(10곳, 모두 직각).
# 장치는 표의 대상 장치로 직접 잇는다(C6 → 잠금 장치·키오스크, C7 → 거치대 카메라·키오스크). C8은 4종 모두라 장치망으로.
# 결제 대행 시스템은 앱 푸시 서버 위에 있으므로 C9는 장치망과 앱 푸시 사이 통로로 올라가 왼쪽으로 들어간다.
UP_TOP, UP_STEP = 300, 22


def up_edge(k, src, sx, dst, tx, ty, label, entry):
    """src 위쪽 sx에서 나가 lane k 높이로 가로지른 뒤 (tx, ty)에서 dst로 들어간다."""
    y = UP_TOP + k * UP_STEP
    x0 = GEO[src][0]
    pts = [(sx, y), (tx, y)] + ([(tx, ty)] if entry[0] == '0' else [])
    edge(src, dst, label, exit_=('%.4f' % ((sx - x0) / GEO[src][2]), '0'), entry=entry, pts=pts)


DEVX = [GEO['DEV'][0] + 40 + k * 270 for k in range(4)]   # 장치 상자 왼쪽 x (폭 240)
up_edge(0, 'TX', 1000, 'DEV1', DEVX[1] + 120, 0, 'C6 «TCP» 3 → *', ('0.5', '1'))
up_edge(0, 'TX', 1000, 'DEV3', DEVX[3] + 80, 0, '', ('0.3333', '1'))            # 같은 C6의 갈래
up_edge(1, 'AF', 1500, 'DEV2', DEVX[2] + 120, 0, 'C7 «TCP» 6 → *', ('0.5', '1'))
up_edge(1, 'AF', 1500, 'DEV3', DEVX[3] + 160, 0, '', ('0.6667', '1'))           # 같은 C7의 갈래
up_edge(2, 'MON', 2100, 'DEV', 2195, 0, 'C8 «TCP» 3 → *', ('%.4f' % ((2195 - GEO['DEV'][0]) / GEO['DEV'][2]), '1'))
up_edge(3, 'TX', 1100, 'PG', 2500, 25, 'C9 «HTTPS» 3 → 1', ('0', '0.3125'))
up_edge(4, 'AF', 1700, 'PG', 2530, 55, 'C9 «HTTPS» 6 → 1', ('0', '0.6875'))
up_edge(5, 'TX', 1140, 'PUSH', 2620, 0, 'C10 «HTTPS» 3 → 1', ('0.1875', '1'))
up_edge(6, 'AF', 1760, 'PUSH', 2720, 0, 'C10 «HTTPS» 6 → 1', ('0.5', '1'))
up_edge(7, 'MON', 2400, 'PUSH', 2820, 0, 'C10 «HTTPS» 3 → 1', ('0.8125', '1'))
lane_edges([
    ('TX', 'MQ', 'C11a «AMQP» 3 → 3 {큐 리더}', '0.8', '0.2'),
    ('AF', 'MQ', 'C11a «AMQP» 6 → 3 {큐 리더}', '0.1', '0.8', -0.4, (-90, 0)),   # 라벨을 노드 쪽 세로선 왼쪽으로(C13·C11b와 겹치지 않게)
    ('TX', 'TDB', 'C12 «SQL·JDBC» 3 → 1 {원본}', '0.2', '0.5'),
    ('AF', 'TDB', 'C12 «SQL·JDBC» 6 → 1 {원본}', '0.3', '0.8'),
    ('MON', 'TDB', 'C12 «SQL·JDBC» 3 → 1 {원본}', '0.1', '0.75'),
    ('TX', 'SDB', 'C13 «SQL·JDBC» 3 → 1 {원본}', '0.6', '0.2'),
    ('AF', 'SDB', 'C13 «SQL·JDBC» 6 → 1 {원본}', '0.5', '0.5'),
    ('QR', 'SDB', 'C13 «SQL·JDBC» 3 → 1 {원본}', '0.9', '0.1'),
    ('TX', 'EDB', 'C14 «SQL·JDBC» 3 → 1 {원본}', '0.4', '0.1'),
    ('AF', 'EDB', 'C14 «SQL·JDBC» 6 → 1 {원본}', '0.9', '0.3'),
    ('MON', 'EDB', 'C14 «SQL·JDBC» 3 → 1 {원본}', '0.8', '0.6'),
    ('QR', 'EDB', 'C14 «SQL·JDBC» 3 → 1 {원본}', '0.7', '0.9'),
    ('QR', 'RP', 'C15 «SQL·JDBC» 3 → 2 {번갈아}', '0.3', '0.5'),
    ('AF', 'RP', 'C15 «SQL·JDBC» 6 → 2 {번갈아}', '0.2', '0.8'),
    ('AF', 'IMG', 'C16 «HTTPS·S3 API» 6 → 1', '0.7', '0.5'),
], top=LANE_TOP)
# C11b: 후속 처리 노드가 브로커에 맺는 구독 연결(Client → Server, 작성안내 Comm. Path 방향). 작업은 이 연결로 브로커가 보낸다. 곧게 내려간다
C11B_X = 1324
edge('AF', 'MQ', 'C11b «AMQP» 6 → 3 {구독, 큐 리더}', exit_=('%.4f' % ((C11B_X - GEO['AF'][0]) / GEO['AF'][2]), '1'),
     entry=('%.4f' % ((C11B_X - GEO['MQ'][0]) / GEO['MQ'][2]), '0'), lpos=-0.25, loff=(86, 0))
# C17: 두 DB 서버 사이가 좁아 라벨이 선을 가리므로 아래로 돌려 라벨을 선 위에 둔다
# C17: 복제본이 원본에 연결해 커밋 로그를 받아 간다(Client = 복제본)
edge('RP', 'TDB', 'C17 «DB 복제» 2 → 1', dashed=True, exit_=('0.9', '1'), entry=('0.1', '1'),
     pts=[(360, Y + GEO['TDB'][3] + 50), (520, Y + GEO['TDB'][3] + 50)])
edge('DW', 'TDB', 'C18 «SQL» 3 → 3', dashed=True, exit_=('0', '0.5'), entry=('0.5', '1'))
edge('DW', 'SDB', 'C18 «SQL» 3 → 3', dashed=True, exit_=('1', '0.5'), entry=('0.5', '1'))
edge('DW', 'EDB', 'C18 «SQL» 3 → 2', dashed=True, exit_=('1', '0.8'), entry=('0.5', '1'))

# 실행 환경 사이 의존: 위 층(플랫폼 SW) → 아래 층(그것이 기대는 런타임·OS)
for a_, b_, ex in deps:
    edge(a_, b_, '', dashed=True, exit_=('0.5', '1'), entry=(ex, '0'))

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'draw_io', 'ch5_deployment.drawio')
    xml = ('<mxfile host="gen_ch5_deployment"><diagram name="ch5_deployment" id="d1"><mxGraphModel dx="1200" dy="800" '
           'grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" '
           'math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel>'
           '</diagram></mxfile>\n' % ''.join(cells))
    with open(out, 'w', encoding='utf-8') as f:
        f.write(xml)
    print('saved', os.path.normpath(out), len(cells))
