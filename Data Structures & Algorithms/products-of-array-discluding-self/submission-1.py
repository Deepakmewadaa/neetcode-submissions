class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        pre = []
        suf = []
        p, s = 1, 1
        for i in range(len(nums)):
            pre.append(p)
            p*=nums[i]
        for j in range(len(nums)-1, -1, -1):
            suf.append(s)
            s*=nums[j]
        # print(pre)
        # print(suf)
        for k in range(len(nums)):
            output.append(pre[k]*suf[len(nums)-k-1])
        return output