class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        resultantSet = []

        def permuteUnique_(result: List[int], pick: List[bool]) -> None:
            if len(result) == len(nums):
                resultantSet.append(result.copy())
                return

            i = 0

            while i < len(nums):
                if i > 0 and nums[i - 1] == nums[i] and not pick[i - 1]:
                    i += 1
                    continue
                if not pick[i]:
                    pick[i] = True
                    result.append(nums[i])
                    permuteUnique_(result, pick)
                    result.pop()
                    pick[i] = False
                
                i += 1

        nums.sort()
        permuteUnique_([], [False] * len(nums))

        return resultantSet