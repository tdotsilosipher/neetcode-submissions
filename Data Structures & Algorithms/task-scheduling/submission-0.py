class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # get max heap of frequency
        freq = Counter(tasks)
        maxheap = [-c for c in freq.values()]
        heapq.heapify(maxheap)

        time = 0
        q = deque()
        #time and q

        #while heap or q
        while maxheap or q:
            time += 1
            if not maxheap:
                time = q[0][1]
            else:
                c = 1 + heapq.heappop(maxheap)
                if c:
                    q.append([c, time + n])
            if q and q[0][1] == time:
                heapq.heappush(maxheap, q.popleft()[0])
        return time