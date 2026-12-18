# 0004. Median of Two Sorted Arrays

- **Difficulty:** Hard
- **Pattern:** Binary Search on Partition
- **Link:** https://leetcode.com/problems/median-of-two-sorted-arrays/description/

## Approach Comparison

| Approach                   | Time Complexity       | Space Complexity | Notes |
| -------------------------- | --------------------- | ---------------- | ----- |
| Merge & Sort               | O((m + n) log(m + n)) | O(m + n)         | Ignores that inputs are already sorted |
| Two-Pointer Merge          | O(m + n)              | O(1)             | Faster than sorting, still linear |
| Binary Search on Partition | O(log(min(m, n)))     | O(1)             | Optimal partition cut with sentinel bounds |

## Key Edge Cases
- **Empty / shorter array first:** Swap 'nums1' and 'nums2' so 'j = half_len - i' stays valid.
- **Boundary cuts ('i == 0', 'j == 0', 'i == m', 'j == n'):** Use '-inf' and 'inf' for out-of-range neighbors.
- **Odd vs. even total length:** Return 'float(max(l1, l2))' for odd, '(max(l1, l2) + min(r1, r2)) / 2.0' for even.

## Run Tests
python solution.py