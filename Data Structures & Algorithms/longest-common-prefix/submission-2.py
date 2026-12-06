class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        rang = 0
        sorted_strs = sorted(strs, key = len)
        while True:
            compare = sorted_strs[0][0:rang]
            for i in range(1, len(sorted_strs)):
                if strs[i].startswith(compare):
                    continue
                return prefix
            prefix = compare
            if prefix == sorted_strs[0]:
                break
            rang += 1
        return prefix

        