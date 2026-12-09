"""PlantUML 컴포넌트 다이어그램(UML Component Type)을 편집 가능한 draw.io 파일로 바꾼다.

사용:
  python puml2drawio.py <원본.puml> <출력.drawio> [--jar plantuml.jar] [--java java]
  - PlantUML로 SVG를 렌더해(-tsvg) 배치 좌표를 읽고, puml 원본으로 요소 종류와 포함 관계를 정한다.
  - 지원 요소: package, component(«stereotype», 중괄호 안 portin/portout/port),
    () 인터페이스, 연결(-(0- / -0)- assembly, --( / )-- 요구, - / -- 제공·연결, ..> 의존, --> 화살표,
    [hidden] 연결은 무시).
  - 결과:
    · 패키지 = draw.io folder 도형(안의 요소는 자식이라 함께 움직인다)
    · 컴포넌트 = 사각형 + 오른쪽 위 컴포넌트 아이콘(module), Port를 가진 컴포넌트는 Port를 자식으로 둔다
    · 인터페이스 = ball(원), 요구 쪽 선 끝 = socket(halfCircle 화살표)
    · assembly(A -(0- B) = B에서 ball까지 실선 + A에서 ball까지 socket 선, 인터페이스 이름은 ball에 붙인다
    · 선은 PlantUML이 그린 경로의 꺾이는 점을 waypoint로 옮긴다(draw.io에서 끌어 고칠 수 있다)
"""
import argparse
import html
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

FONT = 'fontFamily=Malgun Gothic;fontSize=12;'
FILL = 'fillColor=#F1F1F1;strokeColor=#181818;'
EDGE = 'strokeColor=#181818;strokeWidth=1;endArrow=none;startArrow=none;edgeStyle=none;rounded=0;html=1;' + FONT

DEFAULT_JAR = os.path.join(os.path.expanduser('~'), '.vscode', 'extensions',
                           'jebbs.plantuml-2.18.1', 'plantuml.jar')


def esc(s):
    return html.escape(s, quote=True)


def label_html(text):
    return '<br>'.join(esc(t) for t in text.split('\\n'))


# ---------- puml 원본 해석 ----------

PKG_RE = re.compile(r'^\s*package\s+"([^"]+)"(?:\s+as\s+(\w+))?[^{]*\{\s*$')
CMP_RE = re.compile(r'^\s*component\s+(?:"([^"]+)"|\[([^\]]+)\]|(\w+))(?:\s+as\s+(\w+))?\s*(?:<<([^>]+)>>)?\s*(\{)?\s*$')
PORT_RE = re.compile(r'^\s*(portin|portout|port)\s+(?:"([^"]+)"|(\w+))(?:\s+as\s+(\w+))?\s*$')
IF_RE = re.compile(r'^\s*\(\)\s+"([^"]+)"\s+as\s+(\w+)\s*$')
LINK_RE = re.compile(r'^\s*(\w+)\s+([-.()0<>\[\]a-z#]+)\s+(\w+)\s*(?::\s*(.+?))?\s*$')


