class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stack = []
        output = ""

        for ch in s:
            if ch == "(":
                # TODO 1: should this "(" be added to output?
                if stack and len(stack) > 0:
                    output += ch
                stack.append(ch)
            else:
                stack.pop()
                # TODO 2: should this ")" be added to output?
                if stack and len(stack) > 0:
                    output += ch

        return output