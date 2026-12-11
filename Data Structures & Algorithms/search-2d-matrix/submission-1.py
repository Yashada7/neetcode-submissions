class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        flat_matrix = [num for row in matrix for num in row]
        left = 0
        right = len(flat_matrix)-1
        while left<=right:
            mid = (left+right)//2
            if target == flat_matrix[mid]:
                return True
            elif target < flat_matrix[mid]:
                right = mid - 1
            else:
                left = mid + 1
        return False
        