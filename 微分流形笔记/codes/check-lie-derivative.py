"""Exact Chapter 9 identities, checked against two explicit flows (SymPy).

Uses the exterior-form operations of check-differential-forms.py, while
Lie derivatives are independently differentiated from actual flow pullbacks.
"""
import importlib.util
from pathlib import Path
from itertools import combinations
import sympy as s

spec = importlib.util.spec_from_file_location('forms', Path(__file__).with_name('check-differential-forms.py'))
forms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(forms)


def interior(a, vector):
    out = {}
    for index, coefficient in a.items():
        for j, coordinate in enumerate(index):
            key = index[:j] + index[j+1:]
            out[key] = out.get(key, 0) + (-1)**j * coefficient * vector[coordinate]
    return forms.clean(out)


def main():
    x, y, t = s.symbols('x y t')
    coords = (x, y)
    d = lambda a: forms.d(a, coords)
    samples = []
    degrees = []
    for k in range(3):
        for c in (1, 2):
            samples.append({i: (j+c)*x**2*y + c*y**2 + x
                            for j, i in enumerate(combinations(range(2), k))})
            degrees.append(k)
    count = 0
    for vector, flow in [((y, 0), (x+t*y, y)), ((x, -y), (s.exp(t)*x, s.exp(-t)*y))]:
        def lie(a):
            pulled = forms.pull(a, coords, flow, coords)
            return forms.clean({i: s.diff(v, t).subs(t, 0) for i, v in pulled.items()})

        def cartan(a, field=vector):
            return forms.add(d(interior(a, field)), interior(d(a), field))

        other = (x*y, x+y**2)
        comm = forms.bracket(vector, other, coords)
        j = s.Matrix(flow).jacobian(coords)
        other_at_flow = s.Matrix(other).subs(dict(zip(coords, flow)), simultaneous=True)
        returned = j.inv()*other_at_flow
        computed = returned.diff(t).subs(t, 0)
        assert list(map(s.expand, computed)) == list(comm)
        count += 1
        matrix = s.Matrix([[x**2, y], [x*y, 1+x]])
        at_flow = matrix.subs(dict(zip(coords, flow)), simultaneous=True)
        actual = (j.inv()*at_flow*j).diff(t).subs(t, 0)
        dx = s.Matrix(vector).jacobian(coords)
        expected = matrix.applyfunc(lambda v: forms.act(vector, v, coords)) - dx*matrix + matrix*dx
        assert all(s.expand(v) == 0 for v in actual-expected)
        count += 1
        for a, k in zip(samples, degrees):
            assert lie(a) == cartan(a)
            assert lie(d(a)) == d(lie(a))
            assert interior(interior(a, vector), vector) == {}
            assert forms.add(interior(interior(a, other), vector), interior(interior(a, vector), other)) == {}
            assert forms.add(lie(interior(a, other)), forms.scale(-1, interior(lie(a), other))) == interior(a, comm)
            count += 5
            fields = [other, (1+y, x**2)][:k]
            left = forms.act(vector, forms.evaluate(a, fields), coords)
            right = forms.evaluate(lie(a), fields)
            for slot in range(k):
                changed = list(fields)
                changed[slot] = forms.bracket(vector, fields[slot], coords)
                right += forms.evaluate(a, changed)
            assert s.expand(left-right) == 0
            count += 1
            for b in samples:
                assert lie(forms.wedge(a, b)) == forms.add(forms.wedge(lie(a), b), forms.wedge(a, lie(b)))
                assert interior(forms.wedge(a, b), vector) == forms.add(forms.wedge(interior(a, vector), b), forms.scale((-1)**k, forms.wedge(a, interior(b, vector))))
                count += 2
    # A composition alone fails Leibniz: d i_{partial_x}(x dx) = dx.
    product = {(0,): x}
    assert d(interior(product, (1, 0))) == {(0,): s.Integer(1)}
    assert d(interior({(): x}, (1, 0))) == {}
    assert d(interior({(0,): s.Integer(1)}, (1, 0))) == {}
    print(f'PASS: {count} flow-based identities; vector/tensor signs; Cartan, commutation, evaluation and antiderivation; composition counterexample')


if __name__ == '__main__':
    main()
