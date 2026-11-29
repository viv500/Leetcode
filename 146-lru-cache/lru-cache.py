class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.lru = Node()
        self.mru = Node()
        
        self.lru.next = self.mru
        self.mru.prev = self.lru

        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.cache: return -1

        self.remove(self.cache[key])
        self.add(self.cache[key])

        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        new_node = Node(key, value)
        self.add(new_node)
        self.cache[key] = new_node

        if len(self.cache) > self.capacity:
            remove_node = self.lru.next
            remove_key = remove_node.key
            self.remove(remove_node)
            del self.cache[remove_key]

    def remove(self, node):
        prv, nxt = node.prev, node.next

        prv.next = nxt
        nxt.prev = prv

    def add(self, node):
        mru = self.mru
        prv = mru.prev

        prv.next = node
        node.prev = prv

        node.next = mru
        mru.prev = node
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)