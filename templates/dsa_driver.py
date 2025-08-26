from dsa_templates import DSATemplates

if __name__ == "__main__":
    dsa = DSATemplates()

    # 1️⃣ Two Pointers
    print("Is Palindrome (racecar):", dsa.is_palindrome("racecar"))

    # 2️⃣ Sliding Window
    print("Max Sum Subarray (k=3):", dsa.max_sum_subarray([1,2,3,4,5], 3))

    # 3️⃣ Fast & Slow Pointers
    n1, n2, n3 = dsa.ListNode(1), dsa.ListNode(2), dsa.ListNode(3)
    n1.next, n2.next, n3.next = n2, n3, n1  # cycle
    print("Has Cycle:", dsa.has_cycle(n1))

    # 4️⃣ Merge Intervals
    print("Merged Intervals:", dsa.merge_intervals([[1,3],[2,6],[8,10],[15,18]]))

    # 5️⃣ Binary Search
    print("Binary Search (5): Index =", dsa.binary_search([1,3,5,7,9], 5))

    # 6️⃣ DP
    print("Climb Stairs (n=5):", dsa.climb_stairs(5))

    # 7️⃣ BFS
    graph = {0:[1,2], 1:[3], 2:[4]}
    print("Graph BFS:", end=" ")
    dsa.bfs(0, graph)
    print()

    # 8️⃣ DFS
    print("Graph DFS:", end=" ")
    dsa.dfs(0, graph)
    print()

    # 9️⃣ Union-Find
    uf = dsa.UnionFind(5)
    uf.union(0,1); uf.union(1,2)
    print("UnionFind 0 and 2 connected?", uf.find(0)==uf.find(2))

    # 🔟 Backtracking
    print("Subsets of [1,2]:", dsa.subsets([1,2]))

    # 1️⃣1️⃣ Monotonic Stack
    print("Next Greater:", dsa.next_greater_element([2,1,2,4,3]))

    # 1️⃣2️⃣ Matrix DFS
    grid = [[1,1,0],[1,0,1],[0,1,1]]
    visited = [[False]*3 for _ in range(3)]
    dsa.dfs_matrix(grid, 0, 0, visited)
