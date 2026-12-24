class Node:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.cache={}
        self.tail=None
        self.head=None

    def get(self, key: int) -> int:
        if key in self.cache:
            node=self.cache[key][1]
            self.remove(node)
            self.append(node)
            return self.cache[key][0]
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        newNode=Node(key)
        if key in self.cache:
            node = self.cache[key][1]
            self.remove(node)
            self.append(newNode)
            
        else:
            if self.capacity == len(self.cache):
                self.cache.pop(self.head.val)
                self.remove(self.head)
                self.append(newNode)
            else:
                self.append(newNode)
        self.cache[key]=[value, newNode]
    def append(self, node):
        node.next = None
        node.prev = self.tail
        if self.tail:
            self.tail.next=node
        else:
            self.head=node
        self.tail=node


    def remove(self, node):
        if node.prev:
            node.prev.next=node.next
        else:
            self.head=node.next
        if node.next:
            node.next.prev=node.prev
        else:
            self.tail=node.prev