'''
UNDERSTAND:
- Inputs an array of ints
- Outputs an int
- Core logic:
    - Find the max area and return it, by measuring width and height from given array
    - Width should be right - left
    - Height should be nums[right] - nums[left]

PLAN:
- Create function 
- Make n = len(height)
- Make left = 0
- Make right = n - 1
- Make max = 0
- While as long as left < right:
    - Set width = right - left
    - Set height = min(nums[right], nums[left])
    - Set area = width * height
    - Set res = maximum res and area
    - If nums[right] > nums[left]:
        - left++
    - Else:
        - right--
- Return res

IMPLEMENT:
'''

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = 0
        right = n - 1
        res = 0

        while(left < right):
            width = right - left
            height = min(heights[right], heights[left])
            area = width * height
            res = max(area, res)

            if(heights[right] > heights[left]):
                left += 1
            else:
                right -= 1
        
        return res



