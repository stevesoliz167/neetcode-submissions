class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = {}


        # Ciunt frequency of each character
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1

        # Return first index whose character appears once 
        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i

        #No unique character found
        return -1
        