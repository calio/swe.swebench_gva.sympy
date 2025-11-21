import sys
sys.path.insert(0, '/Users/calio/swebench_gva/sympy__sympy-13757')

# Fix the import issue
import collections.abc
collections.Mapping = collections.abc.Mapping

from sympy import Poly, symbols
x = symbols('x')

print("Testing Poly multiplication:")
print("Poly(x)*x =", Poly(x)*x)
print("x*Poly(x) =", x*Poly(x))
print()
print("Expected: Both should return Poly(x**2, x, domain='ZZ')")
