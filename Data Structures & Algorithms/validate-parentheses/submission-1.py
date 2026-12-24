class Solution:
    def isValid(self, s: str) -> bool:
        h = {']':'[', ')':'(', '}':'{'}
        stack = []
        for bra in s:
            if bra in ('{', '[', '('):
                stack.append(bra)
            else:
                if len(stack) == 0:
                    return False
                top = stack.pop()
                if top != h[bra]:
                    return False
        if len(stack) != 0:
            return False
        return True