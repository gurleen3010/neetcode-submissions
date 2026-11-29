class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        resultantSet = set()
        nums.sort()

        def subsetsWithDup_(nums: List[int], result: List[int], idx: int) -> None:
            if idx == len(nums):
                resultantSet.add(tuple(result))
                return

            
            result.append(nums[idx])
            subsetsWithDup_(nums, result, idx + 1)
            result.pop()
            subsetsWithDup_(nums, result, idx + 1)


        subsetsWithDup_(nums, [], 0)

        return [list(x) for x in resultantSet]