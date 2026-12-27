"""Independent arithmetic checks for the attached certificate, Python 3.9+.

Does not integrate the flow or establish the 201 dynamical coverings.
Run the official checker separately. See README.md.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

DIGEST = '2ea1ce727b503f56ab70681045a56a2f6033dedd2b73611beeadbdde42c02b05'
ENERGY = Q(11512563, 250000000)
ROOT = Path(__file__).resolve().parent


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def determinant(a, b):
    return a[0]*b[1] - a[1]*b[0]


def separate(a, b):
    """Find a strict separating axis for two closed parallelograms."""
    offset = tuple(x-y for x, y in zip(a[0], b[0]))
    sides = a[1:] + b[1:]
    for k in (0, 1):
        if abs(offset[k]) > sum(abs(v[k]) for v in sides):
            return True
    for v in sides:
        if abs(determinant(v, offset)) > sum(abs(determinant(v, w)) for w in sides):
            return True
    return False


def check_geometry(data):
    boxes = []
    highest = None
    for item in data['hsets']:
        c, u, s = [tuple(map(Q, item[k])) for k in ('center', 'u', 's')]
        require(determinant(u, s) != 0, 'singular region')
        r, t = (abs(u[k]) + abs(s[k]) for k in range(2))
        ymax = abs(c[0]) + r
        pmax = abs(c[1]) + t
        # A lower bound for p_x squared on the whole bounding rectangle.
        floor = 2*ENERGY - ymax**2 - pmax**2 + 2*(c[0]-r)**3/3
        require(ymax < 1 and floor > 0, 'section domain not established')
        upper = c[1] + t
        highest = upper if highest is None else max(highest, upper)
        boxes.append((c, u, s))
    require(highest < -Q('0.00000042196'), 'sign bound failed')
    require(all(separate(a, b) for a, b in combinations(boxes, 2)), 'overlap')
    print('Exact static checks passed for 200 regions and 19900 pairs.')
    print('Maximum p_y =', highest)


def check_graph(data):
    names = [q['name'] for q in data['hsets']]
    require(len(names) == 200 and set(names) == set(map(str, range(200))), 'vertices')
    edges = {(str(i), str(i+1)) for i in range(199)} | {('199','0'), ('199','1')}
    listed = data['coverings']
    require(len(listed) == 201 and set(map(tuple, listed)) == edges, 'graph')
    # Positive counts of both loop types give a primitive
    # two-block word. Verify one complete set of consecutive residues.
    for n in range(39801, 39801+199):
        b = (n-1) % 199 + 1
        a, rem = divmod(n - 200*b, 199)
        require(rem == 0 and a > 0 and b > 0, 'mixed-loop decomposition')
    require(all((39800-200*b) % 199 for b in range(1,199)), 'threshold')
    print('Graph verified. Positive 199a + 200b decompositions checked on 199 residues.')


def check_entropy():
    # The polynomial is increasing above 1. These values straddle its root.
    lo, hi = Q('1.003480472348068452'), Q('1.003480472348068453')
    require(lo**200 - lo - 1 < 0 < hi**200 - hi - 1, 'root bracket')

    def bounds(x):
        t = (x-1)/(x+1)
        partial = 2*sum(t**k / k for k in (1,3,5,7,9))
        return partial, partial + 2*t**11/(11*(1-t*t))

    require(bounds(lo)[0] > Q('0.003474429521387210'), 'log lower')
    require(bounds(hi)[1] < Q('0.003474429521387212'), 'log upper')
    print('0.003474429521387210 < log(rho) < 0.003474429521387212')


def main():
    raw = (ROOT/'submission'/'certificate.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DIGEST, 'unexpected certificate')
    data = json.loads(raw, parse_float=Q)
    require(Q(data['E']) == ENERGY, 'energy mismatch')
    require(Q(18421099,400000000)-ENERGY == Q(4991,2000000000), 'comparison')
    print('E =', ENERGY)
    check_graph(data)
    check_geometry(data)
    check_entropy()
    print('The dynamical step requires the external covering checker.')


if __name__ == '__main__':
    main()
