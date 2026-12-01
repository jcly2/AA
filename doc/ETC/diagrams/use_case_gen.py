"""Generate UML-style Use Case Diagram (SVG) with fixed layout."""
import math, json, sys

W, H = 1400, 1640
FONT = "Malgun Gothic, 'Noto Sans CJK KR', sans-serif"

# actors: id -> (label, x, y)   (x,y = figure center)
actors = {
    'U':  ('자전거 이용자', 90, 265),
    'RD': ('인식 리더기', 90, 590),
    'T2': ('장비점검 Timer', 90, 715),
    'T4': ('결제처리 Timer', 90, 840),
    'T1': ('예약만료 Timer', 90, 965),
    'T3': ('재배치추천 Timer', 90, 1090),
    'OP': ('관제 관리자', 90, 1235),
    'MT': ('정비 담당자', 90, 1385),
    'CS': ('고객센터 상담원', 90, 1510),
    'PG': ('결제 대행 시스템', 1290, 470),
    'PS': ('앱 푸시 서버', 1290, 760),
    'LK': ('잠금 장치', 1290, 980),
    'CM': ('거치대 카메라', 1290, 1150),
    'KS': ('키오스크', 1290, 1320),
}
# use cases: id -> (label, cx, cy)
ucs = {
    'UC06': ('UC-06 주변 대여소 조회', 480, 130),
    'UC09': ('UC-09 자전거 예약 관리·수수료 결제', 480, 220),
    'UC02': ('UC-02 자전거 대여', 820, 470),
    'UC07': ('UC-07 결제수단 관리', 480, 310),
    'UC01': ('UC-01 자전거 반납', 480, 550),
    'UC03': ('UC-03 장비 고장 감지', 465, 690),
    'UC05': ('UC-05 요금 정산·결제 후속 처리', 480, 850),
    'UC08': ('UC-08 만료 예약 자동 취소', 480, 960),
    'UC10': ('UC-10 재배치 대상 대여소 추천', 480, 1090),
    'UC11': ('UC-11 대여소 현황 관제·확인 필요 건 처리', 480, 1200),
    'UC12': ('UC-12 잠금 장치 원격 제어', 480, 1285),
    'UC13': ('UC-13 정비 자전거 관리', 480, 1385),
    'UC14': ('UC-14 이용 이력 조회', 480, 1510),
    'UC04': ('UC-04 요금 결제', 860, 330),
    'UC15': ('UC-15 미결제 요금 결제', 480, 440),
}
RX, RY = 150, 32
assoc = [  # (from, to)  actor->UC or UC->actor
    ('U','UC06'),('U','UC09'),('U','UC02'),('U','UC07'),('U','UC15'),
    ('RD','UC01'),('T2','UC03'),('T1','UC08'),('T4','UC05'),('T3','UC10'),
    ('OP','UC11'),('OP','UC12'),('MT','UC13'),('CS','UC14'),
    ('UC03','RD'),
    ('UC02','LK'),('UC02','KS'),
    ('UC01','LK'),('UC01','CM'),('UC01','KS'),('UC01','PS'),
    ('UC03','LK'),('UC03','CM'),('UC03','KS'),('UC03','PS'),
    ('UC12','LK'),('UC13','KS'),
    ('UC07','PG'),('UC04','PG'),('UC04','PS'),
    ('UC05','PG'),('UC05','PS'),('UC08','PS'),('UC10','PS'),('UC11','PS'),
]
include = [('UC09','UC04'),('UC15','UC04')]
via_include = [('UC05','UC04',[(1030,850),(1030,330)])]

def ellipse_edge(cx, cy, tx, ty):
    dx, dy = tx-cx, ty-cy
    if dx == 0 and dy == 0: return cx, cy
    t = 1/math.sqrt((dx/RX)**2 + (dy/RY)**2)
    return cx+dx*t, cy+dy*t

def actor_edge(ax, ay, tx, ty):
    # treat actor as box 60x100 centered at (ax, ay+5)
    hw, hh = 34, 52
    cy = ay+5
    dx, dy = tx-ax, ty-cy
    s = min(hw/abs(dx) if dx else 1e9, hh/abs(dy) if dy else 1e9)
    return ax+dx*s, cy+dy*s

def pt(id_, toward):
    if id_ in ucs:
        _, cx, cy = ucs[id_]; return ellipse_edge(cx, cy, *toward)
    _, ax, ay = actors[id_]; return actor_edge(ax, ay, *toward)

def center(id_):
    if id_ in ucs: return ucs[id_][1], ucs[id_][2]
    return actors[id_][1], actors[id_][2]+5

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<defs><marker id="a" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto"><path d="M1,1 L11,6 L1,11" fill="none" stroke="#333" stroke-width="1.4"/></marker></defs>',
       '<rect width="100%" height="100%" fill="#fff"/>',
       # system boundary
       '<rect x="300" y="70" width="760" height="1500" fill="none" stroke="#333" stroke-width="1.5"/>',
       '<text x="680" y="98" text-anchor="middle" font-size="18" font-weight="bold">공공자전거 대여 시스템 서버</text>']
# associations
for a, b in assoc:
    pa = pt(a, center(b)); pb = pt(b, center(a))
    out.append(f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" stroke="#333" stroke-width="1.2" marker-end="url(#a)"/>')
for a, b in include:
    pa = pt(a, center(b)); pb = pt(b, center(a))
    out.append(f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" stroke="#333" stroke-width="1.2" stroke-dasharray="7,5" marker-end="url(#a)"/>')
    mx, my = (pa[0]+pb[0])/2, (pa[1]+pb[1])/2
    out.append(f'<text x="{mx:.1f}" y="{my-4:.1f}" text-anchor="middle" font-size="13" fill="#333" style="paint-order:stroke" stroke="#fff" stroke-width="4">«include»</text>')
for a, b, via in via_include:
    pa = pt(a, via[0]); pb = pt(b, via[-1])
    pts = [pa]+via+[pb]
    d = 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="1.2" stroke-dasharray="7,5" marker-end="url(#a)"/>')
    out.append(f'<text x="{via[0][0]-72}" y="{via[0][1]-60}" font-size="13" fill="#333" style="paint-order:stroke" stroke="#fff" stroke-width="4">«include»</text>')
# use cases
for _, (label, cx, cy) in ucs.items():
    fill = '#ffffff'
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="{fill}" stroke="#333" stroke-width="1.4"/>')
    out.append(f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="15">{label}</text>')
# actors (stick figures)
for _, (label, x, y) in actors.items():
    out.append(f'<g stroke="#333" stroke-width="1.6" fill="#fff"><circle cx="{x}" cy="{y-30}" r="11"/>'
               f'<line x1="{x}" y1="{y-19}" x2="{x}" y2="{y+12}"/><line x1="{x-17}" y1="{y-8}" x2="{x+17}" y2="{y-8}"/>'
               f'<line x1="{x}" y1="{y+12}" x2="{x-14}" y2="{y+34}"/><line x1="{x}" y1="{y+12}" x2="{x+14}" y2="{y+34}"/></g>')
    out.append(f'<text x="{x}" y="{y+56}" text-anchor="middle" font-size="15" font-weight="bold" style="paint-order:stroke" stroke="#fff" stroke-width="4">{label}</text>')
out.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out))
