"""Rational checks for the estimates in Sections 2, 6 and 7."""
from fractions import Fraction as F
from math import isqrt


def need(condition, where):
    if not condition:
        raise ArithmeticError(where)


def lower(x, scale=10**10):
    """Round the square root of a nonnegative Fraction down."""
    return F(isqrt(x.numerator*scale**2 // x.denominator), scale)


def upper(x, scale=10**10):
    return lower(x, scale) + F(1, scale)


def endpoints():
    # Deliberately keep just four decimals for the displayed table.
    def f(m, t):
        roots = [lower(t*t - j*j, 10000) for j in range(1, m+1)]
        return t + 2*sum(roots) - (1+upper(3, 10000))*t*t/2

    rows = [(2, "2.5", "2.8", "1.54", "1.23"),
            (3, "3.15", "3.9", "2.35", "2.33"),
            (4, "4.1", "5.1", "3.63", "3.52"),
            (5, "5.1", "6.1", "5.53", "5.64"),
            (6, "6.1", "7.1", "7.84", "8.19")]
    for m, a, b, left, right in rows:
        for t, value in ((a, left), (b, right)):
            need(f(m, F(t)) > F(value) > 2*(m-1)/lower(3), (m, t))
    need(f(1, F(5, 2)) + F(3, 2) > 0, "first interval")
    t = F("6.1")
    gain = (2-upper(3))*t + (1-upper(3))/2 - F(".11")/(t+1)
    need(gain > 2/lower(3), "induction")
    print("Concavity endpoints and induction bounds passed")


def intervals():
    # Lower bounds use both supplied estimates, before testing the integer steps.
    data = [("2.8", "3.15", [2,4,3], [232,440,359], 14, 12,
             [-1,-1,0,-1,-1,-1,-1,-1,-1,-1,-1,0,-1,-1]),
            ("3.9", "4.1", [3,6,5,4], [178,346,311,239], 13, 20,
             [-1,0,-1,0,0,-1,0,0,-1,1,1,0,0])]
    for a, b, counts, entries, step, start, claimed in data:
        for j, (h, weight) in enumerate(zip(counts, entries)):
            mult = 2 if j else 1
            for t in map(F, (a, b)):
                radical = lower(t*t-j*j)
                need(mult * lower(3)*radical / 2 > h, (t,j,"count"))
                need(mult * (lower(3)-1)*radical / (t*t) > F(weight,1000),
                     (t,j,"coefficient"))

        def surplus(j):
            return sum(w*j//1000 for w in entries)-j

        need(start == sum(counts)+(3 if step == 14 else 2), "first index")
        need(surplus(step) == 0, step)
        need([surplus(j) for j in range(start, start+step)] == claimed, a)
        need(min(claimed) > -2, a)
    need(11*(lower(3)-1)*lower(F(25,3))*3/28 > F(7,3), "exception")
    print("Two intervals, 27 residues and the exception passed")


def threshold():
    gamma2_lo = 1 + lower(3)/2
    gamma2_hi = 1 + upper(3)/2

    def compare(w):
        r = w/(1-w)
        return (1+r)**2*(1-r*r/4)

    need(compare(F(".282237")) < gamma2_lo, "lower root")
    need(compare(F(".282238")) > gamma2_hi, "upper root")
    need(F(128**2,247) > F(196,3), "rank of exceptional maximum")
    gaplo = 14/upper(3) - 11*(upper(3)-1)
    gaphi = 14/lower(3) - 11*(lower(3)-1)
    need(0 < gaplo < gaphi < F(".031"), "exception gap")
    u, v = 1, 1
    for _ in range(12):
        u, v = 2*u+3*v, u+2*v
        need(u % 2 == v % 2 == 1 and u*u == 3*v*v-2, "approaching sequence")
        need(3*(v-1)**2 < u*u < 3*v*v, "position")
    print("Threshold, exceptional value and first 12 Pell examples passed")


def main():
    endpoints()
    intervals()
    threshold()


if __name__ == "__main__":
    main()
