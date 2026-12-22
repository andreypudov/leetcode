from typing import Protocol

from problems.core.list import ListNode


class Solution(Protocol):
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        pass
