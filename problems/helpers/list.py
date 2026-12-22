from problems.core.list import ListNode


class ListHelper:
    def make_list(self, array: list[int]) -> ListNode | None:
        if len(array) == 0:
            return None

        previous: ListNode | None = None

        for index in range(len(array) - 1, -1, -1):
            element = array[index]
            current = ListNode(element, previous)

            previous = current

        return previous

    def make_list_with_cycle(
        self, array: list[int], cycle_from_end_to: int
    ) -> ListNode | None:
        head = self.make_list(array)
        if not head:
            return None

        tail = head
        length = 1
        while tail.next:
            tail = tail.next
            length += 1

        if 0 <= cycle_from_end_to <= length:
            steps = length - cycle_from_end_to
            cycle_start = head
            for _ in range(steps - 1):
                assert cycle_start.next is not None
                cycle_start = cycle_start.next
            tail.next = cycle_start

        return head

    def make_list2(self, array: list[list[int]]) -> list[ListNode | None]:
        result: list[ListNode | None] = []

        for element in array:
            result.append(self.make_list(element))

        return result

    def compare_lists(self, l1: ListNode | None, l2: ListNode | None) -> bool:
        while l1 and l2:
            if l1.val != l2.val:
                return False

            l1 = l1.next
            l2 = l2.next

        return l1 == l2

    def to_string(self, head: ListNode | None) -> str:
        result = ""

        while head:
            result += str(head.val)
            head = head.next

        return result

    def print_list(self, head: ListNode | None, end: str = "\n") -> None:
        print("[", end=" ")
        while head:
            print(head.val, end=" ")
            head = head.next
        print("]", end=end)

    def print_list2(self, lists: list[ListNode | None]) -> None:
        if lists is None:
            print("[ ]")
            return

        print("[", end=" ")
        for node in lists:
            self.print_list(node, end=" ")
        print("]")
