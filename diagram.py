"""Draw the two illustrations from their equations. No data files needed."""
from math import sqrt
from pathlib import Path
import sys


def make():
    width, height = 1100, 518
    ink, sea, dim, red = '#123952', '#00776c', '#49697b', '#b34421'
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"'
        ' viewBox="0 0 1100 518" role="img" aria-labelledby="title desc">',
        '<title id="title">The third pair on a flat two-torus</title>',
        '<desc id="desc">Left, six boundary vectors and four nonzero interior vectors.'
        ' Right, the exact upper level region for the area-normalized third pair'
        ' at level 3.012, with the maximizing shape and the farthest shape marked.</desc>',
        '<rect x="1" y="1" width="1098" height="516" rx="16" fill="#fbfcfd"'
        ' stroke="#c8d8e1"/>',
    ]

    def line(x, y, u, v, color='#d6e2e8', w=1.25, dotted=False):
        dash = ' stroke-dasharray="4 5"' if dotted else ''
        parts.append(f'<path d="M{x:.3f} {y:.3f} L{u:.3f} {v:.3f}" '
                     f'stroke="{color}" stroke-width="{w}"{dash}/>')

    def label(x, y, msg, size=17, color=ink, anchor='start', weight=400):
        parts.append(f'<text x="{x:.3f}" y="{y:.3f}" text-anchor="{anchor}" '
                     f'fill="{color}" font-family="Arial, Helvetica, sans-serif" '
                     f'font-size="{size}" font-weight="{weight}">{msg}</text>')

    def dot(x, y, r, color, outline='#ffffff', w=1.75):
        parts.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r:.3f}" '
                     f'fill="{color}" stroke="{outline}" stroke-width="{w}"/>')

    # Left. Draw the exact positions, with the same scale in both directions.
    k, level = 3, 3.012
    M = sqrt(k*k-0.25)
    X, Y, s = 258, 248, 46
    line(518, 26, 518, 491)
    label(38, 41, '01     THE FREQUENCY LATTICE', 15, dim, weight=700)
    label(38, 73, 'Three pairs on one circle', 24, weight=700)
    dot(X, Y, 3*s, '#e5f4f2', sea, 2.25)
    for j in (-1, 0, 1):
        line(47, Y-s*j*M, 466, Y-s*j*M, '#adc4cf', 1.4)
        for i in range(-4, 5):
            x, y = X+s*(i+j/2), Y-s*j*M
            q = i*i+i*j+k*k*j*j
            if q > k*k:
                dot(x, y, 4, '#9eb3c1')
            elif not q:
                dot(x, y, 5, '#ffffff', ink)
            elif q < k*k:
                dot(x, y, 6.25, ink)
            else:
                dot(x, y, 7, red)
    label(X, Y+30, '0', 16, dim, 'middle')
    label(X, Y-35, 'radius 3', 16, sea, 'middle', 700)
    dot(53, 437, 6.25, ink)
    label(72, 443, 'Four nonzero vectors strictly inside', 18)
    dot(53, 472, 7, red)
    label(72, 478, 'Six vectors on the circle', 18)

    # Right. The y scale is enlarged to display the superlevel set.
    H = k*k/level
    J = sqrt(k*k-H*H)
    x0, xa, y0, ya = 626, 1038, 388, 112

    def xy(a, b):
        x, y = x0+(xa-x0)*a*2, y0+(ya-y0)*(b-2.92)/0.08
        if not (x0-0.01 <= x <= xa+0.01 and ya-0.01 <= y <= y0+0.01):
            raise ArithmeticError('Point outside axes')
        return x, y

    def f(a, L):
        return (L+sqrt(L*L-4*a*a))/2

    label(558, 41, '02     THE SPACE OF SHAPES', 15, dim, weight=700)
    label(558, 73, 'Shapes reaching level 3.012', 24, weight=700)
    for j in range(6):
        x = xy(j/10, 3.)[0]
        line(x, ya, x, y0)
        label(x, y0+24, f'{j/10:.1f}', 15, dim, 'middle')
    for j in range(5):
        b = 2.92+j/50
        y = xy(0., b)[1]
        line(x0, y, xa, y)
        label(x0-13, y+5, f'{b:.2f}', 15, dim, 'end')
    label(x0-12, ya-11, 'B', 16, ink, 'end', 700)
    label(xa+13, y0+4, 'α', 17, ink, 'start', 700)
    line(x0, ya, x0, y0, dim)
    line(x0, y0, xa, y0, dim)

    def curve(start, L):
        return [xy(a, f(a, L)) for a in
                (start+(0.5-start)*j/160 for j in range(161))]

    def coords(pts):
        return ' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)

    boundary = curve(J, level) + [xy(.5,H)]
    parts.append(f'<polygon points="{coords(boundary)}" fill="#bee6dd" '
                 f'stroke="{sea}" stroke-width="2.4"/>')
    x1,y1 = xy(J,H)
    x2,y2 = xy(.5,M)
    dot(x1,y1,6.5, red)
    dot(x2,y2,6.5, ink)
    line(x1-5,y1+6,783,184,red,1.5)
    label(775,191,'Farthest',17,red,'end',700)
    line(x2-5,y2+5,922,315,ink,1.5)
    label(912,321,'Maximum',17,ink,'end',700)
    label(560,452,'Horizontal position α and height B of the second',17)
    label(560,479,'basis vector. The vertical scale is enlarged.',17,dim)
    return '\n'.join(parts+['</svg>',''])


if __name__ == '__main__':
    content = make().encode('utf-8')
    if len(sys.argv) == 1:
        sys.stdout.buffer.write(content)
    elif len(sys.argv) == 2:
        with Path(sys.argv[1]).open('xb') as output:
            output.write(content)
    else:
        raise SystemExit("Pass at most one new output path.")
