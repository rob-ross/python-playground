"""
150. Evaluate Reverse Polish Notation
Medium

You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:

The valid operators are '+', '-', '*', and '/'.
Each operand may be an integer or another expression.
The division between two integers always truncates toward zero.
There will not be any division by zero.
The input represents a valid arithmetic expression in a reverse polish notation.
The answer and all the intermediate calculations can be represented in a 32-bit integer.
 

Example 1:

Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
Example 2:

Input: tokens = ["4","13","5","/","+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6
Example 3:

Input: tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22
Explanation: ((10 * (6 / ((9 + 3) * -11))) + 17) + 5
= ((10 * (6 / (12 * -11))) + 17) + 5
= ((10 * (6 / -132)) + 17) + 5
= ((10 * 0) + 17) + 5
= (0 + 17) + 5
= 17 + 5
= 22
 

Constraints:

1 <= tokens.length <= 10**4
tokens[i] is either an operator: "+", "-", "*", or "/", or an integer in the range [-200, 200]
"""

class Solution:
    
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for t in tokens:
            # We check for operators first. 
            # In a typical RPN expression, operators are fewer than numbers,
            # but checking them is just a pointer comparison (very fast).
            match t:
                case '+':
                    stack.append(stack.pop() + stack.pop())
                case '-':
                    rhs = stack.pop()
                    lhs = stack.pop()
                    stack.append(lhs - rhs)
                case '*':
                    stack.append(stack.pop() * stack.pop())
                case '/':
                    rhs = stack.pop()
                    lhs = stack.pop()
                    stack.append(int(lhs / rhs))
                case _:
                    # If it's not an operator, it's a number.
                    stack.append(int(t))
        return stack[0]






    def evalRPN_Recursive(self, tokens: list[str]) -> int:
        # tokens can already be treated like a stack
        token = tokens.pop()
        if token in [ '+', '-', '*', '/']:
            rhs = self.evalRPN_Recursive(tokens)
            lhs = self.evalRPN_Recursive(tokens)
            if token == '+':
                return lhs + rhs
            if token == '-':
                return lhs - rhs
            if token == '*':
                return lhs * rhs
            return int(lhs / rhs)
        else:
            return int(token)
        
        
    
    

def t1() -> None:
    result = Solution().evalRPN_Recursive(["2", "1", "+", "3", "*"])
    assert result == 9
    
    result = Solution().evalRPN_Recursive(["4", "13", "5", "/", "+"])
    assert result == 6
    
    result = Solution().evalRPN_Recursive(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"])
    assert result == 22


def main():
    t1()


if __name__ == '__main__':
    main()
    
    