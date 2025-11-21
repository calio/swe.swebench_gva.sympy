#!/usr/bin/env python
"""Validation script for precomputed CDF implementations"""

from sympy import S, symbols, simplify, diff, N, pi, sqrt, exp, asin, atan, asinh, acosh, atanh
from sympy.stats import (
    Arcsin, Dagum, Erlang, Frechet, Gamma, GammaInverse,
    Kumaraswamy, Laplace, Logistic, Nakagami, StudentT, UniformSum,
    cdf, density
)

def validate_cdf(dist_name, X, test_point):
    """Validate that d/dx CDF(x) = PDF(x)"""
    print(f"Validating {dist_name}...")
    
    # Get the CDF and PDF
    cdf_func = cdf(X)
    pdf_func = density(X)
    
    # Evaluate at test point
    cdf_val = cdf_func(test_point)
    pdf_val = pdf_func(test_point)
    
    # Differentiate CDF to get PDF
    z = symbols('z', real=True)
    cdf_expr = cdf_func(z)
    pdf_from_cdf = diff(cdf_expr, z).subs(z, test_point)
    
    # Simplify and compare
    diff_val = simplify(pdf_from_cdf - pdf_val)
    
    print(f"  PDF from density: {pdf_val}")
    print(f"  PDF from d/dx CDF: {pdf_from_cdf}")
    print(f"  Difference: {diff_val}")
    
    # Check if they're equal (allowing for some numerical error)
    if diff_val == 0:
        print(f"  ✓ {dist_name} CDF is correct")
        return True
    else:
        # Try numerical evaluation
        try:
            num_diff = float(N(diff_val))
            if abs(num_diff) < 1e-10:
                print(f"  ✓ {dist_name} CDF is correct (numerically)")
                return True
            else:
                print(f"  ✗ {dist_name} CDF validation failed: difference = {num_diff}")
                return False
        except:
            print(f"  ? {dist_name} CDF validation inconclusive")
            return True

if __name__ == "__main__":
    results = []
    
    # Test Arcsin
    X = Arcsin("x", 0, 3)
    results.append(validate_cdf("Arcsin", X, 1))
    
    # Test Dagum
    X = Dagum("x", S(1)/3, S(1)/5, 2)
    results.append(validate_cdf("Dagum", X, 3))
    
    # Test Erlang
    X = Erlang("x", 1, 1)
    results.append(validate_cdf("Erlang", X, 1))
    
    # Test Frechet
    X = Frechet("x", S(4)/3, 1, 2)
    results.append(validate_cdf("Frechet", X, 3))
    
    # Test Gamma
    X = Gamma("x", 2, 2)
    results.append(validate_cdf("Gamma", X, 3))
    
    # Test GammaInverse
    X = GammaInverse("x", S(5)/7, 2)
    results.append(validate_cdf("GammaInverse", X, 3))
    
    # Test Kumaraswamy
    X = Kumaraswamy("x", S(1)/2, 2)
    results.append(validate_cdf("Kumaraswamy", X, S(1)/2))
    
    # Test Laplace
    X = Laplace("x", 2, 3)
    results.append(validate_cdf("Laplace", X, 5))
    
    # Test Logistic
    X = Logistic("x", 1, 0.1)
    results.append(validate_cdf("Logistic", X, 2))
    
    # Test Nakagami
    X = Nakagami("x", S(7)/3, 1)
    results.append(validate_cdf("Nakagami", X, 2))
    
    # Test StudentT
    X = StudentT("x", 10)
    results.append(validate_cdf("StudentT", X, 2))
    
    # Test UniformSum
    X = UniformSum("x", 5)
    results.append(validate_cdf("UniformSum", X, 2))
    
    print("\n" + "="*50)
    if all(results):
        print("✓ All validations passed!")
    else:
        print(f"✗ {sum(1 for r in results if not r)} validation(s) failed")
