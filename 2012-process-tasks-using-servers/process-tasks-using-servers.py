import heapq
class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        ans = [0] * len(tasks)

        ready_server = []
        busy_server = []
        time = 0

        for i,w in enumerate(servers):
            heapq.heappush(ready_server, (w, i))

        for i in range(len(tasks)):
            time = max(time, i)
            task_time = tasks[i]

            if not ready_server:
                time = max(time, busy_server[0][0])

            while busy_server and time >= busy_server[0][0]:
                _, server_index = heapq.heappop(busy_server)
                heapq.heappush(ready_server, (servers[server_index], server_index))

            _, server_index = heapq.heappop(ready_server)
            ans[i] = server_index

            heapq.heappush(busy_server, (time + task_time, server_index))

        return ans