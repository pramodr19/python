class Solution:
    def p1(self, n):
        for i in range(n):
            for j in range(n):
                print("*", end="")
            print()
sol = Solution()
sol.p1(5)