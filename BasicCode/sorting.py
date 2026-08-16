"""
Basic sorting algorithms implemented in a single class.

Provides:
- Sorter.quick_sort(list) -> list
- Sorter.merge_sort(list) -> list
- Sorter.bubble_sort(list) -> list
- Sorter.sort(list, method) -> list  # method: 'quick', 'merge', 'bubble' (case-insensitive or with/without ' sort')

This module is safe to import and call from other code. Running it as a script demonstrates usage.
"""

from typing import List, Any

class Sorter:
    """Class exposing multiple sorting algorithms.

    Methods return a new sorted list and do not mutate the input.
    """

    def quick_sort(self, arr: List[Any]) -> List[Any]:
        """Return a new list sorted using quick sort (recursive, not in-place).
        Uses a three-way partition to handle duplicates efficiently.
        """
        if arr is None:
            return []
        if len(arr) <= 1:
            return list(arr)

        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        equal = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        return self.quick_sort(left) + equal + self.quick_sort(right)

    def merge_sort(self, arr: List[Any]) -> List[Any]:
        """Return a new list sorted using merge sort (stable).
        """
        if arr is None:
            return []
        n = len(arr)
        if n <= 1:
            return list(arr)

        mid = n // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        # Merge two sorted lists
        merged: List[Any] = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        if i < len(left):
            merged.extend(left[i:])
        if j < len(right):
            merged.extend(right[j:])
        return merged

    def bubble_sort(self, arr: List[Any]) -> List[Any]:
        """Return a new list sorted using bubble sort (in-place on a copy).
        """
        if arr is None:
            return []
        a = list(arr)
        n = len(a)
        for i in range(n):
            swapped = False
            for j in range(0, n - 1 - i):
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swapped = True
            if not swapped:
                break
        return a

    def sort(self, arr: List[Any], method: str = "quick") -> List[Any]:
        """Dispatch to a specific sorting algorithm.

        method can be any of (case-insensitive):
          - 'quick' or 'quick sort'
          - 'merge' or 'merge sort'
          - 'bubble' or 'bubble sort'

        Returns a NEW sorted list.
        """
        if arr is None:
            return []
        if not isinstance(method, str):
            raise TypeError("method must be a string")

        key = method.strip().lower()
        # normalize common variants
        if key.endswith(" sort"):
            key = key.replace(" sort", "")

        if key == "quick":
            return self.quick_sort(arr)
        elif key == "merge":
            return self.merge_sort(arr)
        elif key == "bubble":
            return self.bubble_sort(arr)
        else:
            raise ValueError(f"unknown sorting method: {method}")


if __name__ == "__main__":
    s = Sorter()
    sample = [5, 2, 9, 1, 5, 6]
    print("original:", sample)
    print("quick:  ", s.sort(sample, "quick"))
    print("merge:  ", s.sort(sample, "merge"))
    print("bubble: ", s.sort(sample, "bubble"))
