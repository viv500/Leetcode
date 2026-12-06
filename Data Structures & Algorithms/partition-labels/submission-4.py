from collections import defaultdict
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_index = defaultdict(int)
        for i, c in enumerate(s):
            last_index[c] = i

        result = []
        start = end = 0

        for i, c in enumerate(s):
            end = max(end, last_index[s[i]])

            if end == i:
                result.append(end - start + 1)
                start = i + 1

        return result
