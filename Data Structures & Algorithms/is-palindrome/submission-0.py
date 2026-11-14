'''
UNDERSTAND:
- Inputs a string
- Outputs a boolean
- Core logic:
    - We need to find if a string is considered a palindrome
    - Use two pointers to figure out if string is palindrome
    - Keep moving by 1 if we reach a space
- Edge case:
    - Empty string => true
    - 1 letter string => true

PLAN:
- Create a function and handle edge cases
- Make left = 0 and right = len(s) - 1
- Make a set of characters that are punctuations and space
- While over array as long as left is not greater than right:
    - Check to see if left has any characters in set
        - If yes, left++
        - If no, Check to see if right currently has any characters in set
            - If yes, right--
            - If no, Check to see if both letters are equal:
                - If yes, continue
                - If no, return false
- If loop ends, return true

IMPLEMENT:
'''

class Solution:
    def isPalindrome(self, s: str) -> bool:
        if(not s):
            return True
        if(len(s) == 1):
            return True
        
        left = 0
        right = len(s) - 1

        while(left < right):
            # print(s[left], s[right])
            if(s[left].isalpha() or s[left].isdigit()):
                if(s[right].isalpha() or s[right].isdigit()):
                    if(s[left].lower() == s[right].lower()):
                        left += 1
                        right -= 1
                        continue
                    else:
                        return False
                else:
                    right -= 1
            else:
                left += 1

        return True
