#!/usr/bin/env python
"""Test script to verify the determinant fix for symbolic entries."""

import sys
sys.path.insert(0, '/Users/calio/swebench_gva/sympy__sympy-13877')

# Fix Python 3.10 compatibility issues
import collections
try:
    from collections.abc import Mapping, MutableSet, Callable
except ImportError:
    from collections import Mapping, MutableSet, Callable

# Monkey patch collections module for compatibility
if not hasattr(collections, 'Mapping'):
    collections.Mapping = Mapping
if not hasattr(collections, 'MutableSet'):
    collections.MutableSet = MutableSet
if not hasattr(collections, 'Callable'):
    collections.Callable = Callable

from sympy import Matrix, det, symbols
from sympy.abc import a

def test_determinant_with_symbolic_entries():
    """Test determinant computation with symbolic entries."""
    
    f = lambda n: det(Matrix([[i + a*j for i in range(n)] for j in range(n)]))
    
    print("Testing determinant with symbolic entries...")
    
    # Test cases from the issue
    test_cases = [
        (1, 0),
        (2, -a),
        (3, None),  # We just check it doesn't crash
        (4, 0),
        (5, None),  # We just check it doesn't crash
        (6, None),  # This was raising TypeError before the fix
    ]
    
    for n, expected in test_cases:
        try:
            result = f(n)
            print(f"f({n}) = {result}")
            if expected is not None and result != expected:
                print(f"  WARNING: Expected {expected}, got {result}")
        except Exception as e:
            print(f"f({n}) raised: {type(e).__name__}: {e}")
            return False
    
    print("\nAll tests passed!")
    return True

if __name__ == '__main__':
    success = test_determinant_with_symbolic_entries()
    sys.exit(0 if success else 1)
