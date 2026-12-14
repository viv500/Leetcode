class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity

        self.cache = {}
        self.lru = Node()
        self.mru = Node()

        self.lru.next = self.mru
        self.mru.prev = self.lru

    def get(self, key: int) -> int:
        if key not in self.cache: return -1

        node = self.cache[key]
        self.remove(node)
        self.insert(node)

        return node.val        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        insert_node = Node(key, value)
        self.insert(insert_node)
        self.cache[key] = insert_node

        if len(self.cache) > self.cap:
            to_remove = self.lru.next
            self.remove(self.lru.next)
            del self.cache[to_remove.key]

    def remove(self, node):
        prv, nxt = node.prev, node.next

        prv.next = nxt
        nxt.prev = prv

    def insert(self, node):
        mru = self.mru
        before = mru.prev

        before.next = node
        node.prev = before

        node.next = mru
        mru.prev = node


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)