def parse_puml(src):
    elems = {}      # id -> dict(kind, label, parent, stereo, port_dir)
    order = []
    links = []
    stack = []      # (id or None, is_component)
    anon = 0
    for raw in src.splitlines():
        line = raw.split("'", 1)[0] if raw.strip().startswith("'") else raw
        s = line.strip()
        if not s or s.startswith('@') or s.startswith('skinparam') or s.endswith('direction'):
            continue
        parent = next((p for p in reversed(stack) if p), None)
        m = PKG_RE.match(line)
        if m:
            pid = m.group(2) or 'pkg%d' % anon
            anon += 1
            elems[pid] = dict(kind='package', label=m.group(1), parent=parent)
            order.append(pid)
            stack.append(pid)
            continue
        m = CMP_RE.match(line)
        if m:
            label = m.group(1) or m.group(2) or m.group(3)
            cid = m.group(4) or m.group(3) or label
            elems[cid] = dict(kind='component', label=label, parent=parent, stereo=m.group(5))
            order.append(cid)
            if m.group(6):
                stack.append(cid)
            continue
        m = PORT_RE.match(line)
        if m:
            label = m.group(2) or m.group(3)
            pid = m.group(4) or m.group(3) or label
            elems[pid] = dict(kind='port', label=label, parent=parent, port_dir=m.group(1))
            order.append(pid)
            continue
        m = IF_RE.match(line)
        if m:
            elems[m.group(2)] = dict(kind='interface', label=m.group(1), parent=parent)
            order.append(m.group(2))
            continue
        if s == '}':
            if stack:
                stack.pop()
            continue
        m = LINK_RE.match(line)
        if m and ('-' in m.group(2) or '.' in m.group(2)):
            a, op, b, lab = m.groups()
            if 'hidden' in op:
                continue
            links.append(dict(a=a, op=op, b=b, label=lab))
    return elems, order, links


def classify(op):
    """연결 종류: ('assembly', provider_is_b) / ('require', requirer) / ('plain'|'dep'|'arrow', None)"""
    if '(0' in op:
        return 'assembly', True     # A 요구, B 제공
    if '0)' in op:
        return 'assembly', False    # A 제공, B 요구
    if op.endswith('('):
        return 'require', 'a'
    if op.startswith(')'):
        return 'require', 'b'
    if '.' in op:
        return 'dep', None
    if '>' in op:
        return 'arrow', None
    return 'plain', None


# ---------- SVG 좌표 읽기 ----------

NUM = r'-?\d+(?:\.\d+)?'


def bbox_of_numbers(d):
    nums = [float(v) for v in re.findall(NUM, d)]
    # path d의 A(호) 명령에는 반지름·플래그가 섞이므로 M/L 좌표만 쓴다
    pts = re.findall(r'[ML]\s*(' + NUM + r'),(' + NUM + r')', d)
    if pts:
        xs = [float(x) for x, _ in pts]
        ys = [float(y) for _, y in pts]
    else:
        xs, ys = nums[0::2], nums[1::2]
    return min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)


def first_rect(seg):
    # 속성 순서는 PlantUML 버전마다 다르다(height·width·x·y 또는 x·y·width·height)
    m = re.search(r'<rect\b([^>]*)>', seg)
    if not m:
        return None
    attrs = dict(re.findall(r'(\w+)="(' + NUM + r')"', m.group(1)))
    if not all(k in attrs for k in ('x', 'y', 'width', 'height')):
        return None
    return tuple(float(attrs[k]) for k in ('x', 'y', 'width', 'height'))


def path_points(d):
    """PlantUML 선 경로 → [시작점, 꺾이는 점..., 끝점]"""
    toks = re.findall(r'[MC]|' + NUM, d)
    pts, i, cmd = [], 0, None
    raw = []
    while i < len(toks):
        t = toks[i]
        if t in ('M', 'C'):
            cmd = t
            i += 1
            continue
        x, y = float(toks[i]), float(toks[i + 1])
        raw.append((cmd, (x, y)))
        i += 2
    if not raw:
        return []
    pts.append(raw[0][1])
    cs = [p for c, p in raw[1:]]
    for k in range(0, len(cs) - 2, 3):
        c2, end = cs[k + 1], cs[k + 2]
        if k + 3 < len(cs) and abs(c2[0] - end[0]) < 0.01 and abs(c2[1] - end[1]) < 0.01:
            pts.append(end)
    pts.append(cs[-1] if cs else raw[0][1])
    return pts


def split_link_id(lid, ids):
    """link_<A>_<B>의 A_B를 알려진 요소 id로 나눈다(id에 _가 있어도 된다)."""
    for a in sorted(ids, key=len, reverse=True):
        if lid.startswith(a + '_') and lid[len(a) + 1:] in ids:
            return a, lid[len(a) + 1:]
    return None


