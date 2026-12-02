class Solution:
    def trap(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1

        left_max = 0
        right_max = 0
        total_water = 0

        while l < r:
            cur_water = 0
            if height[l] <= height[r]:
                # Update left_max
                left_max = max(left_max,height[l])
                cur_water = left_max - height[l]

                # Calculate water at l
                
                # Move l forward
                l += 1

            else:
                # Update right_max
                right_max = max(right_max, height[r])
                cur_water = right_max - height[r]
                r -= 1
                

                # Calculate water at r

                # Move r backward
            total_water += cur_water

        return total_water