import functools

class Solution:
    def minSessions(self, tasks: list[int], sessionTime: int) -> int:
        all_finished = (1 << len(tasks)) - 1

        @functools.cache
        def calculate_session(remaining_time, finished):
            if finished == all_finished:
                return 0

            num_session = float("inf")
            for i in range(len(tasks)):
                if 1 << i & finished:
                    continue
                next_finished = finished | (1 << i)
                if remaining_time >= tasks[i]:
                    num_session = min(num_session, calculate_session(remaining_time - tasks[i], next_finished))
                else:
                    num_session = min(num_session, 1 + calculate_session(sessionTime - tasks[i], next_finished))

            return num_session

        return calculate_session(0, 0)
