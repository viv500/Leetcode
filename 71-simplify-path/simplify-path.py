class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        split = path.split("/")

        for c in split:
            if not c or c == ".": continue
            if c == "..":
                if stack: stack.pop()
            else: stack.append(c)

        return "/" + "/".join(stack)