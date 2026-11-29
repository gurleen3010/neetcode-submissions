class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        resultantSet = []
        nums.sort()

        def subsetsWithDup_(nums: List[int], result: List[int], idx: int) -> None:
            if idx == len(nums):
                resultantSet.append(result.copy())
                return

            
            result.append(nums[idx])
            subsetsWithDup_(nums, result, idx + 1)
            result.pop()

            while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                idx += 1

            subsetsWithDup_(nums, result, idx + 1)


        subsetsWithDup_(nums, [], 0)

        return resultantSet