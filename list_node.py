from __future__ import annotations
from typing import Any, Iterable, Optional


class ListNode:
    """
    Advanced Singly Linked List Node
    --------------------------------
    Digunakan untuk kebutuhan:
    - Merge Sort Linked List
    - Pointer Manipulation
    - Fast-Slow Traversal
    - Heap / Tree Utility Support

    Features:
    - Iterable conversion
    - Pretty visualization
    - Length utility
    - Tail detection
    - Append chaining
    - Safe traversal
    - Debug-friendly representation
    """

    def __init__(self, data: Any, next: Optional["ListNode"] = None):
        self.data = data
        self.next = next

    # =========================================================
    # REPRESENTATION
    # =========================================================

    def __repr__(self) -> str:
        return f"ListNode(data={self.data})"

    def __str__(self) -> str:
        return self.visualize()

    # =========================================================
    # ITERATION SUPPORT
    # =========================================================

    def __iter__(self):
        current = self
        visited = set()

        while current:
            # Proteksi infinite loop (cycle detection ringan)
            if id(current) in visited:
                raise RuntimeError("Cycle detected in linked list.")

            visited.add(id(current))

            yield current.data
            current = current.next

    # =========================================================
    # BASIC UTILITIES
    # =========================================================

    def append(self, data: Any) -> "ListNode":
        """
        Menambahkan node di akhir linked list.
        Return self agar bisa chaining.
        """

        current = self

        while current.next:
            current = current.next

        current.next = ListNode(data)

        return self

    def tail(self) -> "ListNode":
        """
        Mengembalikan node terakhir.
        """

        current = self

        while current.next:
            current = current.next

        return current

    def length(self) -> int:
        """
        Menghitung panjang linked list.
        """

        count = 0
        current = self

        while current:
            count += 1
            current = current.next

        return count

    def to_list(self) -> list:
        """
        Convert linked list -> Python list
        """

        return [item for item in self]

    # =========================================================
    # VISUALIZATION
    # =========================================================

    def visualize(self) -> str:
        """
        Visualisasi linked list yang lebih menarik.
        """

        elements = []
        current = self

        visited = set()

        while current:
            if id(current) in visited:
                elements.append("(CYCLE)")
                break

            visited.add(id(current))

            elements.append(str(current.data))
            current = current.next

        elements.append("None")

        return " -> ".join(elements)

    # =========================================================
    # SEARCH UTILITIES
    # =========================================================

    def contains(self, target: Any) -> bool:
        """
        Mengecek apakah value ada di linked list.
        """

        current = self

        while current:
            if current.data == target:
                return True

            current = current.next

        return False

    def index_of(self, target: Any) -> int:
        """
        Mengembalikan index pertama dari target.
        """

        current = self
        index = 0

        while current:
            if current.data == target:
                return index

            current = current.next
            index += 1

        return -1

    # =========================================================
    # ADVANCED UTILITIES
    # =========================================================

    def reverse(self) -> "ListNode":
        """
        Membalik linked list secara in-place.
        """

        prev = None
        current = self

        while current:
            nxt = current.next
            current.next = prev

            prev = current
            current = nxt

        return prev

    def clone(self) -> "ListNode":
        """
        Deep copy linked list.
        """

        dummy = ListNode(0)
        tail = dummy

        current = self

        while current:
            tail.next = ListNode(current.data)

            tail = tail.next
            current = current.next

        return dummy.next

    # =========================================================
    # STATIC HELPERS
    # =========================================================

    @staticmethod
    def from_iterable(values: Iterable[Any]) -> Optional["ListNode"]:
        """
        Membuat linked list dari iterable.
        """

        values = list(values)

        if not values:
            return None

        head = ListNode(values[0])
        current = head

        for value in values[1:]:
            current.next = ListNode(value)
            current = current.next

        return head

    @staticmethod
    def print(head: Optional["ListNode"]) -> None:
        """
        Pretty print linked list.
        """

        if head is None:
            print("Empty Linked List")
            return

        print(head.visualize())


# =========================================================
# SIMPLE DEMO / TESTING
# =========================================================

if __name__ == "__main__":

    print("=" * 60)
    print(" ADVANCED LINKED LIST NODE DEMO ")
    print("=" * 60)

    linked_list = ListNode.from_iterable([10, 20, 30, 40, 50])

    print("\n[ Linked List Visualization ]")
    print(linked_list)

    print("\n[ Convert To Python List ]")
    print(linked_list.to_list())

    print("\n[ Length ]")
    print(linked_list.length())

    print("\n[ Contains 30 ? ]")
    print(linked_list.contains(30))

    print("\n[ Index Of 40 ]")
    print(linked_list.index_of(40))

    print("\n[ Append 60 ]")
    linked_list.append(60)
    print(linked_list)

    print("\n[ Reverse Linked List ]")
    reversed_list = linked_list.reverse()
    print(reversed_list)

    print("\n[ Clone Linked List ]")
    cloned = reversed_list.clone()
    print(cloned)

    print("\n" + "=" * 60)
    print(" END OF DEMO ")
    print("=" * 60)