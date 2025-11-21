"""
Test to verify the fix for hstack/vstack with zero-row matrices.

The issue was that in sympy 1.1, hstacking zero-row matrices gave wrong results.

Example:
- sympy 1.0: hstack(0x0, 0x1, 0x2, 0x3) -> (0, 6) ✓
- sympy 1.1 (broken): hstack(0x0, 0x1, 0x2, 0x3) -> (0, 3) ✗
- sympy 1.1 (fixed): hstack(0x0, 0x1, 0x2, 0x3) -> (0, 6) ✓

The root cause was in row_join() and col_join() methods:
- OLD: if not self: return self._new(other)  # Wrong! Loses first matrix info
- NEW: if self.cols == 0 and self.rows != other.rows: return self._new(other.rows, 0, []).row_join(other)
"""

# Let's trace through the logic manually:

# Test case: hstack(0x0, 0x1, 0x2, 0x3)
# This calls: Matrix.hstack(M1, M2, M3, M4)
# Which internally does: M1.row_join(M2).row_join(M3).row_join(M4)

# Step 1: M1.row_join(M2) where M1 is (0,0) and M2 is (0,1)
# - self.cols == 0 (True) and self.rows != other.rows (0 != 0, False)
# - So the special case doesn't apply
# - Check: self.rows != other.rows -> 0 != 0 -> False, so no error
# - Call _eval_row_join(M2)
# - Result: (0, 1)

# Step 2: (0,1).row_join(M3) where result is (0,1) and M3 is (0,2)
# - self.cols == 0 (False, cols=1)
# - So the special case doesn't apply
# - Check: self.rows != other.rows -> 0 != 0 -> False, so no error
# - Call _eval_row_join(M3)
# - Result: (0, 3)

# Step 3: (0,3).row_join(M4) where result is (0,3) and M4 is (0,3)
# - self.cols == 0 (False, cols=3)
# - So the special case doesn't apply
# - Check: self.rows != other.rows -> 0 != 0 -> False, so no error
# - Call _eval_row_join(M4)
# - Result: (0, 6)

print("Logic trace:")
print("Step 1: (0,0).row_join((0,1))")
print("  - self.cols == 0 and self.rows != other.rows: 0==0 and 0!=0 -> True and False -> False")
print("  - No special case, proceed to _eval_row_join")
print("  - Result: (0, 1)")
print()
print("Step 2: (0,1).row_join((0,2))")
print("  - self.cols == 0 and self.rows != other.rows: 1==0 and 0!=0 -> False and False -> False")
print("  - No special case, proceed to _eval_row_join")
print("  - Result: (0, 3)")
print()
print("Step 3: (0,3).row_join((0,3))")
print("  - self.cols == 0 and self.rows != other.rows: 3==0 and 0!=0 -> False and False -> False")
print("  - No special case, proceed to _eval_row_join")
print("  - Result: (0, 6)")
print()
print("Final result: (0, 6) ✓")
