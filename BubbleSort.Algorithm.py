# Commented by Antigravity
#
# Bubble Sort Algorithm
# ---------------------
# Sorts a list in ascending order by repeatedly stepping through the list,
# comparing adjacent elements, and swapping them if they are in the wrong order.
# After each full pass, the largest remaining unsorted element "bubbles up"
# to its final position at the end of the list.
#
# Time Complexity:  O(n^2) worst/average, O(n) best (already sorted, via early exit)
# Space Complexity: O(1) (sorts the list in place)

def bubble_sort(parameters):
    # Outer loop controls the number of passes through the list.
    for num in range(len(parameters)):
        # Track whether any swap happened during this pass.
        swapped = False
        # Inner loop compares adjacent pairs in the unsorted portion.
        # "- num - 1" skips the last `num` elements (already sorted)
        # and avoids going out of bounds when accessing `n + 1`.
        for n in range(len(parameters) - num - 1):
            # If the current element is greater than the next one, swap them.
            if parameters[n] > parameters[n + 1]:
                parameters[n], parameters[n + 1] = parameters[n + 1], parameters[n]
                swapped = True
        # Optimization: if no swaps occurred, the list is already sorted.
        if not swapped:
            break

    # Return the sorted list (note: the original list was modified in place).
    return parameters

# Example tests
print(bubble_sort([33, 1, 89, 2, 67, 245]))
print(bubble_sort([5, 16, 99, 12, 567, 23, 15, 72, 3]))