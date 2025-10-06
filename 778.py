class Solution(object):
    def swimInWater(self, grid):
        n = len(grid)
        left, right = 0, n * n - 1

        def canReach(t):
            if grid[0][0] > t:
                return False
            visited = [[False] * n for _ in range(n)]
            visited[0][0] = True
            stack = [(0, 0)]
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            while stack:
                x, y = stack.pop()
                if x == n - 1 and y == n - 1:
                    return True
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and not visited[nx][ny] and grid[nx][ny] <= t:
                        visited[nx][ny] = True
                        stack.append((nx, ny))
            return False

        while left < right:
            mid = (left + right) // 2
            if canReach(mid):
                right = mid
            else:
                left = mid + 1

        return left
    
if __name__ == "__main__":
    print(Solution().swimInWater([[0,2],[1,3]]))  
    print(Solution().swimInWater([[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]))