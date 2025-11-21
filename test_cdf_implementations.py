#!/usr/bin/env python
"""Test script for precomputed CDF implementations"""

from sympy import S, symbols, simplify, diff, N
from sympy.stats import (
    Arcsin, Dagum, Erlang, Frechet, Gamma, GammaInverse,
    Kumaraswamy, Laplace, Logistic, Nakagami, StudentT, UniformSum,
    cdf, density
)

def test_arcsin():
    print("Testing Arcsin...")
    X = Arcsin("x", 0, 3)
    result = cdf(X)(1)
    print(f"  cdf(Arcsin('x', 0, 3))(1) = {result}")
    # Should not be an unevaluated integral
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Arcsin CDF works")

def test_dagum():
    print("Testing Dagum...")
    X = Dagum("x", S(1)/3, S(1)/5, 2)
    result = cdf(X)(3)
    print(f"  cdf(Dagum('x', 1/3, 1/5, 2))(3) = {result}")
    # Should not hang and should be a simple expression
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Dagum CDF works")

def test_erlang():
    print("Testing Erlang...")
    X = Erlang("x", 1, 1)
    result = cdf(X)(1)
    print(f"  cdf(Erlang('x', 1, 1))(1) = {result}")
    # Should not be an unevaluated integral
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Erlang CDF works")

def test_frechet():
    print("Testing Frechet...")
    X = Frechet("x", S(4)/3, 1, 2)
    result = cdf(X)(3)
    print(f"  cdf(Frechet('x', 4/3, 1, 2))(3) = {result}")
    # Should not hang and should be a simple expression
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Frechet CDF works")

def test_gamma():
    print("Testing Gamma...")
    X = Gamma("x", 0.1, 2)
    result = cdf(X)(3)
    print(f"  cdf(Gamma('x', 0.1, 2))(3) = {result}")
    # Should not be half-evaluated
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Gamma CDF works")

def test_gamma_inverse():
    print("Testing GammaInverse...")
    X = GammaInverse("x", S(5)/7, 2)
    result = cdf(X)(3)
    print(f"  cdf(GammaInverse('x', 5/7, 2))(3) = {result}")
    # Should not hang and should use uppergamma
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ GammaInverse CDF works")

def test_kumaraswamy():
    print("Testing Kumaraswamy...")
    X = Kumaraswamy("x", S(1)/123, 5)
    result = cdf(X)(S(1)/3)
    print(f"  cdf(Kumaraswamy('x', 1/123, 5))(1/3) = {result}")
    # Should not hang and should be a simple expression
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Kumaraswamy CDF works")

def test_laplace():
    print("Testing Laplace...")
    X = Laplace("x", 2, 3)
    result = cdf(X)(5)
    print(f"  cdf(Laplace('x', 2, 3))(5) = {result}")
    # Should not be an unevaluated integral
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Laplace CDF works")

def test_logistic():
    print("Testing Logistic...")
    X = Logistic("x", 1, 0.1)
    result = cdf(X)(2)
    print(f"  cdf(Logistic('x', 1, 0.1))(2) = {result}")
    # Should not throw an exception and should be a simple expression
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Logistic CDF works")

def test_nakagami():
    print("Testing Nakagami...")
    X = Nakagami("x", S(7)/3, 1)
    result = cdf(X)(2)
    print(f"  cdf(Nakagami('x', 7/3, 1))(2) = {result}")
    # Should not hang and should use gamma functions
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ Nakagami CDF works")

def test_student_t():
    print("Testing StudentT...")
    X = StudentT("x", 10)
    result = cdf(X)(2)
    print(f"  cdf(StudentT('x', 10))(2) = {result}")
    # Should not hang and should be a simple expression
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ StudentT CDF works")

def test_uniform_sum():
    print("Testing UniformSum...")
    X = UniformSum("x", 5)
    result = cdf(X)(2)
    print(f"  cdf(UniformSum('x', 5))(2) = {result}")
    # Should not hang and should be a simple expression
    assert "Integral" not in str(result), f"Got unevaluated integral: {result}"
    print("  ✓ UniformSum CDF works")

if __name__ == "__main__":
    try:
        test_arcsin()
        test_dagum()
        test_erlang()
        test_frechet()
        test_gamma()
        test_gamma_inverse()
        test_kumaraswamy()
        test_laplace()
        test_logistic()
        test_nakagami()
        test_student_t()
        test_uniform_sum()
        print("\n✓ All tests passed!")
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
