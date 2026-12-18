from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        left, right = 0, m
        half_len = (m + n + 1) // 2

        while left <= right:
            i = (left + right) // 2
            j = half_len - i

            l1 = nums1[i - 1] if i > 0 else float("-inf")
            r1 = nums1[i] if i < m else float("inf")
            l2 = nums2[j - 1] if j > 0 else float("-inf")
            r2 = nums2[j] if j < n else float("inf")

            if l1 <= r2 and l2 <= r1:
                if (m + n) % 2 == 1:
                    return float(max(l1, l2))
                return (max(l1, l2) + min(r1, r2)) / 2.0
            elif l1 > r2:
                right = i - 1
            else:
                left = i + 1

        raise ValueError("Input arrays are not valid sorted inputs.")


if __name__ == "__main__":
    solver = Solution()
    assert solver.findMedianSortedArrays([1, 3], [2]) == 2.0
    assert solver.findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    assert solver.findMedianSortedArrays([], [1]) == 1.0
    assert solver.findMedianSortedArrays([0, 0], [0, 0]) == 0.0
    print("All checks passed.")