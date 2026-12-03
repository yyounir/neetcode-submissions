'''
UNDERSTAND:
- Inputs a nums list:
- Outputs a boolean value
- Core logic:
    - Return a boolean value if a value appears more than once
- Edge cases:
    - Empty list -> False
    - 1 element -> False

PLAN:
- Create a function and handle edge cases
- Create an empty hashmap
- Loop over the nums array and check to see if a valueis in the hashmap:
    - If no, place in hashmap
    - If yes, return true
- At the end return false if the ,oop ends

IMPLEMENT:
'''

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}

        for i in range(len(nums)):
            if(nums[i] not in hashmap):
                hashmap.update({nums[i] : 1})
            else: 
                return True
        
        return False
        