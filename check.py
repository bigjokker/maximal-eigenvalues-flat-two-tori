"""Direct checks for Maximal eigenvalues of flat two-tori.

Python 3.9+ and its standard library. All comparisons in this file are
exact. The mathematical arguments, including the limits, are in the paper.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import isqrt


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def pairs(a, b, g, limit):
    """Every sign pair in the closed disk for (g,0),(a,b).

    At height j*b the horizontal coordinate is i*g + j*a.
    A vertical and then a horizontal integer square root suffice.
    Keep j>0 or j=0,i>0. No primitive-vector restriction.
    """
    out = []
    for j in range(isqrt(limit) // b + 1):
        h = isqrt(limit - (j*b)**2)
        low, high = -((h + j*a)//g), (h - j*a)//g
        for i in range(low if j else 1, high+1):
            out.append((i*g+j*a)**2+(j*b)**2)
    out.sort()
    return out


def hyperbolic_check(k, a, b, level):
    """Compare 2M times the cosh of the direct distance with the bound.

    To avoid a square root first check the sign in J <= 2*k^2 - H*C.
    Here a,b are unscaled rational shape coordinates.
    """
    H = k*k / level
    C = (a*a - a + b*b + k*k) / b
    rhs = 2*k*k - H*C
    J2 = k*k-H*H
    require(rhs >= 0 and rhs*rhs >= J2 >= 0, (k, a, b, level))
    return rhs*rhs == J2


def grid(g, last):
    shapes = 0
    exceptions = 0
    for a in range(g//2+1):
        for b in range(1, (last+1)*g+1):
            if a*a+b*b < g*g:
                continue
            D = g*b
            q = pairs(a, b, g, (last*g)**2)
            require(len(q) >= last, (a, b, 'missing pair'))
            shapes += 1
            exceptional = []
            for k, r2 in enumerate(q[:last], 1):
                # Test the disk lemma at the actual pair radius. All tied
                # pairs are excluded from the interior in this test.
                if a*a+b*b < r2:
                    N = bisect_left(q, r2)
                    require((N+1)*D > r2, (a, b, k, 'open disk'))
                require((4*k*k-1)*r2*r2 <= 4*k**4*D*D,
                        (a, b, k, 'extremum'))
                # Independent direct radius vs BOTH threshold constraints.
                predicted = min(k*k*g*g, a*a+b*b)
                require((r2 >= k*D) == (predicted >= k*D),
                        (a, b, k, 'threshold'))
                if r2 >= k*D:
                    require(r2 == predicted, (a, b, k, 'all levels'))
                    exceptional.append(k)
                    for level in (F(k), F(r2, D)):
                        hyperbolic_check(k, F(a,g), F(b,g), level)
            require(len(exceptional) <= 1, (a,b,exceptional))
            exceptions += len(exceptional)
    return shapes, exceptions


def sharp_shapes(last):
    checked = 0
    for k in range(1, last+1):
        for d in (0, 4*k, 5*k, 9*k):
            # Rational parametrizations of J^2+H^2=k^2. The initial case
            # has J=0. They include both the rectangular and tilted shapes.
            if d:
                a,b,g = 2*k*d,k*(d*d-1),d*d+1
            else:
                a,b,g = 0,k,1
            require(2*a <= g and a*a+b*b == k*k*g*g, (k,d))
            q = pairs(a,b,g,k*k*g*g)
            require(q[k-1] == k*k*g*g, (k,d,'wrong radius'))
            level = F(q[k-1], b*g)
            require(hyperbolic_check(k, F(a,g), F(b,g), level),
                    (k,d,'distance not attained'))
            checked += 1
    return checked


def maxima(last):
    for k in range(1, last+1):
        # At the maximizing shape the squared form is integral.
        # In the closed test disk, |j|<=1 and |i|<=k+1 by projection.
        lengths = sorted(i*i + i*j + k*k*j*j
                         for j in (0,1) for i in range(-k-1,k+2)
                         if j or i>0)
        require(bisect_left(lengths, k*k) == k-1, (k,'inside'))
        require(bisect_right(lengths, k*k) == k+2, (k,'on circle'))
        if k == 3:
            require(lengths[:5] == [1,4,9,9,9], 'paper example')
    return last


def main():
    print("Maximizers with three pairs on the circle:", maxima(120))
    print("Sharp rational distance checks:", sharp_shapes(40))
    shapes,hits = grid(24,20)
    print("Reduced shapes checked through pair 20:", shapes)
    print("Shapes meeting a threshold:", hits)
    print("All checks passed.")


if __name__ == '__main__':
    main()
