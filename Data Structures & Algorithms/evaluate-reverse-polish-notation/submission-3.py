class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        arr = []
        ope = ('+', '-', '*', '/')
        for i in range(len(tokens)):
            if tokens[i] not in ope:
                arr.append(int(tokens[i]))
            else:
                if tokens[i] == '+':
                    num = arr[-2] + arr[-1]
                    
                elif tokens[i] == '-':
                    num = arr[-2] - arr[-1]
                    
                elif tokens[i] == '*':
                    num = arr[-2] * arr[-1]
                    
                else :

                    num = int(arr[-2] / arr[-1])
                    
                arr.pop()
                arr.pop()
                arr.append(num)
        return arr[-1]