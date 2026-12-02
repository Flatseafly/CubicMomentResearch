"""Small exact checks for the Atlas D8 report. Python 3, standard library only."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import factorial, gcd, prod


def value(coefficients, x):
    a, b, c, e = coefficients
    return ((a * x + b) * x + c) * x + e


def derivative(coefficients, x):
    a, b, c, _ = coefficients
    return (3 * a * x + 2 * b) * x + c


def maximal_congruence_classes(residues, p, k):
    """Merge all complete sets of siblings, independently of polynomial recursion."""
    level = set(residues)
    answer = []
    for power in range(k, 0, -1):
        parent_modulus = p ** (power - 1)
        counts = Counter(r % parent_modulus for r in level)
        parents = {r for r, count in counts.items() if count == p}
        answer.extend((r, parent_modulus * p) for r in sorted(level)
                      if r % parent_modulus not in parents)
        level = parents
    answer.extend((r, 1) for r in sorted(level))
    return answer


def check_congruences():
    polys = [(1, 0, 0, 0), (1, -3, 3, -1), (1, 0, -3, 2),
             (6, 6, 12, 18), (-2, 5, -3, 8), (9, 6, 4, -5)]
    fibers = nonempty = singular = largest = 0
    for p, max_k in [(2, 8), (3, 5), (5, 3), (7, 3)]:
        for k in range(1, max_k + 1):
            q = p ** k
            for poly in polys:
                groups = defaultdict(set)
                for x in range(q):
                    groups[value(poly, x) % q].add(x)
                for y in range(q):
                    roots = groups[y]
                    balls = maximal_congruence_classes(roots, p, k)
                    rebuilt = {x for r, d in balls for x in range(r, q, d)}
                    assert rebuilt == roots
                    assert len(balls) <= 3
                    largest = max(largest, len(balls))
                    for r, d in balls:
                        assert 6 * poly[0] * d**3 % q == 0
                        for x in range(r, q, d):
                            assert (6 * d * derivative(poly, x)) % q == 0
                    fibers += 1
                    nonempty += bool(roots)
                    singular += any(derivative(poly, x) % p == 0 for x in roots)
    print(f"prime-power fibers={fibers} nonempty={nonempty} "
          f"with_singular_root={singular} largest_exact_cover={largest}")


def check_progressions():
    # Compute both moments from four-element multisets and restore all orderings.
    cases = [((1, 0, 0, 0), 1, 1, 12),
             ((3, 0, 0, 1), 4, 44, 11),
             ((-1, 30, -300, 4), 10, 13, 10),
             ((2, -7, 3, 9), 2, 9, 11)]
    for poly, r, d, h in cases:
        d_star = d // gcd(d, derivative(poly, r))
        histograms = defaultdict(Counter)
        for block in combinations_with_replacement(range(h), 4):
            multiplicity = 24 // prod(factorial(n) for n in Counter(block).values())
            t = sum(value(poly, r + d * j) for j in block)
            histograms[t][sum(block)] += multiplicity
        complete = sum(sum(row.values())**2 for row in histograms.values())
        joint = sum(v**2 for row in histograms.values() for v in row.values())
        differences = {s - t for row in histograms.values() for s in row for t in row}
        assert all(delta % d_star == 0 for delta in differences)
        assert complete <= (1 + 2 * (4 * (h - 1) // d_star)) * joint
        print(f"progression P={poly} r={r} d={d} H={h} d_star={d_star} "
              f"E4={complete} J4={joint} linear_differences={sorted(differences)}")


def positive_divisors(n):
    small = 1
    while small * small <= n:
        if n % small == 0:
            yield small
            if small * small != n:
                yield n // small
        small += 1


def check_cover_accounting():
    # Signed values and repeated polynomial values test both exceptions in (8).
    endpoints = list(range(1, 15))
    values = {x: (x - 5)**3 - (x - 5) for x in endpoints}
    valid_pairs = [(x, y) for x, y in combinations(endpoints, 2)
                   if values[x] != values[y]]
    divisors = {pair: set(positive_divisors(abs(values[pair[0]] - values[pair[1]])))
                for pair in valid_pairs}
    moduli = set().union(*divisors.values())
    for width in [8, 73, 400]:
        cells = defaultdict(set)
        for q in moduli:
            for x, v in values.items():
                j, residue = divmod(v, q)
                block = j // width
                cells[q, residue, block].add(x)
                cells[q, residue, block - 1].add(x)
        large = [b for b in cells.values() if len(b) >= 8]
        for (x, y), ds in divisors.items():
            incidence = sum(x in b and y in b for b in large)
            assert incidence <= 2 * len(ds)
        compressed = 0
        for eight in combinations(endpoints, 8):
            eight_values = [values[x] for x in eight]
            q = gcd_differences(eight_values)
            if max(eight_values) - min(eight_values) <= q * width:
                residue = min(eight_values) % q
                block = (min(eight_values) // q) // width
                assert set(eight) <= cells[q, residue, block]
                compressed += 1
        print(f"value-cover width={width} eight_point_sets_covered={compressed} "
              f"large_cells={len(large)} distinct_value_pairs={len(valid_pairs)}")


def gcd_differences(xs):
    first = xs[0]
    return gcd(*(x - first for x in xs[1:]))


def pair_sums(xs, power):
    return {a**power + b**power for a, b in combinations(xs, 2)}


def check_two_scales():
    for k in [13, 23, 41]:
        ds = [k * i + 1 for i in range(k, 2 * k)]
        legal = primitive = 0
        primitive_widths = []
        for a, b in combinations(ds, 2):
            x = (3*a, 4*a, 5*a, 6*b)
            y = (6*a, 3*b, 4*b, 5*b)
            z = x + y
            vz = tuple(3*t**3 + 1 for t in z)
            assert len(set(z)) == 8 and sum(vz[:4]) == sum(vz[4:])
            assert sum(x) - sum(y) == 6 * (a - b)
            assert sum(vz[:3]) % 3 == 0 and all(v % 3 == 1 for v in vz)
            common = gcd(a, b)
            assert gcd_differences(z) == common
            assert gcd_differences(vz) == 3 * common**3
            if any(pair_sums(x, r) & pair_sums(y, r) for r in [1, 2, 3]):
                continue
            legal += 1
            if common == 1:
                primitive += 1
                primitive_widths.append(((max(z) - min(z)) // common,
                                         (max(vz) - min(vz)) // (3 * common**3)))
        assert primitive_widths
        min_input = min(w[0] for w in primitive_widths)
        min_value = min(w[1] for w in primitive_widths)
        assert min_input >= 3 * k**2 and min_value >= 189 * k**6
        print(f"two-scale K={k} unordered_pairs={k*(k-1)//2} "
              f"legal_templates={legal} primitive_legal={primitive} "
              f"min_input_width={min_input} min_value_width={min_value}")


if __name__ == "__main__":
    check_congruences()
    check_progressions()
    check_cover_accounting()
    check_two_scales()
    print("PASS (finite algebraic and counting checks only)")
