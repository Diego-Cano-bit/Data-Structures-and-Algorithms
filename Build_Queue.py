# Commented by Antigravity
#
# Queue Implementation (FIFO)
# ---------------------------
# A Queue is a First-In-First-Out (FIFO) data structure: the first element
# added is the first element removed (like a line at a store).
# This implementation wraps a Python list where:
#   - the back of the queue is the end of the list (index -1)
#   - the front of the queue is the start of the list (index 0)
#
# Time Complexities:
#   - enqueue(), is_empty(), front(), size(): O(1)
#   - dequeue(): O(n) because pop(0) shifts all remaining elements left
# Space Complexity: O(n), where n is the number of stored items

class Queue:
    def __init__(self):
        # Store queued elements in order from front (index 0) to back (end).
        self.items = []
    
    # Adds an element to the back (end) of the queue.
    def enqueue(self, element):
        self.items.append(element)
    
    # Returns True if the queue has no elements, False otherwise.
    def is_empty(self):
        return len(self.items) == 0

    # Removes and returns the front element, or None if the queue is empty.
    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    # Returns the front element without removing it, or None if empty.
    def front(self):
        if self.is_empty():
            return None
        return self.items[0]

    # Returns the total number of elements currently in the queue.
    def size(self):
        return len(self.items)