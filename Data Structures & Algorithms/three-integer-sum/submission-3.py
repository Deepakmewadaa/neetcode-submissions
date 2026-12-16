class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # BRUTE FORCE

        # ans = []
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         for k in range(j+1, len(nums)):
        #             s = nums[i]+nums[j]+nums[k]
        #             if s==0 :
        #                 curr = [nums[i], nums[j], nums[k]]
        #                 curr.sort()
        #                 if curr not in ans:
        #                     ans.append(curr)
        # return ans


        # ans = set()
        # for i in range(len(nums)):
        #     h = {}
        #     for j in range(i+1, len(nums)):
        #         re = -nums[i]-nums[j]
        #         if re in h:
        #             curr = tuple(sorted([re, nums[i], nums[j]]))
        #             ans.add(curr)
        #         h[nums[j]]=j
            
        # return [list(t) for t in ans]

        nums.sort()
        ans = set()
        for i in range(len(nums)):
            target = -nums[i]
            j, k = 0, len(nums)-1
            while j<k and j!=i and k!=i:
                if nums[j] + nums[k] == target:
                    curr = tuple(sorted([nums[i], nums[j], nums[k]]))
                    ans.add(curr)
                    j+=1
                elif nums[j] + nums[k] > target:
                    k-=1
                else:
                    j+=1
        return [list(t) for t in ans]





