"""Exact finite-dimensional checks for Chapter 7; standard Python only.

Run: python codes/check-exterior-signs.py
These checks supplement, and do not replace, the proofs in the notes.
"""
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def add(*terms):
    out = {}
    for term in terms:
        for key, value in term.items():
            out[key] = out.get(key, 0) + value
    return {key: value for key, value in out.items() if value}


def scale(a, value):
    return {key: a * v for key, v in value.items() if a * v}


def wedge(a, b):
    terms = []
    for i, ai in a.items():
        for j, bj in b.items():
            if set(i) & set(j):
                continue
            sign = (-1) ** sum(x > y for x in i for y in j)
            terms.append({tuple(sorted(i + j)): sign * ai * bj})
    return add(*terms)


def contract(u, a):
    return add(*({i[:j] + i[j+1:]: (-1)**j * u[index] * value}
                 for i, value in a.items() for j, index in enumerate(i)))


def det(rows):
    n = len(rows)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
               * product(rows[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def product(values):
    result = 1
    for value in values:
        result *= value
    return result


def evaluate(a, vectors):
    return sum(value * det([[v[index] for v in vectors] for index in i])
               for i, value in a.items())


def main():
    n = 5
    indices = [i for k in range(n+1) for i in combinations(range(n), k)]
    u, v = (2, -1, 3, 0, 1), (-2, 4, 1, 3, 0)
    checks = 0
    for i in indices:
        a = {i: 1}
        assert contract(u, contract(u, a)) == {}
        assert add(contract(u, contract(v, a)), contract(v, contract(u, a))) == {}
        for j in indices:
            b = {j: 1}
            assert contract(u, wedge(a, b)) == add(
                wedge(contract(u, a), b), scale((-1)**len(i), wedge(a, contract(u, b))))
            assert wedge(a, b) == scale((-1)**(len(i)*len(j)), wedge(b, a))
            checks += 2
    # Check transpose insertion directly with independent determinant evaluation.
    for i in indices:
        if not i:
            continue
        vectors = [tuple((r+2)*(c+1) + (r == c) for c in range(n))
                   for r in range(len(i)-1)]
        assert evaluate(contract(u, {i: 1}), vectors) == evaluate({i: 1}, [u] + vectors)
    # The normalized alternation formula for p=q=2 must have coefficient 6.
    vectors = [(2, 1, 0, 3, -1), (1, -2, 4, 0, 2),
               (0, 3, 1, -1, 1), (1, 0, 2, 1, 4)]
    a, b = {(0, 2): 1}, {(1, 3): 1}
    full_sum = 0
    for p in permutations(range(4)):
        sign = (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
        full_sum += sign * evaluate(a, [vectors[p[0]], vectors[p[1]]]) \
            * evaluate(b, [vectors[p[2]], vectors[p[3]]])
    normalized_alt = Fraction(full_sum, factorial(4))
    assert evaluate(wedge(a, b), vectors) == 6 * normalized_alt
    omega = {(0, 1): 1, (2, 3): 1}
    assert wedge(omega, omega) == {(0, 1, 2, 3): 2}
    print(f'PASS: {checks} basis identities; transpose/Laplace insertion; Alt factorial; nonsimple 2-vector')


if __name__ == '__main__':
    main()
