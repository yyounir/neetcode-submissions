'''
UNDERSTAND:
- Inputs an array of int
- Outputs an array of int of INDICIES
- Core logic:
    - Fetch two numbers from the array that will add up to the target
- Edge cases:
    - 2 elements in array, return those 2 elements

PLAN:
- Create function and validate code
- Create empty hashmap
- Create for loop, looping over the array
    - The compliment is when you subtract the current element from the target, and check to see if its in the array
    - 

IMPLEMENT:
'''

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if(len(nums) == 2):
            return [0, 1]
        
        hashmap = {}

        for i in range(len(nums)):
            # print(i)
            difference = target - nums[i]

            if(nums[i] in hashmap):
                return [hashmap.get(nums[i]), i]
            else:
                # print(difference, "wasnt in hashmap")
                hashmap.update({difference : i})

        print(hashmap)
        return [-1,-1]



