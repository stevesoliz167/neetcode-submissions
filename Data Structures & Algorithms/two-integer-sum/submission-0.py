from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # value -> index

        for i, num in enumerate(nums): 
            need = target - num # complement needed to reach target

            if need in seen:
                return [seen[need], i] # smaller index comes first

            seen[num] = i # store current number after checking

        return [] # fallback, through problem guarantees one solution

