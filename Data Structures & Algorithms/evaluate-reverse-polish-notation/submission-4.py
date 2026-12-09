class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack=[]       
        result=0

        for num in tokens:
            if num in "+-*/":
                if num=="+":
                    result=int(stack[-2])+int(stack[-1])
                elif num=="-":
                    result=int(stack[-2])-int(stack[-1])
                elif num=="*":
                    result=int(stack[-2])*int(stack[-1])
                elif num=="/":
                    result=int(int(stack[-2])/int(stack[-1]))
                stack.pop()
                stack.pop()
                stack.append(result)
            else:
                stack.append(num)

        return int(stack[-1])
            