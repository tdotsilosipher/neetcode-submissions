class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        complement = {")" : "(", "}" : "{", "]" : "["}

        for i in s:
            # if it is the end 
            if i in complement:
                if stack and stack[-1] == complement[i]:
                    stack.pop()
                else:
                    return False
            # add to stack if it is not end 
            else:
                stack.append(i)
        if stack:
            return False
        return True
            