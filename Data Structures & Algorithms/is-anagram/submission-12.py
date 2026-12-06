'''
UNDERSTAND:
- Inputs 2 strings
- Outputs a bool
- Core logic: find out if a certain string has the same amount of letters
- Edge case:
    - If length of characters is 1 -> return if s == t
    - Return len(s) == len(t)

PLAN:
- Create function and handle edge cases
- Create two empty hashmaps
- Create a loop where each letter would be placed in their respective hashmaps
- Find out if the hashmaps have the same values

IMPLEMENT:
'''

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        if(len(s) == 1 and len(t) == 1):
            return s == t

        hashmapS = {}
        # hashmapT = {}

        for i in range(len(s)):
            if(s[i] not in hashmapS):
                hashmapS.update({s[i] : 1})
            else:
                hashmapS.update({s[i] : hashmapS.get(s[i]) + 1 })

        for i in range(len(t)):
            if(t[i] in hashmapS and hashmapS.get(t[i]) > 0):
                hashmapS.update({t[i] : hashmapS.get(t[i]) - 1 })
            else:
                return False
        
        return True