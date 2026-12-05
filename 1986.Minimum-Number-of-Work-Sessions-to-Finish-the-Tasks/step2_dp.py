import functools

class Solution:
    def minSessions(self, tasks: list[int], sessionTime: int) -> int:
        all_finished = (1 << len(tasks)) - 1

        @functools.cache
        def calculate_session(finished):
            if finished == all_finished:
                return (0, 0)

            best = (float("inf"), float("inf"))
            for i in range(len(tasks)):
                if 1 << i & finished:
                    continue

                next_finished = finished | (1 << i)
                num_sessions, used_time = calculate_session(next_finished)
                if used_time + tasks[i] <= sessionTime:
                    used_time += tasks[i]
                else:
                    used_time = tasks[i]
                    num_sessions += 1
                best = min(best, (num_sessions, used_time))

            return best

        return calculate_session(0)[0] + 1
