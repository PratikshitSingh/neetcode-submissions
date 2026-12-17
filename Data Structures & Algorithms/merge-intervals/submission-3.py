class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        1. sort based on start time
        2. compare: IF e_i-1 > s_i: then merge
        3. ELSE: move insert in res

        T: O(N logN)
        S: O(1)
        """
        res = []
        intervals = sorted(intervals, key = lambda x:x[0])
        current_start, current_end = intervals[0]

        for next_start, next_end in intervals[1:]:
            if current_end >= next_start:
                current_end = max(next_end, current_end)
            else:
                res.append([current_start, current_end])
                current_start, current_end = next_start, next_end
        res.append([current_start, current_end])
        return res
