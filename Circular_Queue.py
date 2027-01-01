# Commented by Antigravity
#
# Circular Queue (Ring Buffer) Implementation
# -------------------------------------------
# A fixed-size FIFO queue backed by a pre-allocated list. Instead of shifting
# elements on dequeue, it maintains `read` and `write` pointers that wrap
# around using modulo arithmetic (`(index + 1) % capacity`).
#
# If `overwrite=True`, enqueueing into a full queue replaces the oldest item
# and advances both `write` and `read`. If `overwrite=False`, enqueue returns None.
#
# Time Complexities:  O(1) for all operations (enqueue, dequeue, peek, is_empty, is_full)
# Space Complexity:   O(k), where k is the fixed `capacity`

class CircularQueue:
    def __init__(self, capacity, overwrite = False):
        # Ensure capacity is a positive integer (note: isinstance(True, int) is True in Python).
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError('Capacity must be a positive integer.')
        self.capacity = capacity
        # Controls whether enqueueing on a full queue overwrites the oldest item.
        self.overwrite = overwrite
        # Fixed-size buffer initialized with None slots.
        self.queue = [None] * capacity
        # Index of the oldest item (next to dequeue).
        self.read = 0
        # Index where the next enqueued item will be written.
        self.write = 0 
        # Number of items currently stored in the queue.
        self.count = 0
        self.write = 0
        self.read = 0
        # Defensive wrap-around check (redundant at init since both start at 0).
        if self.write == self.capacity or self.read == self.capacity:
            self.write = 0
            self.read = 0

    # Returns True when there are no items in the queue.
    def is_empty(self):
        if self.count == 0:
            return True
        else:
            return False

    # Returns True when the number of items equals the fixed capacity.
    def is_full(self):
        if self.count == self.capacity:
            return True
        else:
            return False

    # Adds `item` at the `write` pointer and wraps `write` around the buffer.
    def enqueue(self, item):
        if not self.is_full():
            self.queue[self.write] = item
            # Wrap back to index 0 after reaching the end of the list.
            self.write = (self.write + 1) % self.capacity
            self.count += 1
            return item
        # Queue is full: reject the new item if overwriting is disabled.
        if not self.overwrite:
            return None
        # Overwrite the oldest item at `write` (which equals `read` when full),
        # then advance both pointers while keeping `count` unchanged.
        self.queue[self.write] = item
        self.write = (self.write + 1) % self.capacity
        self.read = (self.read + 1) % self.capacity
        return item

    # Removes and returns the oldest item at `read`, or None if empty.
    def dequeue(self):
        if self.is_empty():
            return
        item = self.queue[self.read]
        # Clear the slot so no stale reference remains.
        self.queue[self.read] = None
        # Advance `read` with wrap-around and decrement the item count.
        self.read = (self.read + 1) % self.capacity
        self.count -= 1
        return item

    # Returns the oldest item without removing it, or None if empty.
    def peek(self):
        if self.is_empty():
            return
        else:
            return self.queue[self.read]
