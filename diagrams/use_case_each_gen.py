"""Generate per-Use-Case diagrams (SVG) from the layout data in use_case_gen.py."""
import math, sys, os
src = open(sys.argv[1], encoding='utf-8').read()
ns = {}
exec(src.split('def ellipse_edge')[0], ns)
actors, ucs, assoc, include = ns['actors'], ns['ucs'], ns['assoc'], ns['include'] + [(a, b) for a, b, _ in ns['via_include']]
FONT, RX, RY = ns['FONT'], ns['RX'], ns['RY']
outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)

def ell_edge(cx, cy, tx, ty):
    dx, dy = tx-cx, ty-cy
    t = 1/math.sqrt((dx/RX)**2 + (dy/RY)**2); return cx+dx*t, cy+dy*t
def act_edge(ax, ay, tx, ty):
    hw, hh = 34, 52; cy = ay+5; dx, dy = tx-ax, ty-cy
    s = min(hw/abs(dx) if dx else 1e9, hh/abs(dy) if dy else 1e9); return ax+dx*s, cy+dy*s

def draw(name, P):  # P: id -> (kind, label, x, y)
    rel = [(a, b, k) for a, b, k in P['_edges']]
    W, H = P['_W'], P['_H']
    def c(i): k, l, x, y = P[i]; return (x, y+5) if k == 'A' else (x, y)
    def e(i, t): k, l, x, y = P[i]; return act_edge(x, y, *t) if k == 'A' else ell_edge(x, y, *t)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
         '<defs><marker id="a" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto"><path d="M1,1 L11,6 L1,11" fill="none" stroke="#333" stroke-width="1.4"/></marker></defs>',
         '<rect width="100%" height="100%" fill="#fff"/>']
    bx0, bx1 = P['_box']
    o.append(f'<rect x="{bx0}" y="20" width="{bx1-bx0}" height="{H-40}" fill="none" stroke="#333" stroke-width="1.5"/>')
    o.append(f'<text x="{(bx0+bx1)/2}" y="46" text-anchor="middle" font-size="16" font-weight="bold">공공자전거 대여 시스템 서버</text>')
    for a, b, k in rel:
        pa, pb = e(a, c(b)), e(b, c(a))
        dash = ' stroke-dasharray="7,5"' if k == 'inc' else ''
        o.append(f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" stroke="#333" stroke-width="1.2"{dash} marker-end="url(#a)"/>')
        if k == 'inc':
            mx, my = (pa[0]+pb[0])/2, (pa[1]+pb[1])/2
            o.append(f'<text x="{mx+8:.1f}" y="{my+4:.1f}" font-size="13" fill="#333" style="paint-order:stroke" stroke="#fff" stroke-width="4">«include»</text>')
    for i, v in P.items():
        if i.startswith('_'): continue
        k, l, x, y = v
        if k == 'U':
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="#fff" stroke="#333" stroke-width="1.4"/>')
            o.append(f'<text x="{x}" y="{y+5}" text-anchor="middle" font-size="15">{l}</text>')
        else:
            o.append(f'<g stroke="#333" stroke-width="1.6" fill="#fff"><circle cx="{x}" cy="{y-30}" r="11"/>'
                     f'<line x1="{x}" y1="{y-19}" x2="{x}" y2="{y+12}"/><line x1="{x-17}" y1="{y-8}" x2="{x+17}" y2="{y-8}"/>'
                     f'<line x1="{x}" y1="{y+12}" x2="{x-14}" y2="{y+34}"/><line x1="{x}" y1="{y+12}" x2="{x+14}" y2="{y+34}"/></g>')
            o.append(f'<text x="{x}" y="{y+56}" text-anchor="middle" font-size="15" font-weight="bold" style="paint-order:stroke" stroke="#fff" stroke-width="4">{l}</text>')
    o.append('</svg>')
    open(os.path.join(outdir, name+'.svg'), 'w', encoding='utf-8').write('\n'.join(o))

def col(ids, x, y0, y1, P, kind='A'):
    n = len(ids)
    for j, i in enumerate(ids):
        y = (y0+y1)/2 if n == 1 else y0 + (y1-y0)*j/(n-1)
        lab = actors[i][0] if kind == 'A' else ucs[i][0]
        P[i] = (kind, lab, x, round(y))

STEP = 130
for u in sorted(ucs):
    P = {}; edges = []
    left = [a for a, b in assoc if b == u and a in actors]
    right = [b for a, b in assoc if a == u and b in actors]
    edges += [(a, u, 'as') for a in left] + [(u, b, 'as') for b in right]
    inc_to = [b for a, b in include if a == u]
    inc_from = [a for a, b in include if b == u]
    if inc_from:   # included UC: including UCs on the left
        W, bx, ux, ix, rx = 1180, (180, 960), 790, 360, 1090
        n = max(len(inc_from), len(right), 1); H = 120 + n*STEP
        col(inc_from, ix, 110, H-90, P, 'U')
        P[u] = ('U', ucs[u][0], ux, (110+H-90)//2)
        col(right, rx, 110, H-90, P)
        edges += [(a, u, 'inc') for a in inc_from]
    else:
        W, bx, ux, rx = 1000, (200, 780), 490, 900
        extra = []
        for t in inc_to:
            extra = [b for a, b in assoc if a == t and b in actors and b not in right]
            edges += [(u, t, 'inc')] + [(t, b, 'as') for b in [x for a, x in assoc if a == t and x in actors]]
        rights = right + extra
        n = max(len(left), len(rights), 2 if inc_to else 1); H = 140 + n*STEP
        top, bot = 120, H-100
        if inc_to:
            P[u] = ('U', ucs[u][0], ux, top+10)
            P[inc_to[0]] = ('U', ucs[inc_to[0]][0], ux, bot-10)
        else:
            P[u] = ('U', ucs[u][0], ux, (top+bot)//2)
        col(left, 95, P[u][3], P[u][3], P)
        col(rights, rx, top, bot, P)
    P['_edges'] = edges; P['_W'] = W; P['_H'] = H; P['_box'] = bx
    draw(u.lower().replace('uc', 'uc_'), P)
print('done')
