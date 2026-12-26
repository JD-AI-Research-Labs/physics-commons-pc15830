# SPDX-License-Identifier: Apache-2.0
"""Finite diagnostics for the saddle and flight computations in PC-15830."""

from fractions import Fraction as Q
from itertools import product
from math import atan, cos, pi, sin, tan


def check(condition, *details):
    if not condition:
        raise AssertionError(details)


def symbolic_test(p, q):
    """Enumerate necessary local side and tip conditions up to four impacts."""
    alpha, theta = pi * p / q, atan(0.42)
    c = tan(alpha)
    sides = tuple(product((-1, 1), repeat=2))
    tips = tuple(product(("x", "y"), (-1, 1)))
    counts = [0] * 5
    zeros = [0] * 5

    def velocity(sheet):
        j, parity = sheet
        return cos(theta - 2*j*alpha), (-1)**parity * sin(theta - 2*j*alpha)

    def dot(v, side):
        val = v[0] * side[0] + v[1] * side[1] / c
        check(abs(val) > 1e-8, p, q, v, side)
        return val

    def possible(tip, v, sense):
        axis, sign = tip
        return any(sense * dot(v, side) > 0 for side in sides
                   if side[int(axis == "y")] == sign)

    def add_tip(poly, sheet, tip, factor):
        # Coefficients of (1+X) g(tip)/a in Z[X]/(X^q-1).
        axis, sign = tip
        j, parity = sheet
        val = factor * sign
        if axis == "y":
            val *= (-1)**parity
        poly[j] += val if axis == "x" else -val
        poly[(j+1) % q] += val

    def w_zero(sheets, hits, start, end):
        poly = [0] * q
        add_tip(poly, sheets[0], start, -1)
        add_tip(poly, sheets[-1], end, 1)
        for i, (sx, sy) in enumerate(hits):
            # The midpoint of the side replaces its actual contact.
            for tip in (("x", sx), ("y", sy)):
                add_tip(poly, sheets[i], tip, Q(1, 2))
                add_tip(poly, sheets[i+1], tip, -Q(1, 2))
        return len(set(poly)) == 1

    def u_real(sheets, shifts):
        poly = [0] * q
        for (j, _), m in zip(sheets, shifts, strict=True):
            poly[j] += m
            poly[-j] -= m
        return len(set(poly)) == 1

    def extend(sheets, hits, start):
        n = len(hits)
        current = sheets[-1]
        j, parity = current
        v = velocity(current)
        for end in tips:
            if not possible(end, v, -1):
                continue
            counts[n] += 1
            if not w_zero(sheets, hits, start, end):
                continue
            zeros[n] += 1
            check(n <= 1, p, q, sheets, hits, start, end)
            if n == 0:
                check(start == end)
                # Positive real U requires a nonzero shift. Use homogeneity.
                if u_real(sheets, (1,)):
                    check(j == 0 and start[0] == "y")
            else:
                check(start[0] == end[0] == "y")
                x, y = velocity(sheets[0])
                check(abs(y) < c*abs(x) and abs(v[1]) < c*abs(v[0]))
                check(x*v[0] < 0)
                for m, k in product(range(1, 5), repeat=2):
                    check(not u_real(sheets, (m, -k)), sheets, m, k)
        if n == 4:
            return
        for sx, sy in sides:
            d = dot(v, (sx, sy))
            if d > 0:
                continue
            nxt = ((j-(-1)**parity*sx*sy) % q, 1-parity)
            scale = 2*d / (1 + 1/c**2)
            vx, vy = velocity(nxt)
            check(abs(vx - (v[0]-scale*sx)) < 1e-11)
            check(abs(vy - (v[1]-scale*sy/c)) < 1e-11)
            extend(sheets + [nxt], hits + [(sx, sy)], start)

    for sheet in product(range(q), range(2)):
        for start in tips:
            if possible(start, velocity(sheet), 1):
                extend([sheet], [], start)
    return counts, zeros


def flight_test(h, a, c, n):
    """Check diamond separation by support functions with exact rationals."""
    b, d = a*c, Q(1, n*n)
    x, y = d, b-c*d
    X, Y = 2*n-d, 2*h*(n+1)-b+c*d
    vx, vy = X-x, Y-y
    check(0 < x < a and x/a+y/b == 1)
    check(-a < X-2*n < 0 and (X-2*n)/a+(Y-2*h*(n+1))/b == -1)
    check(vx > 0 and vx/a+vy/b > 0)

    def w(r):
        return y + (r-x) * vy/vx - h*r

    check(0 < w(x) < b < w(a) < w(2*n-a) < 2*h-b < w(X) < 2*h)
    # Only these two neighboring obstacle rows per column meet 0<w<2h.
    support = max(a*abs(vy), b*abs(vx))
    checked = 0
    for m in range(n+1):
        for row in (m, m+1):
            if (m, row) in ((0, 0), (n, n+1)):
                continue
            check(abs(vx*(2*h*row-y)-vy*(2*m-x)) > support, n, m, row)
            checked += 1
    # Compare squared lengths with the predicted affine asymptotic.
    center = 2*n*(1+h*h) + h*(2*h-2*b)
    val = (vx*vx+vy*vy)*(1+h*h)
    check((center-Q(1,n))**2 < val < (center+Q(1,n))**2)
    return checked


def main():
    counts = [0]*5
    zeros = [0]*5
    angles = 0
    for q in (11, 13, 17, 19, 23, 29, 31):
        for p in range(1, q):
            if not 3*p < q < 4*p:
                continue
            tested, found = symbolic_test(p, q)
            angles += 1
            for i in range(5):
                counts[i] += tested[i]
                zeros[i] += found[i]
    print(f"{angles} angles, local words by impact count 0 through 4: {counts}")
    print(f"Words with W = 0: {zeros}")
    trials = obstacles = 0
    for shape in ((Q(2,5), Q(1,25), Q(3,2)),
                  (Q(4,9), Q(1,28), Q(4,3))):
        for n in (200, 500, 1000, 2000):
            trials += 1
            obstacles += flight_test(*shape, n)
    print(f"{trials} connecting flights, {obstacles} intermediate obstacle tests")


if __name__ == "__main__":
    main()
