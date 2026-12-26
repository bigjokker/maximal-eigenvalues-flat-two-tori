"""Verify this edition's files from any directory, then replay the checks of both articles."""
from fractions import Fraction as F
import hashlib
from math import isqrt
from pathlib import Path
import re
import runpy
import sys

ROOT = Path(__file__).resolve().parent
REQUIRED = {
    # Maximal eigenvalues of flat two-tori
    'paper.pdf', 'paper.tex', 'check.py', 'diagram.py', 'shapes.svg',
    # Local maxima of eigenvalues on flat two-tori
    'local.pdf', 'local.tex', 'maxima.py', 'arithmetic.py',
    # Shared files
    'README.md', 'CITATION.cff', 'LICENSE.md', 'SOURCES.md', 'VERIFY.md',
    'LICENSES/MIT.txt', 'LICENSES/CC-BY-4.0.txt', '.gitattributes', 'verify.py'}


def verify_files():
    seen = set()
    for line in (ROOT / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        value, name = line.split('  ', 1)
        file = ROOT / name
        if (name in seen or name.startswith('/') or '\\' in name or
                '..' in file.parts or file.is_symlink() or
                ROOT not in file.resolve().parents):
            raise ValueError('Invalid manifest entry: ' + name)
        if hashlib.sha256(file.read_bytes()).hexdigest() != value:
            raise ValueError('File differs: ' + name)
        seen.add(name)
    if seen != REQUIRED:
        raise ValueError('Incomplete or different manifest')
    print('File digests match:', len(seen))


def global_checks():
    """Maximal eigenvalues of flat two-tori: check.py and the diagram."""
    runpy.run_path(str(ROOT / 'check.py'))['main']()
    raw = runpy.run_path(str(ROOT / 'diagram.py'))['make']()
    if (ROOT / 'shapes.svg').read_bytes() != raw.encode('utf-8'):
        raise ValueError('Diagram differs')
    print('Diagram matches.')


def check(value, label):
    if not value:
        raise ArithmeticError(label)


def printed_table():
    """Read the table of Section 9 from the companion's source local.tex."""
    values = {}
    for line in (ROOT / 'local.tex').read_text(encoding='utf-8').splitlines():
        if re.fullmatch(r'\s*\d+(\s*&\s*\d+){7}\s*\\\\', line):
            data = list(map(int, re.findall(r'\d+', line)))
            for k, count, heights, many in (data[:4], data[4:]):
                if k in values:
                    raise ValueError('Repeated index in the table')
                values[k] = (count, heights, many)
    check(set(values) == set(range(1, 13)), 'indices printed in table')
    return values


def direct_test(form, k):
    """Count a whole square box. Check arcs with determinants and dot products."""
    a, p, c, h = form
    check(0 <= p <= a <= c, 'reduction')
    # 2Q >= A*(X^2+Y^2) by reduction.
    radius = isqrt(2*h//a)
    circle = []
    n = 0
    for x in range(radius + 1):
        for y in range(1 if not x else -radius, radius + 1):
            square = a*x*x + p*x*y + c*y*y
            if square < h:
                n += 1
            if square == h:
                circle.append((x, y))
    check(n < k <= n + len(circle), 'shell position')
    for x, y in circle:
        count = 0
        for X, Y in circle:
            dot = 2*a*x*X + p*(x*Y+y*X) + 2*c*y*Y
            if (x*Y-y*X)*dot > 0:
                count += 1
        check(count >= k-n, 'open arc')


def high(value, k):
    # Compare value=(Lambda_k)^2 with (4-2*sqrt(3))*(k+1)^2.
    delta = 4 - value/(k+1)**2
    return delta <= 0 or delta*delta < 12


def expected_high(k):
    for ell in range(1, k+1):
        p = k+1-ell
        if ell*ell < 2*p*p:
            value = F(4*p**4, 4*p*p-ell*ell)
            if high(value, k):
                yield (1, ell % 2, p*p-ell*ell//4, p*p)
    if k == 10:
        yield (1, 1, 1, 7)


def local_checks():
    """Local maxima of eigenvalues on flat two-tori: arithmetic.py, the printed table and maxima.py."""
    sys.path.insert(0, str(ROOT))
    import maxima
    import arithmetic
    arithmetic.main()
    table = printed_table()
    peaks = maxima.maxima(40)
    count = 0
    for k, forms in sorted(peaks.items()):
        for form in forms:
            direct_test(form, k)
        count += len(forms)
        values = list(dict.fromkeys(maxima.value2(f) for f in forms))
        if k <= 12:
            measured = (len(forms), len(values), sum(map(maxima.several_rows, forms)))
            check(measured == table[k], ('table', k, measured))
        check([f for f in forms if high(maxima.value2(f), k)] == list(expected_high(k)),
              ('high maxima', k))
        check(forms[0] == (1, 1, k*k, k*k) and
              values[0] == F(4*k**4, 4*k*k-1), ('maximum', k))
        if k < 3:
            check(len(forms) == 1, ('only one', k))
            continue
        n = k-1
        second = {(1, 0, n*n-1, n*n)}
        if k == 4:
            second = {(1, 1, 1, 3)}
        elif k == 5:
            second.add((2, 1, 2, 8))
        check({f for f in forms if maxima.value2(f) == values[1]} == second, ('second', k))
    check(sorted(peaks) == list(range(1, 41)), 'indices 1 to 40')
    print('Twelve printed rows and all maxima through pair index 40 passed')
    print('Local maxima counted by index and shape:', count)


def main():
    if len(sys.argv) != 1:
        raise SystemExit('Run verify.py with no arguments.')
    verify_files()
    print('Maximal eigenvalues of flat two-tori (paper.pdf):')
    global_checks()
    print('Local maxima of eigenvalues on flat two-tori (local.pdf):')
    local_checks()
    print('Both articles: all checks passed.')


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    main()
