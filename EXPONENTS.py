from fractions import Fraction

# Frozen scales for 5b31165d
M = Fraction(2, 1)
B0 = Fraction(39, 20)
H = Fraction(503, 300)
Q = Fraction(1, 3)
m = Fraction(2, 3)
S = Fraction(5, 3)

assert H - S == Fraction(1, 100)
assert (M + H) / 3 == Fraction(1103, 900)
assert S - (M + H) / 3 == Fraction(397, 900)
assert 2 * S + Fraction(12, 25) - H == Fraction(641, 300)
assert Fraction(641, 300) - S == Fraction(47, 100)
assert 4 * H - 3 * B0 + Fraction(1, 50) == Fraction(263, 300)
assert 2 * S + B0 - 3 * H == Fraction(19, 75)

# Bidirectional AP trivial lower bounds 3L^2 - 3L
for N, q_val, m_val in [(64, 4, 16), (216, 6, 36)]:
    L = q_val * m_val * (m_val - 1)
    print(f"N={N}: L={L}, trivial_3L2_3L={3*L*L - 3*L}")

print("All frozen-scale exponents & Gate-1 margins verified!")
