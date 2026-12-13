class SnapshotArray:

    def __init__(self, length: int):
        self.snap_id = 0
        self.array = [[] for _ in range(length)]

    def set(self, index: int, val: int) -> None:
        if self.array[index] and self.snap_id == self.array[index][-1][0]:
            self.array[index][-1][1] = val
        else:
            self.array[index].append([self.snap_id, val])

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        arr = self.array[index]
        if not arr: return 0

        lo, hi = 0, len(arr) - 1
        val = 0

        while lo <= hi:
            mid = (lo + hi) // 2

            arr_snap = arr[mid][0]
            if arr_snap <= snap_id:
                val = arr[mid][1]
                lo = mid + 1
            else: hi = mid - 1

        return val

        


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)