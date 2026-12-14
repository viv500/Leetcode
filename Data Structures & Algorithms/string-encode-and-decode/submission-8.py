class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []

        for s in strs:
            result.append(f"{len(s)}#{s}")

        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        index = 0
        num = 0

        while index < len(s):
            c = s[index]

            if c.isdigit():
                num = (num * 10) + int(c)
                index += 1
            else: # a #
                index += 1
                result.append(s[index:index + num])
                index += num
                num = 0

        return result

