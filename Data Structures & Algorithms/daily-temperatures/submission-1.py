class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = []
        for i in range(len(temperatures)-1,-1,-1):
            curr = temperatures[i]
            if len(stack)==0:
                stack.append((temperatures[i], i))
                ans.append(0)
                continue
            
            while len(stack)!=0 and stack[-1][0] <= curr:
                stack.pop()
            if len(stack)!=0:
                ans.append(stack[-1][1]-i)
                
            else:
                ans.append(0)
            stack.append((temperatures[i], i))
                
        return ans[::-1]