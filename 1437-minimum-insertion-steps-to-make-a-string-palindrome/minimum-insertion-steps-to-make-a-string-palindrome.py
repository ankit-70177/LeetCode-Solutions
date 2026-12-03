class Solution:
    def minInsertions(self, s: str) -> int:
        dp=[]
        for i in range(len(s)):
            dp.append([-1]*len(s))
        def fun(i,j):
            if i>=j:
                return 0
            elif dp[i][j]!=-1:
                return dp[i][j]
            elif s[i]==s[j]:
                dp[i][j]=fun(i+1,j-1)
            else:
                dp[i][j]=1+min(fun(i+1,j),fun(i,j-1))
            return dp[i][j]
        return fun(0,len(s)-1)