class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # O(N) space method
        # h = {}
        # for i in range(len(nums)):
        #     if nums[i] in h:
        #         return nums[i]
        #     else:
        #         h[nums[i]] = True

        s, f = 0, 0

        while True:
            s = nums[s]
            f = nums[nums[f]]
            if s == f:
                break
        s2 = 0
        while s != s2:
            s = nums[s]
            s2 = nums[s2]
        return s2
        