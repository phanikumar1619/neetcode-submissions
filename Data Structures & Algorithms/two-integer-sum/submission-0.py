class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = 0
        list1 = []
        for i in range(len(nums)):
            for j in range(i+1 , len(nums)):
                result = nums[i] + nums[j]
                if target == result:
                    list1.append(i)
                    list1.append(j)
        return list1