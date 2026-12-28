# Commented by Antigravity
#
# Insertion Sort Algorithm
# ------------------------
# Sorts a list in ascending order by building a sorted section one element
# at a time (similar to sorting playing cards in your hand). For each new
# element (`key`), it shifts larger elements in the sorted left portion one
# position to the right to make room, then inserts `key` in its proper spot.
#
# Time Complexity:  O(n^2) worst/average, O(n) best (already sorted)
# Space Complexity: O(1) (sorts the list in place)

def insertion_sort(parameters):
    # Start at index 1 because a single-element slice (index 0) is already sorted.
    for num in range(1, len(parameters)):
        # Store the current value to be inserted into the sorted left portion.
        key = parameters[num]
        # Start comparing from the element immediately to the left of `key`.
        n = num - 1
        # Shift elements greater than `key` one position to the right.
        while n >= 0 and parameters[n] > key:
            parameters[n + 1] = parameters[n]
            n -= 1
        # Insert `key` right after the first element that is <= `key` (or at index 0).
        parameters[n + 1] = key
    # Return the sorted list (modified in place).
    return parameters

# Example tests
print(insertion_sort([33, 1, 89, 2, 67, 245]))
print(insertion_sort([5, 16, 99, 12, 567, 23, 15, 72, 3]))