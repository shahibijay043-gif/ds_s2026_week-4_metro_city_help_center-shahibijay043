[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/KuuIFSwK)
# Weekly Coding #3 — Metro City Help Center

Weekly Coding #3 — Metro City Help Center
Summary

In this assignment, I practiced working with stacks, queues, and balanced bracket checking in Python.
I implemented custom stack and queue classes, created functions to process citizen requests, validate support notes, and undo recent actions.
This project helped me improve my understanding of data structures, FIFO/LIFO behavior, and problem-solving with lists and deques.
I also learned how to carefully handle edge cases while keeping the code clean, readable, and organized.

Approach
ActionStack
I created a stack class using a Python list to support push, pop, and peek operations.
RequestQueue
I created a queue class using deque to efficiently enqueue and dequeue citizens.
is_note_balanced
I used a stack to track opening brackets and checked whether every closing bracket matched correctly.
process_request_line
I added all citizens into a queue and processed them in first-in, first-out order.
undo_recent_actions
I stored actions in a stack and removed the most recent actions based on the undo count.
Complexity reasoning
Function	Time Complexity	Why
ActionStack.pop	O(1)	Removing the last item from a Python list is constant time
RequestQueue.dequeue	O(1)	deque.popleft() removes items efficiently from the front
is_note_balanced	O(n)	I checked each character in the note once
process_request_line	O(n)	I processed each citizen exactly one time
undo_recent_actions	O(n)	I pushed and removed actions based on the input size


Edge-case checklist
 empty stack
 empty queue
 undo count larger than action count
 balanced brackets
 unbalanced brackets
 mismatched bracket types
 empty citizen request list
 one citizen in queue
 multiple citizens in queue
 empty actions list

Assistance / Sources
Person / tool / website:
Help received:
Helped me improve code formatting, readability, organization, and complexity explanations.

Person / tool / website:
Python Documentation

Help received:
Used to review Python lists, deque, and stack/queue operations.