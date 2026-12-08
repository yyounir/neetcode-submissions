'''
UNDERSTAND:
- Inputs an array of ints
- Outputs an array of array of ints
- Core logic:
    - Find 3 numbers that add up to 0 and place them into an array
    - Find those 3 numbers and place them into different arrays

PLAN:
- Create a function
- Create empty array res
- Sort the given array - O(n) time space
- Do a for loop to iterate through the array
    - Have low pointer = 0
    - Have high pointer = length of numbers - 1
    - While as long as low <= high:
        - Check to see if i + low + high == 0
            - Added [i, low, high] to res array
            - low++
            - high--
            - Else low++
        - (after while loop ends, i++, already operated by current for loop)
- Return res

IMPLEMENT:
'''

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        n = len(nums)

        for i in range(n):
            
            if(nums[i] > 0): break
            elif(i > 0 and nums[i] == nums[i-1]): continue

            left = i + 1
            right = n - 1

            while(left < right):
                if(nums[i] + nums[left] + nums[right] == 0):
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while(left < right and nums[left] == nums[left - 1]):
                        left += 1
                    while(left < right and nums[right] == nums[right + 1]):
                        right -= 1
                elif (nums[i] + nums[left] + nums[right] < 0):
                    left += 1
                else:
                    right -= 1
            
        
        return res

