from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        op, cl = n, n
        result = []
        miniStr = []

        # if op = 0 and cl = 0
        # return wrong branch: op > cl

        def generateString(miniStr: List[str], op: int, cl: int) -> None:
            if op > cl:
                return

            if op == 0 and cl == 0:
                result.append(''.join(miniStr.copy()))
                return

            if op > 0:
                miniStr.append('(')
                generateString(miniStr, op - 1, cl)
                miniStr.pop()

            if cl > 0:
                miniStr.append(')')
                generateString(miniStr, op, cl - 1)
                miniStr.pop()

        generateString(miniStr, op, cl)
        return result 