class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h = {}
        if not nums:
            return 0
        nums.sort()
        ans = 1
        maxi = 1

        for i in range(1,len(nums)):
            if nums[i-1] == nums[i]:
                continue

            elif nums[i-1] + 1 == nums[i]:
                ans += 1
                maxi = max(ans, maxi)
            else:
                ans = 1
        return maxi