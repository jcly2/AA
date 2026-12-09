"""PlantUML Deployment 다이어그램(UML Deployment)을 편집 가능한 draw.io 파일로 바꾼다.

사용:
  python puml2drawio_deploy.py <원본.puml> <출력.drawio> [--jar plantuml.jar] [--java java]
  - puml2drawio.py의 SVG 렌더·좌표 읽기·라벨 함수를 그대로 쓴다.
  - 지원 요소: node(«stereotype», 중괄호로 안에 요소 포함), artifact, database,
    연결(-- 실선, .> / ..> 점선 화살표, --> 화살표, [norank] 허용, [hidden] 무시).
  - 결과:
    · node = 입체 상자(shape=cube). 안에 요소가 있으면 테두리만, 없으면 채운 상자
    · artifact = 사각형 + 오른쪽 위 문서 아이콘(note)
    · database = 원통(cylinder3)
    · 선은 PlantUML 경로의 꺾이는 점을 waypoint로 옮기고, 라벨 줄바꿈(\\n)을 유지한다
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import puml2drawio as p2d  # noqa: E402
esc, label_html, FONT, FILL, EDGE, NUM = p2d.esc, p2d.label_html, p2d.FONT, p2d.FILL, p2d.EDGE, p2d.NUM

NODE_RE = re.compile(r'^\s*(node|artifact|database)\s+"([^"]+)"(?:\s+as\s+(\w+))?\s*(?:<<([^>]+)>>)?\s*(\{)?\s*$')
LINK_RE = re.compile(r'^\s*(\w+)\s+(?:"[^"]*"\s+)?([-.\[\]a-z>]+)\s+(?:"[^"]*"\s+)?(\w+)\s*(?::\s*(.+?))?\s*$')


def parse(src):
    elems, order, links, stack = {}, [], [], []
    for raw in src.splitlines():
        s = raw.strip()
        if not s or s.startswith("'") or s.startswith('@') or s.startswith('skinparam') or s.endswith('direction'):
            continue
        parent = stack[-1] if stack else None
        m = NODE_RE.match(raw)
        if m:
            kind, label, eid, st, brace = m.groups()
            eid = eid or label
            elems[eid] = dict(kind=kind, label=label, parent=parent, stereo=st)
            order.append(eid)
            if brace:
                stack.append(eid)
            continue
        if s == '}':
            stack.pop()
            continue
        m = LINK_RE.match(raw)
        if m and ('-' in m.group(2) or '.' in m.group(2)):
            a, op, b, lab = m.groups()
            if 'hidden' not in op:
                links.append(dict(a=a, op=op, b=b, label=lab))
    return elems, order, links


def first_shape(seg):
    """그룹 첫 도형: polygon(node) / path(database) / rect(artifact)의 경계 상자"""
    m = re.search(r'<(polygon|path|rect)\b([^>]*)>', seg)
    if not m:
        return None
    tag, attrs = m.groups()
    if tag == 'rect':
        return p2d.first_rect(seg)
    key = 'points' if tag == 'polygon' else 'd'
    v = [float(t) for t in re.findall(NUM, re.search(key + r'="([^"]+)"', attrs).group(1))]
    xs, ys = v[0::2], v[1::2]
    return min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)


def parse_svg(svg):
    geo, link_geo = {}, {}
    parts = re.split(r'<!--(cluster|entity|link) ([^>]*?)-->', svg)
    for k in range(1, len(parts) - 2, 3):
        kind, name, seg = parts[k], parts[k + 1].strip(), parts[k + 2]
        seg_main = seg.split('</g>', 1)[0]
        if kind in ('cluster', 'entity'):
            geo[name] = first_shape(seg_main)
        else:
            a, b = [t.strip() for t in name.split(' to ')]
            pm = re.search(r'<path d="([^"]+)"', seg_main)
            link_geo.setdefault((a, b), []).append(p2d.path_points(pm.group(1)) if pm else [])
    return geo, link_geo


def build(elems, order, links, geo, link_geo):
    cells, absxy = [], {}
    for eid in order:
        e = elems[eid]
        g = geo.get(eid)
        if not g:
            print('경고: 위치 없음', eid, file=sys.stderr)
            continue
        x, y, w, h = g
        absxy[eid] = (x, y)
        p = e['parent']
        rx, ry, par = (x - absxy[p][0], y - absxy[p][1], p) if p else (x, y, '1')
        val = label_html(e['label'])
        if e.get('stereo'):
            val = '<i>«%s»</i><br>%s' % (esc(e['stereo']), val)
        has_child = any(elems[c]['parent'] == eid for c in elems)
        if e['kind'] == 'node':
            style = ('shape=cube;size=10;flipH=1;boundedLbl=1;html=1;whiteSpace=wrap;container=1;collapsible=0;'
                     'recursiveResize=0;strokeColor=#181818;' + FONT)
            if has_child:
                style += 'fillColor=none;verticalAlign=top;align=left;spacingLeft=6;spacingTop=4;fontStyle=1;'
            else:
                style += 'fillColor=#F1F1F1;'
        elif e['kind'] == 'artifact':
            style = 'html=1;whiteSpace=wrap;rounded=1;arcSize=6;absoluteArcSize=1;' + FILL + FONT
        else:
            style = 'shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=8;html=1;whiteSpace=wrap;' + FILL + FONT
        cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="%s"><mxGeometry x="%.1f" y="%.1f" '
                     'width="%.1f" height="%.1f" as="geometry"/></mxCell>'
                     % (esc(eid), esc(val), esc(style), esc(par), rx, ry, w, h))
        if e['kind'] == 'artifact':
            cells.append('<mxCell id="%s__icon" value="" style="shape=note;size=5;html=1;%s" vertex="1" parent="%s">'
                         '<mxGeometry x="%.1f" y="5" width="12" height="14" as="geometry"/></mxCell>'
                         % (esc(eid), FILL, esc(eid), w - 18))
    used = {}
    for n, ln in enumerate(links):
        a, b = ln['a'], ln['b']
        lst = link_geo.get((a, b), [])
        k = used.get((a, b), 0)
        used[(a, b)] = k + 1
        pts = lst[k] if k < len(lst) else []
        style = EDGE + 'labelBackgroundColor=#FFFFFF;'
        if '.' in ln['op']:
            style += 'dashed=1;'
        if '>' in ln['op']:
            style += 'endArrow=open;endFill=0;'
        lab = label_html(ln['label'] or '')
        pxml = ''.join('<mxPoint x="%.1f" y="%.1f"/>' % q for q in pts[1:-1])
        cells.append('<mxCell id="e%d" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s">'
                     '<mxGeometry relative="1" as="geometry">%s</mxGeometry></mxCell>'
                     % (n, esc(lab), esc(style), esc(a), esc(b),
                        '<Array as="points">%s</Array>' % pxml if pxml else ''))
    return cells


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('puml')
    ap.add_argument('out')
    ap.add_argument('--jar', default=os.environ.get('PLANTUML_JAR', p2d.DEFAULT_JAR))
    ap.add_argument('--java', default=os.environ.get('JAVA', 'java'))
    ap.add_argument('--title', default=None)
    args = ap.parse_args()
    with open(args.puml, encoding='utf-8') as f:
        src = f.read()
    svg = p2d.render_svg(args.puml, args.java, args.jar)
    elems, order, links = parse(src)
    geo, link_geo = parse_svg(svg)
    cells = build(elems, order, links, geo, link_geo)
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
