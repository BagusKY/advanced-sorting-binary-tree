from __future__ import annotations

import math
from typing import List, Optional, Tuple

from list_node import ListNode


class AdvancedSorter:
    """
    =========================================================
                    ADVANCED SORTING ENGINE
    =========================================================

    Features:
    - Memory Efficient Merge Sort (Virtual Sublists)
    - Stable Linked List Merge Sort
    - Median-of-Three Quick Sort
    - Quick Sort Depth Limiter
    - Automatic Merge Sort Fallback
    - Interactive Debug Visualization
    - Sorting Statistics
    - Stable Merge Operations

    Author:
    Data Structures Project
    =========================================================
    """

    # =========================================================
    # INITIALIZATION
    # =========================================================

    def __init__(self, debug: bool = False):

        self.debug = debug

        self.comparisons = 0
        self.swaps = 0
        self.recursion_calls = 0

    # =========================================================
    # DEBUG UTILITIES
    # =========================================================

    def _log(self, message: str):

        if self.debug:
            print(f"[DEBUG] {message}")

    def reset_stats(self):

        self.comparisons = 0
        self.swaps = 0
        self.recursion_calls = 0

    def show_stats(self):

        print("\n" + "=" * 50)
        print(" SORTING STATISTICS ")
        print("=" * 50)
        print(f"Comparisons     : {self.comparisons}")
        print(f"Swaps           : {self.swaps}")
        print(f"Recursion Calls : {self.recursion_calls}")
        print("=" * 50)

    # =========================================================
    # 1. ARRAY MERGE SORT
    # =========================================================

    def sort_array(self, arr: List[int]) -> List[int]:

        self._log("Starting Advanced Merge Sort")

        if len(arr) <= 1:
            return arr

        tmp_array = [0] * len(arr)

        self._rec_merge_sort(
            arr,
            0,
            len(arr) - 1,
            tmp_array
        )

        self._log("Merge Sort Completed")

        return arr

    def _rec_merge_sort(
        self,
        arr: List[int],
        first: int,
        last: int,
        tmp_array: List[int]
    ):

        self.recursion_calls += 1

        if first >= last:
            return

        mid = (first + last) // 2

        self._rec_merge_sort(arr, first, mid, tmp_array)
        self._rec_merge_sort(arr, mid + 1, last, tmp_array)

        self._merge_virtual(
            arr,
            first,
            mid,
            last,
            tmp_array
        )

    def _merge_virtual(
        self,
        arr: List[int],
        left_start: int,
        mid: int,
        right_end: int,
        tmp_array: List[int]
    ):

        self._log(
            f"Merging: Left[{left_start}:{mid}] "
            f"Right[{mid+1}:{right_end}]"
        )

        left = left_start
        right = mid + 1
        index = left_start

        # =====================================================
        # STABLE MERGE
        # =====================================================

        while left <= mid and right <= right_end:

            self.comparisons += 1

            # STABLE: gunakan <=
            if arr[left] <= arr[right]:

                tmp_array[index] = arr[left]
                left += 1

            else:

                tmp_array[index] = arr[right]
                right += 1

            index += 1

        # =====================================================
        # SISA LEFT
        # =====================================================

        while left <= mid:

            tmp_array[index] = arr[left]

            left += 1
            index += 1

        # =====================================================
        # SISA RIGHT
        # =====================================================

        while right <= right_end:

            tmp_array[index] = arr[right]

            right += 1
            index += 1

        # =====================================================
        # COPY BACK
        # =====================================================

        for i in range(left_start, right_end + 1):

            arr[i] = tmp_array[i]

    # =========================================================
    # 2. LINKED LIST MERGE SORT
    # =========================================================

    def sort_linked_list(
        self,
        head: Optional[ListNode]
    ) -> Optional[ListNode]:

        self.recursion_calls += 1

        if head is None or head.next is None:
            return head

        right_head = self._split_linked_list(head)

        left_head = head

        left_sorted = self.sort_linked_list(left_head)
        right_sorted = self.sort_linked_list(right_head)

        return self._merge_linked_lists(
            left_sorted,
            right_sorted
        )

    def _split_linked_list(
        self,
        head: ListNode
    ) -> Optional[ListNode]:

        self._log("Splitting Linked List")

        mid_point = head
        cur_node = head.next

        # =====================================================
        # FAST-SLOW POINTER
        # =====================================================

        while cur_node and cur_node.next:

            mid_point = mid_point.next
            cur_node = cur_node.next.next

        right_head = mid_point.next

        # PUTUSKAN LINK
        mid_point.next = None

        return right_head

    def _merge_linked_lists(
        self,
        listA: Optional[ListNode],
        listB: Optional[ListNode]
    ) -> Optional[ListNode]:

        self._log("Merging Linked Lists")

        dummy = ListNode(0)
        tail = dummy

        # =====================================================
        # STABLE MERGE
        # =====================================================

        while listA and listB:

            self.comparisons += 1

            # STABLE: gunakan <=
            if listA.data <= listB.data:

                tail.next = listA
                listA = listA.next

            else:

                tail.next = listB
                listB = listB.next

            tail = tail.next

        # =====================================================
        # SISA NODE
        # =====================================================

        tail.next = listA if listA else listB

        return dummy.next

    # =========================================================
    # 3. ADVANCED QUICK SORT
    # =========================================================

    def quick_sort(self, arr: List[int]) -> List[int]:

        self._log("Starting Advanced Quick Sort")

        if len(arr) <= 1:
            return arr

        max_depth = 2 * int(math.log2(len(arr)))

        self._quick_sort_recursive(
            arr,
            0,
            len(arr) - 1,
            0,
            max_depth
        )

        self._log("Quick Sort Completed")

        return arr

    def _quick_sort_recursive(
        self,
        arr: List[int],
        first: int,
        last: int,
        depth: int,
        max_depth: int
    ):

        self.recursion_calls += 1

        if first >= last:
            return

        # =====================================================
        # DEPTH LIMITER
        # =====================================================

        if depth > max_depth:

            self._log(
                f"Depth limit exceeded "
                f"(depth={depth}) -> Fallback Merge Sort"
            )

            sub_arr = arr[first:last + 1]

            self.sort_array(sub_arr)

            for i in range(len(sub_arr)):
                arr[first + i] = sub_arr[i]

            return

        pivot_index = self.partition_quick(
            arr,
            first,
            last
        )

        self._quick_sort_recursive(
            arr,
            first,
            pivot_index - 1,
            depth + 1,
            max_depth
        )

        self._quick_sort_recursive(
            arr,
            pivot_index + 1,
            last,
            depth + 1,
            max_depth
        )

    def partition_quick(
        self,
        arr: List[int],
        first: int,
        last: int
    ) -> int:

        self._log(
            f"Partitioning [{first}:{last}]"
        )

        # =====================================================
        # MEDIAN OF THREE
        # =====================================================

        mid = (first + last) // 2

        if arr[mid] < arr[first]:
            arr[first], arr[mid] = arr[mid], arr[first]

        if arr[last] < arr[first]:
            arr[first], arr[last] = arr[last], arr[first]

        if arr[last] < arr[mid]:
            arr[mid], arr[last] = arr[last], arr[mid]

        # Median pindah ke first
        arr[first], arr[mid] = arr[mid], arr[first]

        pivot = arr[first]

        left = first + 1
        right = last

        # =====================================================
        # STANDARD PARTITION
        # =====================================================

        done = False

        while not done:

            while left <= right and arr[left] <= pivot:

                self.comparisons += 1
                left += 1

            while arr[right] >= pivot and right >= left:

                self.comparisons += 1
                right -= 1

            if right < left:

                done = True

            else:

                arr[left], arr[right] = arr[right], arr[left]
                self.swaps += 1

        # =====================================================
        # FINAL PIVOT SWAP
        # =====================================================

        arr[first], arr[right] = arr[right], arr[first]

        self.swaps += 1

        return right

    # =========================================================
    # EXTRA UTILITIES
    # =========================================================

    def verify_sorted(self, arr: List[int]) -> bool:

        for i in range(len(arr) - 1):

            if arr[i] > arr[i + 1]:
                return False

        return True

    def benchmark_sort(
        self,
        arr: List[int],
        algorithm: str = "merge"
    ) -> Tuple[List[int], bool]:

        copied = arr[:]

        self.reset_stats()

        if algorithm.lower() == "merge":

            result = self.sort_array(copied)

        elif algorithm.lower() == "quick":

            result = self.quick_sort(copied)

        else:

            raise ValueError(
                "Algorithm must be 'merge' or 'quick'"
            )

        valid = self.verify_sorted(result)

        return result, valid


