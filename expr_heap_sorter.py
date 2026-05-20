from __future__ import annotations

from typing import List, Optional
from collections import deque


class ExprHeapSorter:
    """
    =========================================================
            EXPRESSION TREE + HEAPSORT ENGINE
    =========================================================

    Features:
    - Recursive Expression Tree Builder
    - Arithmetic Expression Evaluator
    - Postorder Evaluation
    - In-Place Max Heap
    - In-Place HeapSort
    - Complete Binary Tree Validator
    - Heap Visualization
    - Debug Mode
    - Error Handling
    - Interactive Statistics

    Supported Operators:
    +  -  *  /

    Example Expression:
    ((8*5)+(9/(7-4)))

    =========================================================
    """

    # =========================================================
    # INITIALIZATION
    # =========================================================

    def __init__(self, expr_str: str, debug: bool = False):

        self.expr = expr_str.replace(" ", "")
        self.values = []

        self.debug = debug

        self.comparisons = 0
        self.swaps = 0
        self.heapify_calls = 0

    # =========================================================
    # DEBUG UTILITIES
    # =========================================================

    def _log(self, message: str):

        if self.debug:
            print(f"[DEBUG] {message}")

    def show_stats(self):

        print("\n" + "=" * 50)
        print(" HEAP & TREE STATISTICS ")
        print("=" * 50)
        print(f"Comparisons   : {self.comparisons}")
        print(f"Swaps         : {self.swaps}")
        print(f"Heapify Calls : {self.heapify_calls}")
        print("=" * 50)

    # =========================================================
    # 1. PARSE & EVALUATE
    # =========================================================

    def parse_and_evaluate(self) -> List[int]:
        """
        Build expression tree lalu evaluasi.
        """

        self._log("Parsing expression")

        tokens = deque(self.expr)

        root = self._build_tree(tokens)

        self._log("Expression tree successfully built")

        self.values = self._eval_tree(root)

        return self.values

    # =========================================================
    # 2. BUILD EXPRESSION TREE
    # =========================================================

    def _build_tree(self, tokens: deque) -> Optional[dict]:
        """
        Recursive expression tree builder.

        Format node:
        {
            'val': value/operator,
            'left': node,
            'right': node
        }
        """

        if not tokens:
            return None

        token = tokens.popleft()

        # =====================================================
        # OPEN PARENTHESIS
        # =====================================================

        if token == '(':

            left_subtree = self._build_tree(tokens)

            if not tokens:
                raise ValueError("Invalid expression.")

            operator = tokens.popleft()

            if operator not in ['+', '-', '*', '/']:
                raise ValueError(f"Invalid operator: {operator}")

            right_subtree = self._build_tree(tokens)

            if not tokens or tokens.popleft() != ')':
                raise ValueError("Missing closing parenthesis.")

            return {
                'val': operator,
                'left': left_subtree,
                'right': right_subtree
            }

        # =====================================================
        # OPERAND
        # =====================================================

        elif token.isdigit():

            number = token

            # Support multi-digit numbers
            while tokens and tokens[0].isdigit():
                number += tokens.popleft()

            return {
                'val': int(number),
                'left': None,
                'right': None
            }

        else:
            raise ValueError(f"Invalid token: {token}")

    # =========================================================
    # 3. EVALUATE EXPRESSION TREE
    # =========================================================

    def _eval_tree(self, node: Optional[dict]) -> List[int]:
        """
        Postorder evaluation.
        """

        if node is None:
            return []

        left_values = self._eval_tree(node['left'])
        right_values = self._eval_tree(node['right'])

        value = self._compute(node)

        return left_values + right_values + [value]

    def _compute(self, node: dict) -> int:

        val = node['val']

        # =====================================================
        # LEAF NODE
        # =====================================================

        if isinstance(val, int):
            return val

        left = self._compute(node['left'])
        right = self._compute(node['right'])

        # =====================================================
        # OPERATIONS
        # =====================================================

        if val == '+':
            return left + right

        elif val == '-':
            return left - right

        elif val == '*':
            return left * right

        elif val == '/':

            if right == 0:
                raise ValueError("Division by zero.")

            return left // right

        raise ValueError(f"Unknown operator: {val}")

    # =========================================================
    # 4. IN-PLACE HEAPSORT
    # =========================================================

    def heapsort_inplace(self, arr: List[int]) -> List[int]:
        """
        Ascending In-Place HeapSort.
        """

        self._log("Starting In-Place HeapSort")

        n = len(arr)

        if n <= 1:
            return arr

        # =====================================================
        # BUILD MAX HEAP
        # =====================================================

        self._log("Building Max Heap")

        for i in range(n // 2 - 1, -1, -1):

            self._sift_down(arr, n, i)

        self._log(f"Max Heap: {arr}")

        # =====================================================
        # EXTRACT & SORT
        # =====================================================

        for end in range(n - 1, 0, -1):

            arr[0], arr[end] = arr[end], arr[0]

            self.swaps += 1

            self._log(
                f"Swap root with index {end}: {arr}"
            )

            self._sift_down(arr, end, 0)

        self._log("HeapSort Completed")

        return arr

    # =========================================================
    # 5. SIFT DOWN
    # =========================================================

    def _sift_down(
        self,
        arr: List[int],
        heap_size: int,
        idx: int
    ):

        self.heapify_calls += 1

        while True:

            largest = idx

            left = 2 * idx + 1
            right = 2 * idx + 2

            # =================================================
            # LEFT CHILD
            # =================================================

            if left < heap_size:

                self.comparisons += 1

                if arr[left] > arr[largest]:
                    largest = left

            # =================================================
            # RIGHT CHILD
            # =================================================

            if right < heap_size:

                self.comparisons += 1

                if arr[right] > arr[largest]:
                    largest = right

            # =================================================
            # SWAP IF NEEDED
            # =================================================

            if largest != idx:

                arr[idx], arr[largest] = (
                    arr[largest],
                    arr[idx]
                )

                self.swaps += 1

                idx = largest

            else:
                break

    # =========================================================
    # 6. COMPLETE BINARY TREE VALIDATOR
    # =========================================================

    def is_complete_tree(self, arr: List[int]) -> bool:
        """
        Validasi complete binary tree.
        """

        n = len(arr)

        if n == 0:
            return True

        for i in range(n):

            left = 2 * i + 1
            right = 2 * i + 2

            # Jika right child ada tapi left child tidak ada
            if right < n and left >= n:
                return False

        return True

    # =========================================================
    # 7. TREE VISUALIZATION
    # =========================================================

    def print_tree(self):

        tokens = deque(self.expr)

        root = self._build_tree(tokens)

        print("\n" + "=" * 50)
        print(" EXPRESSION TREE ")
        print("=" * 50)

        self._pretty_print(root)

    def _pretty_print(
        self,
        node: Optional[dict],
        level: int = 0,
        prefix: str = "Root: "
    ):

        if node is not None:

            print(
                " " * (level * 4)
                + prefix
                + str(node['val'])
            )

            if node['left'] or node['right']:

                self._pretty_print(
                    node['left'],
                    level + 1,
                    "L--- "
                )

                self._pretty_print(
                    node['right'],
                    level + 1,
                    "R--- "
                )

    # =========================================================
    # 8. HEAP VISUALIZATION
    # =========================================================

    def print_heap(self, arr: List[int]):

        print("\n" + "=" * 50)
        print(" HEAP STRUCTURE ")
        print("=" * 50)

        level = 0
        count = 0

        for value in arr:

            print(value, end=" ")

            count += 1

            if count == 2 ** level:
                print()
                level += 1
                count = 0

        print("\n" + "=" * 50)

    # =========================================================
    # 9. VERIFY SORT
    # =========================================================

    def verify_sorted(self, arr: List[int]) -> bool:

        for i in range(len(arr) - 1):

            if arr[i] > arr[i + 1]:
                return False

        return True


# =============================================================
# DEMONSTRATION
# =============================================================

if __name__ == "__main__":

    print("=" * 60)
    print(" EXPRESSION TREE & HEAPSORT ENGINE ")
    print("=" * 60)

    expr = "((8*5)+(9/(7-4)))"

    engine = ExprHeapSorter(
        expr,
        debug=True
    )

    # =========================================================
    # TREE BUILDING
    # =========================================================

    print("\n[ BUILD EXPRESSION TREE ]")

    engine.print_tree()

    # =========================================================
    # EVALUATION
    # =========================================================

    print("\n[ POSTORDER EVALUATION ]")

    values = engine.parse_and_evaluate()

    print("Generated Values :", values)

    # =========================================================
    # COMPLETE TREE VALIDATION
    # =========================================================

    print("\n[ COMPLETE TREE CHECK ]")

    print(
        "Is Complete Tree ?",
        engine.is_complete_tree(values)
    )

    # =========================================================
    # HEAPSORT
    # =========================================================

    print("\n[ IN-PLACE HEAPSORT ]")

    print("Before :", values)

    engine.heapsort_inplace(values)

    print("After  :", values)

    # =========================================================
    # SORT VERIFICATION
    # =========================================================

    print("\n[ SORT VALIDATION ]")

    print(
        "Sorted Correctly ?",
        engine.verify_sorted(values)
    )

    # =========================================================
    # HEAP VISUALIZATION
    # =========================================================

    engine.print_heap(values)

    # =========================================================
    # STATISTICS
    # =========================================================

    engine.show_stats()

    print("\n" + "=" * 60)
    print(" END OF DEMO ")
    print("=" * 60)