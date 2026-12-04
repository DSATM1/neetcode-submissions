from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_index = {ch: idx for idx, ch in enumerate(s)}
        result: List[int] = []

        start = 0
        end = 0

        for idx, ch in enumerate(s):
            end = max(end, last_index[ch])
            if idx == end:
                result.append(end - start + 1)
                start = idx + 1

        return result