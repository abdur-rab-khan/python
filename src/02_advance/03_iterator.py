"""
ITERATORS — plain-words notes

An iterator gives you one item at a time.
A for loop keeps calling __next__ until StopIteration.

Quick contents: what a for loop does, __iter__, __next__, StopIteration, __str__
"""

# ══════════════ 1. WHAT A FOR LOOP DOES ══════════════

# for x in obj:
#   1. calls iter(obj) once → gets an iterator
#   2. calls next(iterator) again and again
#   3. stops when next() raises StopIteration

# ══════════════ 2. A CUSTOM ITERATOR ══════════════


class LinkedList:
    def __init__(self, val=0, next: "LinkedList | None" = None) -> None:
        self.val = val
        self.next = next

    # iter(obj) calls this and expects an iterator back.
    def __iter__(self):
        return LinkedListIterator(self)

    # print(obj) calls this.
    def __str__(self) -> str:
        result = []
        node = self
        while node:
            result.append(str(node.val))
            node = node.next
        return "[" + ", ".join(result) + "]"


class LinkedListIterator:
    def __init__(self, node: "LinkedList | None" = None) -> None:
        self.node = node

    # An iterator must return itself.
    def __iter__(self):
        return self

    # next() calls this until StopIteration.
    def __next__(self):
        if self.node is None:
            raise StopIteration
        value = self.node.val
        self.node = self.node.next
        return value


l_list = LinkedList(1, LinkedList(2, LinkedList(3, LinkedList(4, LinkedList(5)))))
print(l_list)  # → [1, 2, 3, 4, 5]
print(sum(l_list))  # → 15  (sum needs an iterator)

for v in l_list:
    print(v)  # → 1 2 3 4 5