# =========================================================
# DEMONSTRATION
# =========================================================

if __name__ == "__main__":

    print("=" * 60)
    print(" ADVANCED SORTING ENGINE ")
    print("=" * 60)

    sorter = AdvancedSorter(debug=True)

    # =====================================================
    # ARRAY MERGE SORT TEST
    # =====================================================

    print("\n[ ARRAY MERGE SORT ]")

    numbers = [45, 12, 89, 33, 21, 90, 11, 56]

    print("Before :", numbers)

    sorted_numbers = sorter.sort_array(numbers)

    print("After  :", sorted_numbers)

    # =====================================================
    # QUICK SORT TEST
    # =====================================================

    print("\n[ ADVANCED QUICK SORT ]")

    quick_data = [99, 12, 77, 55, 1, 44, 23]

    print("Before :", quick_data)

    sorter.quick_sort(quick_data)

    print("After  :", quick_data)

    # =====================================================
    # LINKED LIST SORT TEST
    # =====================================================

    print("\n[ LINKED LIST MERGE SORT ]")

    linked = ListNode.from_iterable(
        [40, 10, 70, 20, 90, 30]
    )

    print("Before :", linked)

    sorted_linked = sorter.sort_linked_list(linked)

    print("After  :", sorted_linked)

    # =====================================================
    # STATISTICS
    # =====================================================

    sorter.show_stats()

    print("\n" + "=" * 60)
    print(" END OF DEMO ")
    print("=" * 60)