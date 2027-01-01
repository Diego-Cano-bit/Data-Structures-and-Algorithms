# Commented by Antigravity
#
# Doubly Linked List Implementation
# ---------------------------------
# A linear data structure where each `Node` stores a value (`element`) along
# with two links: `previous` (pointing backward) and `next` (pointing forward).
# Keeping both `head` and `tail` pointers lets us append in O(1) time without
# traversing the whole list.
#
# Time Complexities:
#   - is_empty(), add(): O(1)
#   - remove(), reverse(), to_list(): O(n)
# Space Complexity: O(n), where n is the number of nodes in the list

'''User Stories:

You should have a class named DoublyLinkedList.
DoublyLinkedList should have a nested class named Node, whose __init__ method should:
take an element parameter and an optional previous parameter that defaults to None.
set the element attribute to the value of the element parameter.
set the previous attribute to the value of the previous parameter.
set the next attribute to None.
The __init__ method of DoublyLinkedList should set the length attribute to 0, and the head and tail attributes to None.
DoublyLinkedList should have an is_empty method that returns True if the list has no nodes, and False otherwise.
DoublyLinkedList should have an add method that takes an element and:
creates a new Node holding that element and adds it to the end of the list.
sets the previous attribute of the new node to the node that was the tail before the addition, or None if the list was empty.
updates the head (when the list was empty), the tail, and the length of the list.
does not loop through the list to find its end.
DoublyLinkedList should have a remove method that takes an element and:
removes every node whose element is equal to the given element.
keeps the next and previous references of the remaining nodes correctly linked.
updates the head, the tail, and the length of the list when needed.
leaves the list unchanged if no node matches, or if the list is empty.
DoublyLinkedList should have a reverse method that reverses the order of the nodes in place.
DoublyLinkedList should have a to_list method that returns a list of the elements in the linked list, from the head to the tail.
Tests:
Passed:1. You should have a class named DoublyLinkedList.
Passed:2. DoublyLinkedList should have a nested class named Node.
Passed:3. Calling Node with only an element should create a node holding that element, with previous and next set to None.
Passed:4. Calling Node with an element and a previous node should set previous to that node, and next to None.
Passed:5. When a new instance of DoublyLinkedList is created, its length attribute should be 0, and its head and tail attributes should be None.
Passed:6. DoublyLinkedList should have an is_empty method.
Passed:7. The is_empty method should return True for an empty list, and False otherwise.
Passed:8. DoublyLinkedList should have an add method.
Passed:9. When called on an empty list, the add method should make the new node both the head and the tail of the list.
Passed:10. The add method should increase the length of the list by one.
Passed:11. The add method should add new nodes to the end of the list, linking each new node to the previous tail, and the previous tail
to the new node.
Passed:12. The add method should not loop through the list to find its end.
Passed:13. DoublyLinkedList should have a remove method.
Passed:14. When removing the first node, the remove method should make the next node the new head of the list, with no node before it.
Passed:15. When removing the last node, the remove method should make the node before it the new tail of the list, with no node after it.
Passed:16. When removing a node from the middle of the list, the remove method should link the nodes around it to each other.
Passed:17. The remove method should decrease the length of the list by the number of removed nodes.
Passed:18. The remove method should remove every node holding the given element, keeping the remaining nodes linked in both directions.
Passed:19. When every node of the list is removed, the head and the tail of the list should be None.
Passed:20. The remove method should leave the list unchanged when no node holds the given element, or when the list is empty.
Passed:21. DoublyLinkedList should have a reverse method.
Passed:22. The reverse method should reverse the order of the existing nodes in place, keeping them linked in both directions.
Passed:23. The reverse method should leave an empty list and a list with a single node unchanged.
Passed:24. DoublyLinkedList should have a to_list method.
Passed:25. The to_list method should return a list of the elements in the linked list, from the head to the tail.'''

class DoublyLinkedList:
    # Inner class representing a single node linked in both directions.
    class Node:
        def __init__(self,element,previous = None):
            self.element = element
            self.previous = previous
            self.next = None
    
    def __init__(self):
        self.length = 0
        # First node in the list (None when empty).
        self.head = None
        # Last node in the list (None when empty).
        self.tail = None

    # Returns True if the list contains no nodes.
    def is_empty(self):
        if self.head == None:
            return True
        else:
            return False

    # Appends a new node to the end of the list in O(1) time using `self.tail`.
    def add(self,element):
        node = self.Node(element, previous=self.tail)
        if self.is_empty():
            # First node becomes both head and tail.
            self.head = node
            self.tail = node
        else:
            # Link the old tail forward to the new node, then move `tail`.
            self.tail.next = node
            self.tail = node
        self.length += 1

    # Removes EVERY node whose value equals `element` while keeping links valid.
    def remove(self,element):
        current_node = self.head
        while current_node is not None:
            # Save the next node now in case `current_node` gets unlinked.
            next_node = current_node.next
            if current_node.element == element:
                # Re-link the left side (or advance `head` if removing the first node).
                if current_node.previous is not None:
                    current_node.previous.next = current_node.next
                else:
                    self.head = current_node.next
                # Re-link the right side (or move `tail` back if removing the last node).
                if current_node.next is not None:
                    current_node.next.previous = current_node.previous
                else:
                    self.tail = current_node.previous
                self.length -= 1
            current_node = next_node

    # Reverses the entire list in place by swapping `previous` and `next` on each node.
    def reverse(self):
        current_node = self.head
        while current_node is not None:
            current_node.previous, current_node.next = current_node.next, current_node.previous
            # Because pointers were swapped, `previous` now points to the original next node.
            current_node = current_node.previous
        
        # Finally swap the head and tail references.
        self.head, self.tail = self.tail, self.head

    # Traverses from head to tail and returns all elements as a Python list.
    def to_list(self):
        result = []
        current_node = self.head
        while current_node is not None:
            result.append(current_node.element)
            current_node = current_node.next
        return result