class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        result = []
        path = []

        def backtrack(start):
            if start == len(s) or len(path) == 4:
                if start == len(s) and len(path) == 4:
                    result.append(".".join(path))
                
                return

            for i in range(start + 1, min(len(s) + 1, start + 4)):
                number_string = s[start:i]
                number = int(number_string)
                if number <= 255 and len(number_string) == len(str(number)):
                    path.append(number_string)
                    backtrack(i)
                    path.pop()

        backtrack(0)
        return result

