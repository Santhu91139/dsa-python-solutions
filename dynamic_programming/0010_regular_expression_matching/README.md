# 10. Regular Expression Matching

**Difficulty:** Hard  
**Topics:** String, Dynamic Programming, Recursion  
**Problem Link:** [LeetCode – Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/)  
**Submission:** [View Submission](https://leetcode.com/problems/regular-expression-matching/submissions/2195836057/)

---

## Problem Statement

Given an input string `s` and a pattern `p`, implement regular expression matching with support for `.` and `*` where:

- `.` matches any single character.
- `*` matches zero or more of the preceding element.

Return a boolean indicating whether the matching covers the **entire** input string (not partial).

### Examples

**Example 1:**
```text
Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".

**Example 2:**
Input: s = "aa", p = "a*"
Output: true
Explanation: '*' means zero or more of the preceding element, 'a'. Repeating 'a' once produces "aa".

### Approach: Bottom-Up Dynamic Programming
We use a 2D boolean DP table dp of size (m + 1) x (n + 1), where m = len(s) and n = len(p):

State Definition: dp[i][j] is True if the prefix s[:i] matches the pattern prefix p[:j], and False otherwise.

Early Exit: If p == '.*', it matches any string, so return True immediately.

** Base Cases: **

dp[0][0] = True (an empty string matches an empty pattern).

For patterns like a*, a*b*, etc. matching an empty string: whenever p[j - 1] == '*', we can treat the preceding character and * as zero occurrences, so dp[0][j] = dp[0][j - 2].

** Transitions: **

Direct match or wildcard (.): If s[i - 1] == p[j - 1] or p[j - 1] == '.', inherit the previous diagonal state:
dp[i][j] = dp[i - 1][j - 1]

** Kleene star (*): **

Zero occurrences: Ignore the x* pair: dp[i][j] = dp[i][j - 2].

One or more occurrences: If the preceding pattern character matches s[i - 1] (or is .), consume one character from s while keeping the x* pattern active: dp[i][j] = dp[i][j] or dp[i - 1][j].

** Complexity Analysis **
Time Complexity: O(m * n) — Each cell in the (m + 1) x (n + 1) DP table is computed in constant time.

Space Complexity: O(m * n) — To store the 2D DP table.