class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # for i in range(len(matrix)):
        #     l, r = 0, len(matrix[0])-1
        #     while l<=r:
        #         mid = (l+r)//2
        #         if matrix[i][mid]==target:
        #             return True
        #         elif matrix[i][mid]>target:
        #             r = mid-1
        #         else:
        #             l = mid+1
        # return False


        m, n = len(matrix), len(matrix[0])
        l, r = 0, m*n-1

        while l<=r:
            mid = (l+r)//2
            val = matrix[mid//n][mid%n]
            if val == target:
                return True
            elif val>target:
                r = mid-1
            else:
                l = mid+1
        return False