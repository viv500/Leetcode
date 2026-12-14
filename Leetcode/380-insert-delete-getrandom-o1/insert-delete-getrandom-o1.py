import random
class RandomizedSet:

    def __init__(self):
        self.arr = []
        self.idx = {}

    def insert(self, val: int) -> bool:
        if val in self.idx: return False

        self.arr.append(val)
        self.idx[val] = len(self.arr) - 1

        return True

    def remove(self, val: int) -> bool:
        if val not in self.idx: return False

        last_index = -1
        remove_index = self.idx[val]

        self.arr[last_index], self.arr[remove_index] = self.arr[remove_index], self.arr[last_index]

        self.idx[self.arr[remove_index]] = remove_index
        del self.idx[val]

        self.arr.pop()

        return True
        
    def getRandom(self) -> int:
        return random.choice(self.arr)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()