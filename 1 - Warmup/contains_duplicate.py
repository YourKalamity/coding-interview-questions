# Given an integer `nums`, return True if any value appears twice 
# in the array, and return false if every element is distinct.

class Solution:
    def contains_duplicate(self, nums: list[int]) -> bool:
        set_of_nums = set()
        for num in nums:
            if num in set_of_nums:
                return True
            set_of_nums.add(num)
        return False

