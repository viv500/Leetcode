from collections import defaultdict
class Solution:
    def findDuplicate(self, paths: list[str]) -> list[list[str]]:
        content_paths = defaultdict(list)

        for p in paths:
            path, *file_paths = p.split()

            for f in file_paths:
                file_name, _, content = f.partition("(")

                content = content[:-1]
                file_name = path + "/" + file_name

                content_paths[content].append(file_name)

        return [c for c in content_paths.values() if len(c) >= 2]

        