class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        op = "+"
        num = 0

        for i,c in enumerate(s):
            if c.isdigit(): 
                num = (num * 10) + int(c)

            # if see a new op OR last char, apply old op and set old_op = this op
            if c in "+-*/" or i == len(s) - 1: 
                if op == "+":
                    stack.append(num)
                elif op == "-":
                    stack.append(-num)
                elif op == "*":
                    stack.append(num * stack.pop())
                else:
                    stack.append(int(stack.pop() / num))

                num = 0
                op = c

        return sum(stack)
            
            



