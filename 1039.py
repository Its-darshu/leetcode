#1039. Minimum Score Triangulation of Polygon


class Solution(object):
    def minScoreTriangulation(self, values):
        n = len(values)
        dp = [[0] * n for _ in range(n)]
    
        # gap = length of interval
        for gap in range(2, n):  
            for i in range(n - gap):
                j = i + gap
                dp[i][j] = float("inf")
                for k in range(i + 1, j):
                    dp[i][j] = min(dp[i][j],
                                   dp[i][k] + dp[k][j] + values[i] * values[j] * values[k])
    
        return dp[0][n-1]

if __name__ == "__main__":
    solution = Solution()
    print(solution.minScoreTriangulation([2, 2, 3, 4]))  
    print(solution.minScoreTriangulation([4, 2, 3, 4]))  
    print(solution.minScoreTriangulation([1, 2, 3]))
