# 42. Trapping Rain Water
#
# Given n non-negative integers representing an elevation map where the width
# of each bar is 1, compute how much water it can trap after raining.


class Solution:
    def trap(self, height: list[int]) -> int:
        summit = max(height)
        volume = 0
        length = len(height)

        for level in range(summit):
            bars = [1 if bar > level else 0 for bar in height]
            left = -1
            right = -1

            for bar in range(length):
                if bars[bar] != 0:
                    if left == -1:
                        left = bar
                    right = bar

            volume += bars[left : right + 1].count(0)

        return volume
