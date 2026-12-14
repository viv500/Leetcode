import heapq

class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        task_list = []
        order = []
        time = 0

        for index, (start, process) in enumerate(tasks):
            task_list.append([start, process, index])

        task_list.sort()

        index = 0
        taskHeap = []

        while index < len(task_list) or taskHeap:
            # Add all available tasks to the heap
            while index < len(task_list) and task_list[index][0] <= time:
                heapq.heappush(taskHeap, (task_list[index][1], task_list[index][2]))
                index += 1

            if taskHeap:
                process_time, task_index = heapq.heappop(taskHeap)
                order.append(task_index)
                time += process_time
            else:
                # Jump to the next task's enqueue time
                time = task_list[index][0]

        return order