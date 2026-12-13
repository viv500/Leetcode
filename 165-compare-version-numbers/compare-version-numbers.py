class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = [int(c) for c in version1.split(".")]
        v2 = [int(c) for c in version2.split(".")]
        index = 0

        for n1, n2 in zip(v1, v2):
            if n1 > n2: return 1
            if n2 > n1: return -1
            index += 1

        remaining_v1 = sum(v1[index:])
        remaining_v2 = sum(v2[index:])

        if remaining_v1 > remaining_v2: return 1
        elif remaining_v1 < remaining_v2: return -1
        else: return 0
