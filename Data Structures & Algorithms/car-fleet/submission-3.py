class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # h = {}
        # for i in range(len(position)):
        #     h[position[i]]=speed[i]
        # h = {k:v for k, v in sorted(h.items(), key=lambda item:item[0])}
        # i = 0
        # for k, v in h.items():
        #     position[i] = k
        #     speed[i] = v
        #     i+=1
        
        # stack = []
        # for i in range(len(position)-1, -1, -1):
        #     if stack:
        #         if stack[-1][1] < speed[i]:
        #             if (stack[-1][0]-position[i])/(speed[i]-stack[-1][1]) <= (target-stack[-1][0])/stack[-1][1]:
        #                 continue
        #                 # stack[-1][0] = stack[-1][0] + (stack[-1][1])*(stack[-1][0]-position[i])/(speed[i]-stack[-1][1])
        #             else:
        #                 stack.append([position[i], speed[i]])
        #         else:
        #             stack.append([position[i], speed[i]])
        #     else:
        #         stack.append([position[i], speed[i]])
        
        # print(stack)
        # return len(stack)

        cars = sorted(zip(position, speed), reverse=True)
        stack = []
        for pos, speed in cars:
            t = (target-pos)/speed
            if not stack or t>stack[-1]:
                stack.append(t)
        return len(stack)