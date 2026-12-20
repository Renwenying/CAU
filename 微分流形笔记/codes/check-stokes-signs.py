"""Exact Chapter 10 checks: face maps, boundary cancellation and simplex Stokes.

Requires SymPy and the sibling check-differential-forms.py; no numerical tolerance.
Run from any directory: python check-stokes-signs.py
"""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations, product
from math import factorial
from pathlib import Path

import sympy as s

spec = spec_from_file_location('forms', Path(__file__).with_name('check-differential-forms.py'))
forms = module_from_spec(spec)
spec.loader.exec_module(forms)


def face(p, i, u):
    if i == 0:
        return (s.Integer(1) - sum(u),) + tuple(u)
    return tuple(u[:i-1]) + (s.Integer(0),) + tuple(u[i-1:])


def integrate_simplex(f, x):
    f = s.expand(f)
    if not x:
        return f
    total = 0
    for powers, coefficient in s.Poly(f, *x).terms():
        total += coefficient * s.Rational(
            product_factorials(powers), factorial(sum(powers) + len(x)))
    return s.expand(total)


def product_factorials(powers):
    result = 1
    for a in powers:
        result *= factorial(a)
    return result


def integrate_form(a, x):
    return integrate_simplex(a.get(tuple(range(len(x))), s.Integer(0)), x)


def boundary_integral(a, x):
    p = len(x)
    u = s.symbols(f'u0:{p-1}')
    return s.expand(sum((-1)**i * integrate_form(
        forms.pull(a, x, face(p, i, u), u), u) for i in range(p+1)))


def boundary(vertices):
    return [(vertices[:i] + vertices[i+1:], (-1)**i) for i in range(len(vertices))]


def main():
    count = 0
    # Coordinate insertion compared independently with affine vertex interpolation.
    for p in range(1, 7):
        u = s.symbols(f'u0:{p-1}')
        vertices = [s.zeros(p, 1)] + [s.eye(p)[:, i] for i in range(p)]
        for i in range(p+1):
            kept = vertices[:i] + vertices[i+1:]
            affine = kept[0] + sum((u[j] * (kept[j+1] - kept[0])
                                     for j in range(p-1)), s.zeros(p, 1))
            assert all(s.expand(a-b) == 0 for a, b in zip(affine, face(p, i, u)))
            count += 1
        if p >= 2:
            z = s.symbols(f'z0:{p-2}')
            for i, j in combinations(range(p+1), 2):
                left = [a.subs(dict(zip(u, face(p-1, i, z))), simultaneous=True)
                        for a in face(p, j, u)]
                right = [a.subs(dict(zip(u, face(p-1, j-1, z))), simultaneous=True)
                         for a in face(p, i, u)]
                assert all(s.expand(a-b) == 0 for a, b in zip(left, right))
                count += 1
    # Formal boundary cancellation for every vertex order through dimension six.
    for p in range(2, 7):
        orders = list(permutations(range(p+1))) if p <= 3 else [tuple(range(p+1)), tuple(reversed(range(p+1)))]
        for vertices in orders:
            terms = Counter()
            for f, a in boundary(vertices):
                for g, b in boundary(f):
                    terms[g] += a*b
            assert all(value == 0 for value in terms.values())
            count += 1
    # Bulk integral uses an independent factorial formula for simplex moments.
    for p in range(1, 5):
        x = s.symbols(f'x0:{p}')
        assert integrate_simplex(s.Integer(1), x) == s.Rational(1, factorial(p))
        count += 1
        for powers in product(range(4), repeat=p):
            if sum(powers) > 3:
                continue
            monomial = s.prod(z**a for z, a in zip(x, powers))
            for omitted in range(p):
                index = tuple(i for i in range(p) if i != omitted)
                a = {index: monomial}
                assert s.expand(integrate_form(forms.d(a, x), x) - boundary_integral(a, x)) == 0
                count += 1
    # Nonlinear singular simplices, including a dimension-dropping map.
    u, v, w = s.symbols('u v w')
    x, y, z = s.symbols('x y z')
    cases = [((u,), (x, y), (u, u**2), {(): x**2+y}),
             ((u, v), (x, y, z), (u+v**2, v, u*v), {(1,): x**2, (0,): z}),
             ((u, v, w), (x, y, z), (u+v**2, v+w**2, w+u**2),
              {(0, 1): x*y, (1, 2): z**2}),
             ((u, v, w), (x, y), (u*v+w, u+w**2), {(0, 1): x*y})]
    for source, target, mapping, a in cases:
        pulled = forms.pull(a, target, mapping, source)
        lhs = integrate_form(forms.pull(forms.d(a, target), target, mapping, source), source)
        assert s.expand(lhs - boundary_integral(pulled, source)) == 0
        count += 1
    # Every affine vertex permutation has the expected oriented integral.
    for p in range(1, 5):
        x = s.symbols(f'x0:{p}')
        vertices = [s.zeros(p, 1)] + [s.eye(p)[:, i] for i in range(p)]
        a = {tuple(range(p)): 1 + sum(z**2 for z in x)}
        value = integrate_form(a, x)
        for order in permutations(range(p+1)):
            mapping = vertices[order[0]] + sum((x[j]*(vertices[order[j+1]]-vertices[order[0]])
                                              for j in range(p)), s.zeros(p, 1))
            sign = (-1)**sum(order[i] > order[j] for i in range(p+1) for j in range(i+1, p+1))
            assert s.expand(integrate_form(forms.pull(a, x, mapping, x), x)-sign*value) == 0
            count += 1
    # Local half-space calculation, truncated to a box with vanishing other faces.
    for n in range(2, 6):
        x = s.symbols(f'x0:{n}')
        cutoff = s.prod((1-t**2)**2 for t in x[:-1]) * (1-x[-1])**2
        b = [cutoff*(i+1+sum(t for t in x)) for i in range(n)]
        divergence = sum(s.diff(bj, t) for bj, t in zip(b, x))
        limits = [(t, -1, 1) for t in x[:-1]] + [(x[-1], 0, 1)]
        bulk = s.integrate(divergence, *limits)
        restricted = (-1)**(n-1)*s.integrate(b[-1].subs(x[-1], 0), *limits[:-1])
        assert s.simplify(bulk - (-1)**n * restricted) == 0
        count += 1
    print(f'PASS: {count} exact checks; affine faces, boundary squared, polynomial and nonlinear Stokes, reparameterization and boundary-orientation signs')


if __name__ == '__main__':
    main()
