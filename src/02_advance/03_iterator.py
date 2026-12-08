"""
ITERATORS — plain-words notes

An iterator gives you one item at a time.
A for loop keeps calling __next__ until StopIteration.

Quick contents: what a for loop does, __iter__, __next__, StopIteration,
               __str__, generators and yield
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

# ══════════════ 3. GENERATORS (yield) ══════════════

# A function with "yield" is a generator. It writes an iterator for you.
# It PAUSES at each yield and resumes on the next next().


def count_up_to(n: int):
    i = 1
    while i <= n:
        yield i  # pause here, hand out one value
        i += 1  # resume here next time


for num in count_up_to(5):
    print(num)  # → 1 2 3 4 5

# 👉 A generator IS an iterator: it already has __iter__ and __next__.
gen = count_up_to(3)
print(next(gen))  # → 1
print(next(gen))  # → 2
print(next(gen))  # → 3
# ❌ next(gen) again → StopIteration

# 👉 yield is lazy: the function runs only when you ask for the next value.
# 👉 return ends the generator; it does NOT produce a value.
# 👉 "yield from other" hands out every item from another iterable.

# Same LinkedList iteration, but with yield (much shorter than the class):


def iterate_list(node: LinkedList):
    while node:
        yield node.val
        node = node.next


print(sum(iterate_list(l_list)))  # → 15
print(list(iterate_list(l_list)))  # → [1, 2, 3, 4, 5]
