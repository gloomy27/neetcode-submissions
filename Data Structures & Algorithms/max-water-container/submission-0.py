class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        area = 0
        for i in range(len(height)):
            current_area = abs(right - left) * min(height[left], height[right])
            area = max(area, current_area)
            if (height[left] < height[right]):
                left += 1
            elif (height[left] > height[right]):
                right -= 1
            else:
                left+=1
                right-=1
                
        return area