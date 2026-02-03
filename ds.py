#lists
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
fruits.append("pineapple")
print(fruits[0])
print(fruits[-1])
fruits.insert(1, "kiwi")
fruits.pop()
fruits.remove("kiwi")
print(fruits)

#tuple
#cannot be modified
point = (10,15)
print(point[0])
print(point[1])
x,y = point #unpacking a tuple
print(x, y)

#sets
#duplicates ignored, ordered
seen = {1,2,4,3,3,4,5,6,5}
seen.add(10)
seen.remove(1)
print(seen)

#dictionary
person = {"name":"Sayak", "age": 27}
person["city"] = "Kolkata"
person["age"] = 28
print(person["city"])
print(person.get("age"))
print(person)
for key, value in person.items():
    print(key, value)
person.pop("city")
person.popitem()
print(person)

stack = [] # we can use list as stack
stack.append(1)
stack.append(2)
print(stack)
print(stack.pop())
stack.pop()
print(stack)

from collections import deque

dq = deque()
dq.append(1)
dq.append(2)
print(dq)
dq.popleft()
dq.popleft()
print(dq)

import heapq

heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 2)
heapq.heappush(heap, 1)
print(heap)
print(heapq.heappop(heap))
print(heapq.heappop(heap))
print(heapq.heappop(heap))

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end="->")
            curr = curr.next        
        print("None")

l = LinkedList()
l.append(1)
l.append(2)
l.append(3)
l.print_list()