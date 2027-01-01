# Commented by Antigravity
#
# Stack Implementation (LIFO, Dictionary-Backed)
# ----------------------------------------------
# A Stack is a Last-In-First-Out (LIFO) data structure: the most recently
# added element is the first one removed (like a stack of plates).
# Here, the stack is represented as a dictionary with a single `'collection'`
# key pointing to a list. The top of the stack is the end of the list.
#
# Time Complexities:
#   - init_stack(), push(), pop(), peek(), is_empty(): O(1) (amortized for push)
#   - clear(): O(n) to drop references to stored items
# Space Complexity: O(n), where n is the number of elements in the stack

'''A stack is a Last-In-First-Out (LIFO) data structure where elements are added and removed from the top.

Your stack will be a dictionary whose collection key holds a list of elements. The top of the stack is the end of the list, so the last 
element in the list is the most recently added one.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should have an init_stack function that returns a dictionary with a collection key set to an empty list.
You should have a push function that takes a stack and an element, and adds the element to the top of the stack.
You should have a pop function that takes a stack, and removes and returns its top element, or returns None if the stack is empty.
You should have a peek function that takes a stack, and returns its top element without removing it, or returns None if the stack is empty.
You should have an is_empty function that takes a stack, and returns True if it contains no elements, and False otherwise.
You should have a clear function that takes a stack, and removes all of its elements.
Note: Most tests depend on the init_stack and push functions. Implement them first, as tests for pop, peek, is_empty, and clear require adding 
elements to the stack.

Tests:
Passed:1. You should have an init_stack function.
Passed:2. Your init_stack function should return a dictionary with a collection key set to an empty list.
Passed:3. You should have a push function.
Passed:4. Your push function should add an element to the top of the stack.
Passed:5. You should have a pop function.
Passed:6. Your pop function should remove and return the top element of the stack.
Passed:7. Your pop function should return None if the stack is empty.
Passed:8. Your pop function should return falsy values correctly.
Passed:9. You should have a peek function.
Passed:10. Your peek function should return the top element of the stack without removing it.
Passed:11. Your peek function should return None if the stack is empty.
Passed:12. Your peek function should return falsy values correctly.
Passed:13. You should have an is_empty function.
Passed:14. Your is_empty function should return True for an empty stack.
Passed:15. Your is_empty function should return False for a non-empty stack.
Passed:16. Your is_empty function should return False when the top element is falsy.
Passed:17. You should have a clear function.
Passed:18. Your clear function should remove all elements from the stack.'''

# Creates and returns a new empty stack dictionary.
def init_stack():
    return {'collection': []}

# Adds `element` to the top (end) of the stack.
def push(stack, element):
    stack['collection'].append(element)

# Checks length explicitly so falsy values (e.g. 0, '', False) are handled safely.
def is_empty(stack):
    return len(stack['collection']) == 0

# Removes and returns the top element, or None if the stack is empty.
def pop(stack):
    if is_empty(stack):
        return None
    return stack['collection'].pop()

# Returns the top element (index -1) without removing it, or None if empty.
def peek(stack):
    if is_empty(stack):
        return None
    return stack['collection'][-1]

# Removes all elements from the stack in place.
def clear(stack):
    stack['collection'].clear()