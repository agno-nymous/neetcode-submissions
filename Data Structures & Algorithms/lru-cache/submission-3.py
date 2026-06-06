class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = self.nxt = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} #dict of key->Node

        self.left, self.right = Node(0,0), Node(0,0)
        self.left.nxt, self.right.prev = self.right, self.left

    def remove(self, node):
        prev, nxt = node.prev, node.nxt
        prev.nxt, nxt.prev = nxt, prev

    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.nxt = nxt.prev = node
        node.prev, node.nxt = prev, nxt
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key]) #remove
            self.insert(self.cache[key])
            val = self.cache[key].val
        else:
            val = -1
        return val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.cap:
            lru = self.left.nxt
            self.remove(lru)
            del self.cache[lru.key]


        
