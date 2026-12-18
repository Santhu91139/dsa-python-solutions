# Binary Search

Solutions and notes for binary search problems in Python—covering classic index search, monotonic predicates, and partition-based search.

## What to Look For
- **Invariant & search space:** Clearly defining `left`, `right`, and the midpoint condition before writing the loop
- **Boundary safety:** Handling empty slices, duplicate values, and sentinel bounds (`-inf` / `inf`)
- **Trade-offs:** Comparing brute-force or linear scans against logarithmic partition approaches

## Problems

| # | Problem | Technique | Time | Space | Folder |
| --- | --- | --- | --- | --- | --- |
| 0004 | Median of Two Sorted Arrays | Partition binary search | $O(\log(\min(m, n)))$ | $O(1)$ | [0004_median_of_two_sorted_arrays](./0004_median_of_two_sorted_arrays/) |