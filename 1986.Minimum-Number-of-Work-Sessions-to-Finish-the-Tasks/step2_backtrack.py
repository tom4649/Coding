import functools

class Solution:
    def minSessions(self, tasks: list[int], sessionTime: int) -> int:
        tasks.sort()
        num_sessions = float("inf")
        sessions = []

        def backtrack(index):
            nonlocal num_sessions

            if len(sessions) >= num_sessions:
                return

            if index == len(tasks):
                num_sessions = len(sessions)
                return

            seen_used_time = set()
            for i in range(len(sessions)):
                if sessions[i] in seen_used_time:
                    continue
                if sessions[i] + tasks[index] > sessionTime:
                    continue
                seen_used_time.add(sessions[i])
                sessions[i] += tasks[index]
                backtrack(index + 1)
                sessions[i] -= tasks[index]

            sessions.append(tasks[index])
            backtrack(index + 1)
            sessions.pop()

        backtrack(0)
        return num_sessions


