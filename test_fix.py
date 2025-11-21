#!/usr/bin/env python3
"""Test script to verify the vector add 0 fix"""

import sys
sys.path.insert(0, '.')

# Fix the import issue for Python 3.10+
import collections
if not hasattr(collections, 'Mapping'):
    from collections.abc import Mapping, Iterable
    collections.Mapping = Mapping
    collections.Iterable = Iterable

try:
    from sympy.physics.vector import ReferenceFrame
    from sympy.vector.vector import VectorZero
    
    print("=" * 60)
    print("Testing vector add 0 fix")
    print("=" * 60)
    
    # Test 1: Basic multiplication by 0
    print("\nTest 1: 0 * N.x should return VectorZero")
    N = ReferenceFrame('N')
    result = 0 * N.x
    print(f"  0 * N.x = {result}")
    print(f"  Type: {type(result)}")
    print(f"  Is VectorZero: {isinstance(result, VectorZero)}")
    assert isinstance(result, VectorZero), f"Expected VectorZero, got {type(result)}"
    print("  ✓ PASSED")
    
    # Test 2: sum with 0 vector
    print("\nTest 2: sum([N.x, (0 * N.x)]) should work")
    try:
        result = sum([N.x, (0 * N.x)])
        print(f"  sum([N.x, (0 * N.x)]) = {result}")
        print(f"  Type: {type(result)}")
        print("  ✓ PASSED")
    except TypeError as e:
        print(f"  ✗ FAILED: {e}")
        sys.exit(1)
    
    # Test 3: Adding vector to 0 vector
    print("\nTest 3: N.x + (0 * N.x) should equal N.x")
    result = N.x + (0 * N.x)
    print(f"  N.x + (0 * N.x) = {result}")
    assert result == N.x, f"Expected N.x, got {result}"
    print("  ✓ PASSED")
    
    # Test 4: Adding 0 vector to vector
    print("\nTest 4: (0 * N.x) + N.x should equal N.x")
    result = (0 * N.x) + N.x
    print(f"  (0 * N.x) + N.x = {result}")
    assert result == N.x, f"Expected N.x, got {result}"
    print("  ✓ PASSED")
    
    # Test 5: Multiple vectors with 0
    print("\nTest 5: sum([N.x, N.y, (0 * N.z)]) should work")
    try:
        result = sum([N.x, N.y, (0 * N.z)])
        print(f"  sum([N.x, N.y, (0 * N.z)]) = {result}")
        print("  ✓ PASSED")
    except TypeError as e:
        print(f"  ✗ FAILED: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("All tests passed!")
    print("=" * 60)
    
except Exception as e:
    import traceback
    print(f"Error: {e}")
    traceback.print_exc()
    sys.exit(1)
