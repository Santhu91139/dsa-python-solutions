class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        if p == ".*":
            return True

        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        # Handle patterns like a*, a*b*, a*b*c* matching an empty string
        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[0][j] = dp[0][j - 2]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s[i - 1] == p[j - 1] or p[j - 1] == ".":
                    dp[i][j] = dp[i - 1][j - 1]
                elif p[j - 1] == "*":
                    # Case 1: Match zero occurrences of the preceding element
                    dp[i][j] = dp[i][j - 2]
                    # Case 2: Match one or more occurrences if preceding element matches
                    if p[j - 2] == s[i - 1] or p[j - 2] == ".":
                        dp[i][j] = dp[i][j] or dp[i - 1][j]

        return dp[m][n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("aa", "a", False),
        ("aa", "a*", True),
        ("ab", ".*", True),
        ("aab", "c*a*b", True),
        ("mississippi", "mis*is*p*.", False),
    ]

    for s, p, expected in test_cases:
        result = sol.isMatch(s, p)
        status = "PASS" if result == expected else "FAIL"
        print(f"[{status}] s={s!r}, p={p!r} -> {result} (expected {expected})")