class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        if len(nums) == 3:
            if sum(nums) == 0:
                return [nums]
            else:
                return []
        result = []
        nums = sorted(nums)
        seen = set()
        
        for i in range(len(nums) - 2):
            j = i + 1
            k = len(nums) - 1
            while j < k :
                summ = nums[i] + nums[j] + nums[k]
                if summ == 0:
                    cur_set = tuple(sorted([nums[i],nums[j],nums[k]]))
                    if cur_set in seen:
                        pass
                    else:
                        seen.add(cur_set)
                        result.append(list(cur_set))
                    j += 1
                    k -= 1
                  
                    
                if summ < 0 :
                    j += 1
                if summ > 0 :
                    k -= 1
        return result
