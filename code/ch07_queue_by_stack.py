'''
Implement queue using two stacks
, class QueueWithStacks
'''
class QueueWithStacks:
    def __init__(self):
        self.stack_in = []   # For enqueue
        self.stack_out = []  # For dequeue

    def enqueue(self, item):
        """Add an item to the end of the queue."""
        self.stack_in.append(item)

    def dequeue(self):
        """Remove and return the item from the front of the queue."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        self._shift_stacks()
        return self.stack_out.pop()

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Peek from empty queue")
        self._shift_stacks()
        return self.stack_out[-1]

    def is_empty(self):
        """Check if the queue is empty."""
        return not self.stack_in and not self.stack_out

    def _shift_stacks(self):
        """Move elements from stack_in to stack_out if stack_out is empty."""
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())

    def __str__(self):
        """Return a string representation for debugging."""
        return f"Queue(front -> back): {self.stack_out[::-1] + self.stack_in}"

q = QueueWithStacks()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print(q)             # Queue(front -> back): [1, 2, 3]

print(q.dequeue())   # 1
print(q.peek())      # 2
print(q.is_empty())  # False

q.dequeue()          # Remove 2
q.dequeue()          # Remove 3

print(q.is_empty())  # True

# Uncommenting below will raise error
# q.dequeue()

    