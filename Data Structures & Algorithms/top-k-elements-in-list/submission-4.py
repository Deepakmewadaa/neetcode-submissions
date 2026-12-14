class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        output = []
        freq = {}
        for i in range(len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] = 1
            else:
                freq[nums[i]]+=1
        
        arr = [ [] for i in range(10**4+1)]
        for key, value in freq.items():
            arr[value].append(key)
        
        for j in range(len(arr)-1, -1, -1):
        
            if arr[j]:
                while k:
                    for i in arr[j]:
                        output.append(i)
                        k-=1
                    break
        # print(arr)
        return output