class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        sum = 0
        left, right = 0, len(numbers) - 1
        
        while left < right:
            sum = numbers[left] + numbers[right]
            # mid = math.ceil((left + right) / 2)
            if sum > target:
                right -= 1
            elif sum < target:
                left += 1
            else: 
                break
    
        return [left + 1, right + 1]