"""Enumerate local maxima of flat two-torus eigenvalues with exact arithmetic.

The input is the last pair index k. Use --list to show reduced forms.
A form (A,P,C;H) represents A*x*x+P*x*y+C*y*y at the squared radius H.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
from functools import cmp_to_key
from math import gcd, isqrt


def reduce_form(a, p, c, h):
    """Reduce by an integral shear and a swap, including the shell scale."""
    while True:
        j = (a - p) // (2 * a)
        c += j * (p + j * a)
        p += 2 * j * a
        if c >= a:
            g = gcd(a, p, c, h)
            return a // g, abs(p) // g, c // g, h // g
        a, c = c, a


def candidates(last):
    """Use the three lattice indices p,q,r of a triangle of shell vectors."""
    for r in range(1, last + 1):
        for d in range(1, r + 1):
            if r % d:
                continue
            e = r // d
            for q in range(1 + r // 2, r + 1):
                if q % d:  # (p*v + q*w)/r integral in the second coordinate
                    continue
                for p in range(1 + r - q, q + 1):
                    u = p * q
                    s = r*r - p*p - q*q
                    h = u * r*r
                    for b in range(e):
                        if (p * d + q * b) % r:
                            continue
                        yield reduce_form(u * e*e, s*r - 2*u*b*e,
                                          u * (b*b + d*d) - s*b*d, h)


def shell(form):
    """Count interior pairs and return boundary representatives in angular order."""
    a, p, c, h = form
    disc = 4*a*c - p*p
    count = isqrt((h - 1) // a)
    boundary = []
    if a * (count + 1)**2 == h:
        boundary.append((count + 1, 0))
    for y in range(1, 1 + isqrt(4*a*h // disc)):
        t = 4*a*h - disc*y*y
        root = isqrt(t)
        lo = -((root + p*y) // (2*a))
        hi = (root - p*y) // (2*a)
        count += hi - lo + 1
        if lo <= hi and root * root == t:
            for x in (lo,) if lo == hi else (lo, hi):
                if abs(2*a*x + p*y) == root:
                    boundary.append((x, y))
                    count -= 1
    boundary.sort(key=cmp_to_key(lambda v, w: v[1]*w[0] - v[0]*w[1]))
    return count, boundary


def peak_indices(form, last):
    """Test every possible place in a tied shell by its strict angle condition."""
    a, p, c, _ = form
    count, b = shell(form)
    size = len(b)
    twice = b + [(-x, -y) for x, y in b]
    for step in range(1, min((size - 1)//2, last - count) + 1):
        for i, (x, y) in enumerate(b):
            X, Y = twice[i+step]
            if 2*a*x*X + p*(x*Y + y*X) + 2*c*y*Y <= 0:
                return
        yield count + step


def value2(form):
    a, p, c, h = form
    return Fraction(4*h*h, 4*a*c - p*p)


def several_rows(form):
    a, p, c, h = form
    return a*h >= 4*a*c - p*p


def maxima(last):
    result = defaultdict(list)
    for form in sorted(set(candidates(last))):
        for k in peak_indices(form, last):
            result[k].append(form)
    for k in range(1, last + 1):
        result[k].sort(key=value2, reverse=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k", type=int, nargs="?", default=12)
    parser.add_argument("--list", action="store_true", help="include individual maxima")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("k must be a positive pair index")
    result = maxima(args.k)
    print("k  shapes  values  t>=2  top squared  next distinct squared")
    for k in range(1, args.k + 1):
        shapes = result[k]
        values = list(dict.fromkeys(map(value2, shapes)))
        print(k, len(shapes), len(values), sum(map(several_rows, shapes)),
              values[0], values[1] if len(values) > 1 else "-")
        if args.list:
            for f in shapes:
                print("  ", f, value2(f))


if __name__ == "__main__":
    main()
