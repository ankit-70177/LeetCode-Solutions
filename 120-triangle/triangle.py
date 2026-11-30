class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp=[]
        for i in range(len(triangle)):
            dp.append([None]*len(triangle[i]))
        def fun(i,j):
            if i>=len(triangle) or j>=len(triangle[i]):
                return 0
            if dp[i][j]==None:
                left=fun(i+1,j)+triangle[i][j]
                right=fun(i+1,j+1)+triangle[i][j]
                dp[i][j]=min(left,right)
            return dp[i][j]
        return fun(0,0)