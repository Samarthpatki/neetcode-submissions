from collections import deque
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = deque()
        totalsum = 0
        for i in operations:
            if i == "+":
               f1= scores[-1]
               f2 = scores[-2]
               sumt = int(f1) + int(f2)
               scores.append(sumt)
            elif i == "D":
                f3 = int(scores[-1]) * 2
                scores.append(f3)
            elif i == "C":
                scores.pop()
            else : 
                scores.append(i)
        return sum(int(x) for x in scores)




        