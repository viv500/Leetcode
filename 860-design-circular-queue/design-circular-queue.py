class MyCircularQueue:

    def __init__(self, k: int):
        self.read = self.write = self.size = 0
        self.capacity = k
        self.buffer = [0] * k

    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False

        self.buffer[self.write] = value

        self.size += 1
        self.write = (self.write + 1) % self.capacity
        return True

    def deQueue(self) -> bool:
        if self.isEmpty(): return False

        self.size -= 1
        self.read = (self.read + 1) % self.capacity

        return True

    def Front(self) -> int:
        return self.buffer[self.read] if not self.isEmpty() else -1

    def Rear(self) -> int:
        return self.buffer[(self.write - 1) % self.capacity] if not self.isEmpty() else -1

    def isEmpty(self) -> bool:
        return self.size == 0
        
    def isFull(self) -> bool:
        return self.capacity == self.size
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()