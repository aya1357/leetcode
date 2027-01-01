class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for num in nums:
            if val == num:
                continue

            nums[k] = num
            k += 1
        return k
