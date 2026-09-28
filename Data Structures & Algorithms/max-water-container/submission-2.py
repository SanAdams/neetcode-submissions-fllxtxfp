class Solution:
    def maxArea(self, heights: List[int]) -> int:
        current_area = 0
        current_max_area = 0
        left, right = 0, len(heights) - 1

        while left < right:
            if heights[left] > heights[right]:
                current_area = (right - left) * heights[right]
                current_max_area = max(current_area, current_max_area)
                right -= 1 
            else:
                current_area = (right - left) * heights[left]
                current_max_area = max(current_area, current_max_area)
                left += 1 
        
        return current_max_area