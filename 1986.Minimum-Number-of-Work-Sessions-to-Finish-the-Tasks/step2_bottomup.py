class Solution:
    def minSessions(self, tasks: list[int], sessionTime: int) -> int:
        all_finished = (1 << len(tasks)) - 1

        min_sessions = [(float("inf"), float("inf"))] * (1 << len(tasks))
        min_sessions[0] = (0, 0)

        for finished in range(all_finished):
            num_sessions, used_time = min_sessions[finished]

            for i in range(len(tasks)):
                if (1 << i) & finished:
                    continue

                next_finished = finished | (1 << i)

                if used_time + tasks[i] <= sessionTime:
                    next_state = (num_sessions, used_time + tasks[i])
                else:
                    next_state = (num_sessions + 1, tasks[i])

                min_sessions[next_finished] = min(min_sessions[next_finished], next_state)

        return min_sessions[all_finished][0] + 1
