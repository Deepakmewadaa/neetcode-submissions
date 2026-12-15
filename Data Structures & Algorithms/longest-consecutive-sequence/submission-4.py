class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h = {}
        for num in nums:
            h[num]=1
        maxi = 0

        for num in h:
            if num-1 not in h:
                ans = 1
                while num+ans in h:
                    ans+=1
                maxi = max(maxi, ans)
        return maxi 