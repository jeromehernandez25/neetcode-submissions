class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # Iterate through the tokens array once. 
        # Push operands onto the stack and when an operator is 
        # encountered, pop the top 2 operands of the stack and perform
        # the corresponding arithmetic, and push result back onto the stack
        stack = []
        ops = set("+-*/")

        for t in tokens:
            if t in ops:
                t2 = stack.pop()
                t1 = stack.pop()

                if t == "+":
                    stack.append(t1 + t2)
                elif t == "-":
                    stack.append(t1 - t2)
                elif t == "*":
                    stack.append(t1 * t2)
                else:
                    if t2 == 0:
                        raise ValueError("Division by zero in expression")
                    
                    # Division truncates toward zero
                    stack.append(int(t1 / t2))

            else:
                stack.append(int(t))
        
        return stack.pop()
