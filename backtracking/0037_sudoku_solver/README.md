# 37. Sudoku Solver

**Difficulty:** Hard  
**Topics:** Array, Hash Table, Backtracking, Matrix  
**Problem Link:** [LeetCode – Sudoku Solver](https://leetcode.com/problems/sudoku-solver/)

---

## Problem Statement

Write a program to solve a Sudoku puzzle by filling the empty cells.

A sudoku solution must satisfy all of the following rules:

1. Each of the digits `1-9` must occur exactly once in each row.
2. Each of the digits `1-9` must occur exactly once in each column.
3. Each of the digits `1-9` must occur exactly once in each of the 9 `3x3` sub-boxes of the grid.

The `'.'` character indicates empty cells. Modify `board` **in-place** instead of returning anything.

### Constraints

- `board.length == 9`
- `board[i].length == 9`
- `board[i][j]` is a digit or `'.'`.
- It is guaranteed that the input board has only **one** solution.

---

## Approach: Backtracking with Hash Sets

We solve the puzzle in-place using recursive backtracking while maintaining three arrays of sets for `O(1)` constraint lookups:

- `rows[r]`: digits currently placed in row `r`
- `cols[c]`: digits currently placed in column `c`
- `boxes[b]`: digits currently placed in 3×3 sub-box `b`, where `b = (r // 3) * 3 + (c // 3)`

### Steps

1. **Preprocess the Board:** Scan all 81 cells once. Record every empty cell `(i, j)` in `empties`, and populate `rows`, `cols`, and `boxes` with the initial digits.
2. **Backtrack Over Empty Cells:**
   - **Base Case:** When `idx == len(empties)`, every empty cell has been validly filled, so return `True`.
   - **Recursive Step:** For cell `(r, c)` in box `b`, try each digit `d` in `"123456789"`.
   - If `d` is not in `rows[r]`, `cols[c]`, or `boxes[b]`, place it on the board and add it to the three sets.
   - Recurse on `idx + 1`. If that returns `True`, propagate `True` upward to stop searching.
   - Otherwise, undo the placement (reset cell to `'.'` and remove `d` from all three sets) and try the next digit.

---

## Complexity Analysis

- **Time Complexity:** `O(9^k)` in the worst case, where `k` is the number of empty cells (`k <= 81`). In practice, the `O(1)` row, column, and sub-box checks prune invalid branches early.
- **Space Complexity:** `O(k)` for the `empties` list and recursion stack (the `rows`, `cols`, and `boxes` sets hold a fixed maximum of 81 elements each, i.e., `O(1)`).

---

## How to Run

```bash
python solution.py