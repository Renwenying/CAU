"""Exact polynomial checks for Chapter 8 (requires SymPy).

Run from any directory: python check-differential-forms.py
Checks graded Leibniz, d^2, pullback naturality, composition,
the bracket correction in the vector-field formula, and tensor changes.
"""
from itertools import combinations, permutations
import sympy as s


def clean(a):
    return {i: s.expand(v) for i, v in a.items() if s.expand(v) != 0}


def add(a, b):
    out = dict(a)
    for i, v in b.items():
        out[i] = out.get(i, 0) + v
    return clean(out)


def scale(c, a):
    return clean({i: c * v for i, v in a.items()})


def wedge(a, b):
    out = {}
    for i, u in a.items():
        for j, v in b.items():
            if set(i) & set(j):
                continue
            sign = (-1) ** sum(x > y for x in i for y in j)
            k = tuple(sorted(i + j))
            out[k] = out.get(k, 0) + sign * u * v
    return clean(out)


def d(a, coords):
    out = {}
    for i, v in a.items():
        for j, x in enumerate(coords):
            out = add(out, wedge({(j,): s.diff(v, x)}, {i: 1}))
    return out


def pull(a, target, mapping, source):
    out = {}
    for i, v in a.items():
        term = {(): v.subs(dict(zip(target, mapping)), simultaneous=True)}
        for j in i:
            term = wedge(term, d({(): mapping[j]}, source))
        out = add(out, term)
    return out


def evaluate(a, fields):
    if not fields:
        return a.get((), s.Integer(0))
    return s.expand(sum(v * s.Matrix([[x[j] for x in fields] for j in i]).det()
                        for i, v in a.items()))


def act(x, f, coords):
    return s.expand(sum(c * s.diff(f, z) for c, z in zip(x, coords)))


def bracket(x, y, coords):
    return tuple(act(x, b, coords) - act(y, a, coords) for a, b in zip(x, y))


def koszul(a, fields, coords):
    value = 0
    for i, x in enumerate(fields):
        rest = fields[:i] + fields[i + 1:]
        value += (-1) ** i * act(x, evaluate(a, rest), coords)
    for i, j in combinations(range(len(fields)), 2):
        rest = [x for k, x in enumerate(fields) if k not in (i, j)]
        value += (-1) ** (i + j) * evaluate(a, [bracket(fields[i], fields[j], coords)] + rest)
    return s.expand(value)


def main():
    x, y, z = coords = s.symbols('x y z')
    forms = []
    for k in range(4):
        forms.append({i: (j + 1) * x**2 * y + (j + 2) * y * z**2 + z
                      for j, i in enumerate(combinations(range(3), k))})
    checks = 0
    for k, a in enumerate(forms):
        assert d(d(a, coords), coords) == {}
        checks += 1
        for b in forms:
            assert d(wedge(a, b), coords) == add(wedge(d(a, coords), b),
                                                 scale((-1)**k, wedge(a, d(b, coords))))
            checks += 1
    u, v = source = s.symbols('u v')
    mapping = (u**2 + v, u*v, v**2 + u)
    for a in forms:
        assert d(pull(a, coords, mapping, source), source) == pull(d(a, coords), coords, mapping, source)
        checks += 1
    t, w = small = s.symbols('t w')
    before = (t + w**2, t*w)
    composed = tuple(f.subs(dict(zip(source, before)), simultaneous=True) for f in mapping)
    for a in forms:
        assert pull(pull(a, coords, mapping, source), source, before, small) == pull(a, coords, composed, small)
        checks += 1
    fields = [(1, x, 0), (0, y, x*z), (z, 1, y)]
    for k, a in enumerate(forms[:3]):
        for inputs in permutations(fields, k + 1):
            assert evaluate(d(a, coords), list(inputs)) == koszul(a, list(inputs), coords)
            checks += 1
    a = {(1,): s.Integer(1)}
    bad = act((1, 0, 0), x, coords)
    assert bad == 1 and koszul(a, [(1, 0, 0), (0, x, 0)], coords) == 0
    j = s.Matrix([[2, 0], [0, 1]])
    matrix = s.Matrix([[0, 1], [0, 0]])
    assert j * matrix * j.inv() == s.Matrix([[0, 2], [0, 0]])
    # Covector exterior components use inverse minors; vectors use forward minors.
    assert j.inv().det() == s.Rational(1, 2) and j.det() == 2
    print(f'PASS: {checks} exact polynomial identities; bracket counterexample; tensor and exterior transitions')


if __name__ == '__main__':
    main()
