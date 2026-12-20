class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1
        mini_index = -1
        mini = float('inf')
        while l<=r:
            mid = (l+r)//2
            if nums[l] <= nums[mid]:
                if nums[l]<mini:
                    mini = nums[l]
                    mini_index = l
                l=mid+1
            if nums[mid] < nums[r]:
                
                if nums[mid] < mini:
                    mini = nums[mid]
                    mini_index = mid
                r=mid-1

        s1, e1, s2, e2 = mini_index, len(nums)-1, 0, mini_index-1
        print(s1,e1,s2,e2)
        while s1<=e1:
            mid = (s1+e1)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                e1 = mid-1
            else:
                s1 = mid+1
        while s2<=e2:
            mid = (s2+e2)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                e2 = mid-1
            else:
                s2 = mid+1
        return -1