def parse_svg(svg, ids):
    """요소·선은 <g id="cluster_X"> / <g id="elem_X"> / <g id="link_A_B">로 찾는다.
    (뒤집은 연결 `I )- A`에는 <!--link--> 주석이 없으므로 주석에 기대지 않는다)"""
    geo = {}       # id -> (x, y, w, h) 또는 ('ball', cx, cy)
    link_geo = {}  # (a, b) -> [ {points, balls:[(cx,cy)]} ... ]  (SVG id 순서의 a, b)
    for kind, name, seg_main in re.findall(r'<g id="(cluster|elem|link)_(\w+)">(.*?)</g>', svg, re.S):
        if kind == 'cluster':
            pm = re.search(r'<path[^>]*? d="([^"]+)"', seg_main)
            if pm and not re.search(r'<rect', seg_main.split(pm.group(0))[0]):
                geo[name] = bbox_of_numbers(pm.group(1))
            else:
                r = first_rect(seg_main)
                if r:
                    geo[name] = r
        elif kind == 'elem':
            em = re.search(r'<ellipse cx="(' + NUM + r')" cy="(' + NUM + r')"', seg_main)
            r = first_rect(seg_main)
            if em and not r:
                geo[name] = ('ball', float(em.group(1)), float(em.group(2)))
            elif r:
                geo[name] = r
        else:
            ab = split_link_id(name, ids)
            if not ab:
                print('경고: 선 id를 나누지 못함:', name, file=sys.stderr)
                continue
            pm = re.search(r'<path[^>]*? d="([^"]+)"', seg_main)
            balls = [(float(x), float(y)) for x, y in re.findall(
                r'<ellipse cx="(' + NUM + r')" cy="(' + NUM + r')" fill="#FFFFFF"', seg_main)]
            link_geo.setdefault(ab, []).append(dict(points=path_points(pm.group(1)) if pm else [], balls=balls))
    ports = [tuple(map(float, m)) for m in re.findall(
        r'<rect fill="[^"]*" height="12" style="stroke:#181818;stroke-width:1.5;" width="12" x="(' + NUM + r')" y="(' + NUM + r')"/>', svg)]
    return geo, link_geo, ports


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def center(g):
    if g[0] == 'ball':
        return g[1], g[2]
    return g[0] + g[2] / 2, g[1] + g[3] / 2


# ---------- draw.io 생성 ----------

