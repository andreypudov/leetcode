# 21. Merge Two Sorted Lists
#
# You are given the heads of two sorted linked lists list1 and list2.
#
# Merge the two lists into one sorted list. The merged list must contain all the
# original nodes, with their links rearranged so that the values are in
# non-decreasing order.
#
# Return the head of the merged linked list.

from problems.core.list import ListNode


class Solution:
    def mergeTwoLists(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:
        head = ListNode(0)
        curr = head

        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        curr.next = list1 if list1 is not None else list2

        return head.next
