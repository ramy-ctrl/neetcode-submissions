class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        i=0
        while i<len(nums):
            if nums[i] not in dic:
                dic[nums[i]]=i
            elif (nums[i] in dic) and (nums[i] == target-nums[i]):
                return [dic[nums[i]],i]
            i+=1
        for key in dic:
            if target-key in dic and dic[key]!=dic[target-key]:
                return [dic[key],dic[target-key]]