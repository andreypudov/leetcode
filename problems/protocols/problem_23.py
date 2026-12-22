from typing import Protocol

from problems.core.list import ListNode


class Solution(Protocol):
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        pass
