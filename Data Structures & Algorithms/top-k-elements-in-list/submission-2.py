class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        output = []
        freq = {}
        for i in range(len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] = 1
            else:
                freq[nums[i]]+=1
        
        
        while k:
            maxi, ans = float('-inf'), -1
            for key, value in freq.items():
                if value > maxi:
                    maxi, ans = value, key
            output.append(ans)
            del freq[ans]
            k-=1
        return output