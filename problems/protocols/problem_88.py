from typing import Protocol


class Solution(Protocol):
    def merge(
        self, nums1: list[int], m: int, nums2: list[int], n: int
    ) -> None: ...
