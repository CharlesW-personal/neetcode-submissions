class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m = len(matrix) # rows
        n = len(matrix[0]) #cols
        mn = m*n
        l,r = 0, mn-1

        while l <= r:

            mid = (l+r) // 2
            i = (mid // n) # row
            j = (mid % n) # col
            print(mid,l,r,matrix[i][j])

            if target < matrix[i][j]:
                r = mid -1

            elif target > matrix[i][j]:
                l = mid + 1

            elif target == matrix[i][j]:
                return True
        
        return False