from collections import deque

class DSATemplates:
    # 1️⃣ Two Pointers
    def is_palindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    # 2️⃣ Sliding Window
    def max_sum_subarray(self, arr, k: int) -> int:
        window_sum = sum(arr[:k])
        max_sum = window_sum
        for i in range(k, len(arr)):
            window_sum += arr[i] - arr[i - k]
            max_sum = max(max_sum, window_sum)
        return max_sum

    # 3️⃣ Fast & Slow Pointers
    class ListNode:
        def __init__(self, val=0, next=None):
            self.val = val
            self.next = next

    def has_cycle(self, head) -> bool:
        slow, fast = head, head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
            if slow == fast:
                return True
        return False

    # 4️⃣ Merge Intervals
    def merge_intervals(self, intervals):
        intervals.sort(key=lambda x: x[0])
        merged = []
        for interval in intervals:
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            else:
                merged[-1][1] = max(merged[-1][1], interval[1])
        return merged

    # 5️⃣ Binary Search
    def binary_search(self, arr, target: int) -> int:
        l, r = 0, len(arr) - 1
        while l <= r:
            mid = (l + r) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return -1

    # 6️⃣ Dynamic Programming
    def climb_stairs(self, n: int) -> int:
        if n <= 2:
            return n
        dp = [0] * (n+1)
        dp[1], dp[2] = 1, 2
        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]

    # 7️⃣ Graph BFS
    def bfs(self, start, graph):
        visited = set([start])
        q = deque([start])
        while q:
            node = q.popleft()
            print(node, end=" ")
            for nei in graph.get(node, []):
                if nei not in visited:
                    visited.add(nei)
                    q.append(nei)

    # 8️⃣ Graph DFS
    def dfs(self, node, graph, visited=None):
        if visited is None:
            visited = set()
        if node in visited:
            return
        visited.add(node)
        print(node, end=" ")
        for nei in graph.get(node, []):
            self.dfs(nei, graph, visited)

    # 9️⃣ Union-Find
    class UnionFind:
        def __init__(self, n):
            self.parent = list(range(n))
            self.rank = [1] * n

        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        def union(self, x, y):
            rootX, rootY = self.find(x), self.find(y)
            if rootX != rootY:
                if self.rank[rootX] > self.rank[rootY]:
                    self.parent[rootY] = rootX
                elif self.rank[rootX] < self.rank[rootY]:
                    self.parent[rootX] = rootY
                else:
                    self.parent[rootY] = rootX
                    self.rank[rootX] += 1

    # 🔟 Backtracking
    def subsets(self, nums):
        res = []
        def backtrack(i, path):
            res.append(path[:])
            for j in range(i, len(nums)):
                path.append(nums[j])
                backtrack(j+1, path)
                path.pop()
        backtrack(0, [])
        return res

    # 1️⃣1️⃣ Monotonic Stack
    def next_greater_element(self, nums):
        res = [-1] * len(nums)
        stack = []
        for i in range(len(nums)):
            while stack and nums[stack[-1]] < nums[i]:
                res[stack.pop()] = nums[i]
            stack.append(i)
        return res

    # 1️⃣2️⃣ Matrix DFS
    def dfs_matrix(self, grid, i, j, visited):
        if i<0 or j<0 or i>=len(grid) or j>=len(grid[0]) or visited[i][j] or grid[i][j] == 0:
            return
        visited[i][j] = True
        print(f"Visited ({i},{j})")
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        for dx, dy in directions:
            self.dfs_matrix(grid, i+dx, j+dy, visited)
