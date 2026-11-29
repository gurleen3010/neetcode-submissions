class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Essence of Boyer Moore Voting algo is:
        # Even if multiple distinct elements come the majority ele > all other elements combined
        # So, it is going to survive all the cancellation and emerge as the final most occurring element
        # But if cases don't guarantee the occurrence of the majority elemnet
        # Do the above and then iterate the [] to verify
        res = 0
        count = 0

        for num in nums:
            if count == 0:
                res = num

            if res == num:
                count += 1
            else:
                count -= 1

        return res
