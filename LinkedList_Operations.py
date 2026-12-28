# Commented by Antigravity
#
# Singly Linked List Implementation
# ---------------------------------
# A linear data structure where each element is stored in a `Node` that holds
# its data (`element`) and a reference (`next`) to the following node. Unlike
# Python lists (dynamic arrays), nodes do not sit next to each other in memory.
#
# Common Time Complexities:
#   - is_empty(), clear(), insert/remove at head (index 0): O(1)
#   - add() (to tail without a tail pointer): O(n)
#   - contains(), get_at(), insert_at(), remove_at(), remove(): O(n)

class LinkedList:
    # Inner class representing a single node in the list.
    class Node:
        def __init__(self, element):
            # Value stored in this node.
            self.element = element
            # Pointer to the next node (None if this is the last node).
            self.next = None

    def __init__(self):
        # Tracks the total number of nodes in the list.
        self.length = 0
        # Points to the first node in the list (None when empty).
        self.head = None

    # Checks if `element` exists anywhere in the list.
    def contains(self, element):
        current_node = self.head
        # Traverse node by node until the end (None) is reached.
        while current_node is not None:
            if current_node.element == element:
                return True
            current_node = current_node.next
        return False

    # Returns the element at a given 0-based `index`, or None if out of bounds.
    def get_at(self, index):
        if index < 0 or index >= self.length:
            return None
        current_node = self.head
        # Walk forward `index` steps from the head.
        for _ in range(index):
            current_node = current_node.next
        return current_node.element

    # Inserts `element` at the specified 0-based `index` (allows index == length to append).
    def insert_at(self, index, element):
        # Ignore invalid indexes.
        if index < 0 or index > self.length:
            return
        node = self.Node(element)
        if index == 0:
            # New node points to the current head, then becomes the new head.
            node.next = self.head
            self.head = node
        else:
            # Stop at the node right before the insertion point (index - 1).
            current_node = self.head
            for _ in range(index - 1):
                current_node = current_node.next
            # Link the new node between `current_node` and `current_node.next`.
            node.next = current_node.next
            current_node.next = node
        self.length += 1

    # Removes the node at the specified 0-based `index`.
    def remove_at(self, index):
        # Ignore invalid indexes.
        if index < 0 or index >= self.length:
            return
        if index == 0:
            # Skip over the current head so the second node becomes the new head.
            self.head = self.head.next
        else:
            # Stop at the node right before the one to remove (index - 1).
            current_node = self.head
            for _ in range(index - 1):
                current_node = current_node.next
            # Bypass the target node by pointing directly to the node after it.
            current_node.next = current_node.next.next
        self.length -= 1

    # Empties the entire list by dropping the reference to the head node.
    def clear(self):
        self.head = None
        self.length = 0

    # Returns True if the list has no nodes, otherwise False.
    def is_empty(self):
        return self.length == 0

    # Appends a new node containing `element` to the end of the list.
    def add(self, element):
        node = self.Node(element)
        if self.is_empty():
            self.head = node
        else:
            # Traverse until reaching the last node (whose `next` is None).
            current_node = self.head
            while current_node.next is not None:
                current_node = current_node.next
            # Attach the new node at the end.
            current_node.next = node
        self.length += 1

    # Removes the first node whose value matches `element`.
    def remove(self, element):
        previous_node = None
        current_node = self.head
        # Search for `element`, keeping track of the node right before it.
        while current_node is not None and current_node.element != element:
            previous_node = current_node
            current_node = current_node.next
        # Element was not found in the list.
        if current_node is None:
            return
        elif previous_node is not None:
            # Node is in the middle or end: bypass `current_node`.
            previous_node.next = current_node.next
        else:
            # Node to remove is the head: move head to the next node.
            self.head = current_node.next
        self.length -= 1