def build(elems, order, links, geo, link_geo, ports):
    # Port 위치: 그 Port를 쓰는 선의 끝점에 가장 가까운 12x12 사각형
    free = list(ports)
    ends = {}
    for (a, b), lst in link_geo.items():
        for lg in lst:
            if lg['points']:
                # 경로 방향이 a→b가 아닐 수 있으므로(뒤집은 연결) 양 끝을 모두 후보로 둔다
                for e in (a, b):
                    ends.setdefault(e, []).extend([lg['points'][0], lg['points'][-1]])
    for pid in [i for i in order if elems[i]['kind'] == 'port']:
        cand = ends.get(pid)
        if not free:
            break
        if cand:
            best = min(free, key=lambda r: min(dist((r[0] + 6, r[1] + 6), c) for c in cand))
        else:
            pg = geo.get(elems[pid]['parent'])
            best = min(free, key=lambda r: dist((r[0] + 6, r[1] + 6), center(pg))) if pg else free[0]
        free.remove(best)
        geo[pid] = (best[0], best[1], 12, 12)

    cells = []
    absxy = {}

    def rel(eid, x, y):
        p = elems[eid].get('parent')
        while p and p not in geo:
            p = elems[p].get('parent')
        if p:
            px, py = absxy[p]
            return x - px, y - py, p
        return x, y, '1'

    for eid in order:
        e = elems[eid]
        g = geo.get(eid)
        if g is None:
            print('경고: SVG에서 위치를 찾지 못함:', eid, file=sys.stderr)
            continue
        if e['kind'] == 'interface':
            cx, cy = g[1], g[2]
            x, y, w, h = cx - 8, cy - 8, 16, 16
        else:
            x, y, w, h = g
        absxy[eid] = (x, y)
        rx, ry, parent = rel(eid, x, y)
        val = label_html(e['label'])
        if e['kind'] == 'package':
            tab = min(w - 10, max(60, len(e['label']) * 13 + 16))
            style = ('shape=folder;tabPosition=left;tabWidth=%d;tabHeight=24;fontStyle=1;align=left;'
                     'verticalAlign=top;spacingLeft=6;spacingTop=-2;html=1;whiteSpace=wrap;container=1;'
                     'collapsible=0;recursiveResize=0;fillColor=none;strokeColor=#000000;strokeWidth=1.5;' % tab) + FONT
        elif e['kind'] == 'component':
            has_ports = any(elems[p]['kind'] == 'port' and elems[p]['parent'] == eid for p in elems)
            if e.get('stereo'):
                val = '<i>«%s»</i><br>%s' % (esc(e['stereo']), val)
            style = ('rounded=1;arcSize=4;absoluteArcSize=1;html=1;whiteSpace=wrap;container=1;collapsible=0;'
                     'recursiveResize=0;' + FILL + FONT)
            if has_ports:
                style += 'verticalAlign=top;spacingTop=14;fontStyle=1;fillColor=#FFFFFF;'
        elif e['kind'] == 'port':
            pc = center(geo[e['parent']]) if e['parent'] in geo else (x, y)
            if y + 6 < pc[1]:
                lp = 'verticalLabelPosition=top;verticalAlign=bottom;'
            else:
                lp = 'verticalLabelPosition=bottom;verticalAlign=top;'
            style = 'rounded=0;html=1;labelPosition=center;align=center;strokeWidth=1.5;' + lp + FILL + FONT
        else:
            style = ('ellipse;html=1;aspect=fixed;labelPosition=center;verticalLabelPosition=bottom;'
                     'align=center;verticalAlign=top;' + FILL + FONT)
        cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="%s">'
                     '<mxGeometry x="%.1f" y="%.1f" width="%.1f" height="%.1f" as="geometry"/></mxCell>'
                     % (esc(eid), esc(val), esc(style), esc(parent), rx, ry, w, h))
        if e['kind'] == 'component':
            cells.append('<mxCell id="%s__icon" value="" style="shape=module;jettyWidth=6;jettyHeight=3;html=1;'
                         'fillColor=#F1F1F1;strokeColor=#181818;" vertex="1" parent="%s">'
                         '<mxGeometry x="%.1f" y="5" width="15" height="12" as="geometry"/></mxCell>'
                         % (esc(eid), esc(eid), w - 22))

    def points_xml(pts):
        if not pts:
            return ''
        return '<Array as="points">%s</Array>' % ''.join(
            '<mxPoint x="%.1f" y="%.1f"/>' % p for p in pts)

    def edge(eid, src, tgt, style, pts, value=''):
        cells.append('<mxCell id="%s" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s">'
                     '<mxGeometry relative="1" as="geometry">%s</mxGeometry></mxCell>'
                     % (esc(eid), esc(value), esc(style), esc(src), esc(tgt), points_xml(pts)))

    used = {}
    socket = 'endArrow=halfCircle;endFill=0;endSize=10;'
    for n, ln in enumerate(links):
        a, b = ln['a'], ln['b']
        lst = link_geo.get((a, b)) or link_geo.get((b, a))
        key = (a, b) if (a, b) in link_geo else (b, a)
        k = used.get(key, 0)
        used[key] = k + 1
        lg = lst[k] if lst and k < len(lst) else dict(points=[], balls=[])
        pts = list(lg['points'])
        # 경로를 a → b 방향으로 맞춘다(SVG 경로는 뒤집은 연결에서 b → a일 수 있다)
        if len(pts) >= 2 and a in geo and b in geo:
            ca, cb = center(geo[a]), center(geo[b])
            if dist(pts[0], ca) + dist(pts[-1], cb) > dist(pts[0], cb) + dist(pts[-1], ca):
                pts.reverse()
        mid = pts[1:-1]
        kind, info = classify(ln['op'])
        lab = ln['label'] or ''
        if kind == 'assembly':
            ball = lg['balls'][0] if lg['balls'] else (
                ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2) if pts else (0, 0))
            bid = 'ball%d' % n
            cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                         '<mxGeometry x="%.1f" y="%.1f" width="12" height="12" as="geometry"/></mxCell>'
                         % (bid, esc(lab), esc('ellipse;html=1;aspect=fixed;fillColor=#FFFFFF;strokeColor=#181818;'
                                                'strokeWidth=1.5;labelPosition=right;verticalLabelPosition=bottom;'
                                                'align=left;verticalAlign=top;' + FONT), ball[0] - 6, ball[1] - 6))
            # 경로를 ball에서 둘로 나눈다(a 쪽 = 경로 앞부분)
            seq = pts if pts else []
            cut = 0
            if len(seq) >= 2:
                best = None
                for i in range(len(seq) - 1):
                    p, q = seq[i], seq[i + 1]
                    vx, vy = q[0] - p[0], q[1] - p[1]
                    L = vx * vx + vy * vy or 1
                    t = max(0, min(1, ((ball[0] - p[0]) * vx + (ball[1] - p[1]) * vy) / L))
                    dd = dist(ball, (p[0] + t * vx, p[1] + t * vy))
                    if best is None or dd < best:
                        best, cut = dd, i
            a_pts, b_pts = seq[1:cut + 1], list(reversed(seq[cut + 1:-1]))
            req, prov = (a, b) if info else (b, a)
            req_pts, prov_pts = (a_pts, b_pts) if info else (b_pts, a_pts)
            edge('e%da' % n, req, bid, EDGE + socket, req_pts)
            edge('e%db' % n, prov, bid, EDGE, prov_pts)
        elif kind == 'require':
            src, tgt = (a, b) if info == 'a' else (b, a)
            edge('e%d' % n, src, tgt, EDGE + socket, mid if info == 'a' else list(reversed(mid)), lab)
        elif kind == 'dep':
            edge('e%d' % n, a, b, EDGE + 'dashed=1;endArrow=open;endFill=0;', mid, lab)
        elif kind == 'arrow':
            edge('e%d' % n, a, b, EDGE + 'endArrow=open;endFill=0;', mid, lab)
        else:
            edge('e%d' % n, a, b, EDGE, mid, lab)
    return cells


