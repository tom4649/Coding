class Solution:
    def minSessions(self, tasks: list[int], sessionTime: int) -> int:
        if not tasks:
            return 0

        num_sessions = 1
        used_time = 0
        tasks.sort()
        for task_time in tasks:
            if used_time + task_time > sessionTime:
                num_sessions += 1
                used_time = task_time
            else:
                used_time += task_time

        return num_sessions

