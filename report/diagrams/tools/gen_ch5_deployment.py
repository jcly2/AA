"""5장 Deployment Model(그림 5-15)을 draw.io 파일로 만든다.

사용: python gen_ch5_deployment.py   → ../draw_io/ch5_deployment.drawio
노드 위치는 40 격자로 직접 정한다(자동 배치는 연결이 많아 읽기 어렵다).
연결선 라벨은 Comm. Path 번호와 Protocol·Multiplicity만 두고, 내용은 5장 본문의 Comm. Path 표에 적는다.
애플리케이션 노드에서 아래 줄(DB·브로커·저장소)로 가는 선은 선마다 자기 높이(lane)를 주어 라벨이 겹치지 않게 한다.
"""
import html
import os

FONT = 'fontFamily=Malgun Gothic;fontSize=12;'
FILL = 'fillColor=#F1F1F1;strokeColor=#181818;'
EDGE = ('strokeColor=#181818;strokeWidth=1;html=1;edgeStyle=orthogonalEdgeStyle;rounded=0;'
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


def app_node(cid, name, ee, arts, x, y, w):
    """애플리케이션 노드: 실행 환경 안에 아티팩트를 2열로 둔다."""
    rows = (len(arts) + 1) // 2
    ee_w, ee_h = w - 40, 60 + rows * 60
    node(cid, 'application server', name, x, y, w, ee_h + 80)
    node(cid + '_ee', 'executionEnvironment', ee, 20, 60, ee_w, ee_h, parent=cid)
    aw = (ee_w - 60) // 2
    for k, a in enumerate(arts):
        artifact('%s_a%d' % (cid, k), a, 20 + (k % 2) * (aw + 20), 60 + (k // 2) * 60, aw, cid + '_ee')


def store_node(cid, stereo, name, ee, db, x, y, w, art=None):
    node(cid, stereo, name, x, y, w, 200)
    node(cid + '_ee', 'executionEnvironment', ee, 20, 60, w - 40, 120, parent=cid)
    if art:  # 직접 정의해 배포하는 것(큐 정의)은 artifact로 그린다 (4장 그림 4-21과 같게)
        artifact(cid + '_art', art, 20, 60, w - 80, cid + '_ee')
    else:
        database(cid + '_db', db, 40, 50, w - 120, 60, cid + '_ee')


n_edge = [0]


def edge(src, dst, label, dashed=False, exit_=None, entry=None, pts=None, lpos=None, loff=None):
    n_edge[0] += 1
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
node('UAPP', 'external device', '이용자 단말 [*]\n{이용자 앱, 동시 접속 최대 10만}'.replace('\n', ' '), 0, 0, 320, 80,
     filled=True)
node('AAPP', 'external device', '관리자 단말 [1..1,300] {관리자 앱}', 360, 0, 320, 80, filled=True)
node('DEV', 'external device', '대여소 장치망 {운영기관 전용 사설망(유선 VPN·LTE 사설 APN), 2장 가정 9}', 1360, 0, 1120, 200)
for k, d in enumerate(['인식 리더기', '잠금 장치', '거치대 카메라', '키오스크']):
    node('DEV%d' % k, 'external device', '%s [50만..100만]' % d, 40 + k * 270, 80, 240, 80, parent='DEV', filled=True)
node('PG', 'external system', '결제 대행 시스템 [1]', 2560, 0, 320, 80, filled=True)
node('PUSH', 'external system', '앱 푸시 서버 [1]', 2560, 160, 320, 80, filled=True)

# ---- Load Balancer
node('LB', 'load balancer', 'Load Balancer [2] {Active 1, Standby(warm spare) 1, 가상 IP, TLS 종료}', 160, 160, 560, 140)
node('LB_ee', 'executionEnvironment', 'HAProxy(L7) · keepalived(VRRP, IPVS) / Linux', 20, 60, 520, 60, parent='LB')

# ---- 애플리케이션 노드
app_node('QR', '조회 노드 [3] {16 vCPU, 3대 모두 처리(N+1)}', 'JRE 17 · Tomcat 10(«HTTP») / Linux (조회 기능은 UC-01~05 범위 밖)',
         [],  # 조회 기능(UC-06·10·11·13·14)은 UC-01~05 범위 밖이라 아티팩트를 그리지 않는다
         0, 400, 520)
app_node('TX', '대여·반납 노드 [3] {16 vCPU, 3대 모두 처리(N+2)}', 'JRE 17 · Tomcat 10(«HTTP») · Netty(«TCP») / Linux',
         ['RentalFC', 'ReturnFC', 'ProcessRental', 'ProcessReturn', 'RecoverInterrupted', 'LockGW', 'KioskGW', 'InspectionQueueGW',
          'PushGW', 'TransactionDAC', 'EquipmentStatusDAC'],
         600, 400, 560)
app_node('AF', '후속 처리 노드 [6] {16 vCPU, 6대 모두 처리(N+1)}', 'JRE 17 / Linux',
         ['InspectionFC', 'InspectDamage', 'RecheckInspection', 'SettleFees', 'PayFee', 'CameraGW', 'KioskGW',
          'InspectionQueueGW', 'PaymentGW', 'PushGW', 'TransactionDAC', 'SettlementDAC', 'ReturnImageDAC', 'TransactionReplicaDAC'],
         1240, 400, 560)
app_node('MON', '장비 감시 노드 [3] {16 vCPU, 3대 모두 처리(N+1), 구간 lease}', 'JRE 17 / Linux',
         ['MonitorEquipment', 'StatusQueryGW', 'PushGW', 'EquipmentStatusDAC', 'TransactionDAC'],
         1880, 400, 560)

# ---- 저장소·브로커·감시 (아래 줄). 위 노드와의 사이에 lane 15개를 둔다
APP_BOTTOM = max(GEO[k][1] + GEO[k][3] for k in ('QR', 'TX', 'AF', 'MON'))
LANE_TOP = APP_BOTTOM + 40  # 애플리케이션 노드 바로 아래부터 lane 15개
Y = LANE_TOP + 14 * LANE_STEP + 40
DBMS = 'PostgreSQL 16 / Linux'
store_node('RP', 'database server', '조회용 복제본 서버 [2] {비동기 복제, 2대 모두 읽기}', DBMS, '거래 DB 복제본', 0, Y, 400)
store_node('TDB', 'database server', '거래 DB 서버 [3] {Primary 1, 동기 대기(warm spare) 2}', DBMS, '거래 DB', 480, Y, 400)
store_node('MQ', 'message server', '후속 작업 큐 브로커 [3] {큐마다 리더 1 + 복제 2, 3대 중 2대 기록}', 'AMQP 메시지 브로커(3중 복제 큐) / Linux',
           None, 960, Y, 400, art='InspectionQueue (main·requeue)')
store_node('SDB', 'database server', '정산 DB 서버 [3] {Primary 1, 동기 대기(warm spare) 2}', DBMS, '정산 DB', 1440, Y, 400)
store_node('IMG', 'storage server', '영상 저장소 [1식] {3중 복제, 약 130TB}', 'S3 호환 객체 저장소 / Linux',
           '반납 영상 (30일)', 1920, Y, 400)
store_node('EDB', 'database server', '장비 상태 DB 서버 [2] {Primary 1, 비동기 대기(warm spare) 1}', DBMS, '장비 상태 DB', 2400, Y, 480)
# DB 감시 노드: 상용 DB 고가용성 관리 소프트웨어만 두므로 아티팩트가 없다(Structure View 대상 아님)
node('DW', 'application server', 'DB 감시 노드 [3] {3대 모두 감시, 다수결}', 960, Y + 320, 400, 160)
node('DW_ee', 'executionEnvironment', 'DB 고가용성 관리 소프트웨어 (다수결 감시·자동 승격) / Linux',
     20, 60, 360, 80, parent='DW')

# ---- Comm. Path (번호는 본문 표와 같다)
edge('UAPP', 'LB', 'C1 «HTTPS» * → 1', exit_=('0.5', '1'), entry=('0.2', '0'))
edge('AAPP', 'LB', 'C2 «HTTPS» * → 1', exit_=('0.5', '1'), entry=('0.7', '0'))
edge('DEV0', 'LB', 'C3 «TCP» * → 1', exit_=('0.5', '0'), entry=('1', '0.4'))
edge('LB', 'QR', 'C4 «HTTP» 1 → 3', exit_=('0.2', '1'), entry=('0.5', '0'))
edge('LB', 'TX', 'C5 «HTTP»·«TCP» 1 → 3', exit_=('0.8', '1'), entry=('0.5', '0'))
# 위쪽(장치·외부 시스템)으로 가는 선: 선마다 자기 높이(lane)를 주고, 교차가 가장 적은 순서로 둔다(10곳, 모두 직각).
# 장치는 표의 대상 장치로 직접 잇는다(C6 → 잠금 장치·키오스크, C7 → 거치대 카메라·키오스크). C8은 4종 모두라 장치망으로.
# 결제 대행 시스템은 앱 푸시 서버 위에 있으므로 C9는 장치망과 앱 푸시 사이 통로로 올라가 왼쪽으로 들어간다.
UP_TOP, UP_STEP = 232, 20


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
    ('TX', 'MQ', 'C11a «AMQP» 3 → 3', '0.8', '0.2'),
    ('AF', 'MQ', 'C11a «AMQP» 6 → 3', '0.1', '0.8', -0.7, (-72, 0)),   # 라벨을 노드 쪽 세로선 왼쪽으로(C13·C11b와 겹치지 않게)
    ('TX', 'TDB', 'C12 «SQL·JDBC» 3 → 1', '0.2', '0.5'),
    ('AF', 'TDB', 'C12 «SQL·JDBC» 6 → 1', '0.3', '0.8'),
    ('MON', 'TDB', 'C12 «SQL·JDBC» 3 → 1', '0.1', '0.75'),
    ('TX', 'SDB', 'C13 «SQL·JDBC» 3 → 1', '0.6', '0.2'),
    ('AF', 'SDB', 'C13 «SQL·JDBC» 6 → 1', '0.5', '0.5'),
    ('QR', 'SDB', 'C13 «SQL·JDBC» 3 → 1', '0.9', '0.1'),
    ('TX', 'EDB', 'C14 «SQL·JDBC» 3 → 1', '0.4', '0.1'),
    ('AF', 'EDB', 'C14 «SQL·JDBC» 6 → 1', '0.9', '0.3'),
    ('MON', 'EDB', 'C14 «SQL·JDBC» 3 → 1', '0.8', '0.6'),
    ('QR', 'EDB', 'C14 «SQL·JDBC» 3 → 1', '0.7', '0.9'),
    ('QR', 'RP', 'C15 «SQL·JDBC» 3 → 2', '0.3', '0.5'),
    ('AF', 'RP', 'C15 «SQL·JDBC» 6 → 2', '0.2', '0.8'),
    ('AF', 'IMG', 'C16 «HTTPS·S3 API» 6 → 1', '0.7', '0.5'),
], top=LANE_TOP)
# C11b: 브로커가 후속 처리 노드의 구독 연결로 작업을 보낸다(4장 그림 4-21, 그림 5-8과 같은 방향). 브로커 위에서 곧게 올라간다
C11B_X = 1324
edge('MQ', 'AF', 'C11b «AMQP» 3 → 6', exit_=('%.4f' % ((C11B_X - GEO['MQ'][0]) / GEO['MQ'][2]), '0'),
     entry=('%.4f' % ((C11B_X - GEO['AF'][0]) / GEO['AF'][2]), '1'), lpos=-0.9, loff=(66, 0))
# C17: 두 DB 서버 사이가 좁아 라벨이 선을 가리므로 아래로 돌려 라벨을 선 위에 둔다
edge('TDB', 'RP', 'C17 «DB 복제» 1 → 2', dashed=True, exit_=('0.1', '1'), entry=('0.9', '1'),
     pts=[(520, Y + 250), (360, Y + 250)])
edge('DW', 'TDB', 'C18 «TCP» 3 → 3', dashed=True, exit_=('0', '0.5'), entry=('0.5', '1'))
edge('DW', 'SDB', 'C18 «TCP» 3 → 3', dashed=True, exit_=('1', '0.5'), entry=('0.5', '1'))
edge('DW', 'EDB', 'C18 «TCP» 3 → 2', dashed=True, exit_=('1', '0.8'), entry=('0.5', '1'))

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'draw_io', 'ch5_deployment.drawio')
    xml = ('<mxfile host="gen_ch5_deployment"><diagram name="ch5_deployment" id="d1"><mxGraphModel dx="1200" dy="800" '
           'grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" '
           'math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel>'
           '</diagram></mxfile>\n' % ''.join(cells))
    with open(out, 'w', encoding='utf-8') as f:
        f.write(xml)
    print('saved', os.path.normpath(out), len(cells))
