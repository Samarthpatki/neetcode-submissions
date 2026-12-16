class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        result =[]

        while columnNumber > 0 : 
            #shift from 1 indexed (1..26) to 0 indexed (0..25)
            columnNumber -= 1

            #extract the right most character
            remainder = columnNumber % 26
            result.append(chr(ord('A')+remainder))

            columnNumber //= 26
        return "".join(reversed(result))


        