class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights)-1
        maxi = float('-inf')

        while i<j:
            l = j-i
            h = min(heights[j], heights[i])
            curr = l*h
            maxi = max(maxi, curr)
            if heights[i] < heights[j]:
                i+=1
            elif heights[i] > heights[j]:
                j-=1
            else:
                i+=1
        return maxi
