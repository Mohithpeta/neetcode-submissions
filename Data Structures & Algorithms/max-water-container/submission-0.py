class Solution:
    def maxArea(self, heights: list[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_area = 0
        while i < j < len(heights):
            area = min(heights[i], heights[j]) * (j - i)
            max_area = max(max_area , area)
            if heights[i] <= heights [j]:
                i+= 1
            elif heights[j] <= heights[i]:
                j -= 1
        return max_area