def render_svg(puml, java, jar):
    tmp = tempfile.mkdtemp()
    try:
        dst = os.path.join(tmp, 'in.puml')
        shutil.copyfile(puml, dst)
        subprocess.run([java, '-jar', jar, '-charset', 'UTF-8', '-tsvg', dst], check=True)
        with open(os.path.join(tmp, 'in.svg'), encoding='utf-8') as f:
            return f.read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('puml')
    ap.add_argument('out')
    ap.add_argument('--jar', default=os.environ.get('PLANTUML_JAR', DEFAULT_JAR))
    ap.add_argument('--java', default=os.environ.get('JAVA', 'java'))
    ap.add_argument('--title', default=None)
    args = ap.parse_args()
    with open(args.puml, encoding='utf-8') as f:
        src = f.read()
    svg = render_svg(args.puml, args.java, args.jar)
    elems, order, links = parse_puml(src)
    geo, link_geo, ports = parse_svg(svg, set(elems))
    cells = build(elems, order, links, geo, link_geo, ports)
    title = args.title or os.path.splitext(os.path.basename(args.puml))[0]
    xml = ('<mxfile host="puml2drawio"><diagram name="%s" id="d1"><mxGraphModel dx="1200" dy="800" grid="1" '
           'gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" '
           'math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel>'
           '</diagram></mxfile>\n' % (esc(title), ''.join(cells)))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(xml)
    print('저장:', args.out, '(요소 %d, 연결 %d)' % (len(order), len(links)))


if __name__ == '__main__':
    main()
