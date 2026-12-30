class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        if not temperatures:
            return []

        if len(temperatures) == 1:
            return [0]

        if len(temperatures) == 2:
            if temperatures[1] > temperatures[0]:
                return [1, 0]
            return [0, 0]

        days_to_wait = [0] * len(temperatures)

        waiting_days = []

        for today in range(len(temperatures)):
            today_temperature = temperatures[today]

            while waiting_days and today_temperature > temperatures[waiting_days[-1]]:
                earlier_day = waiting_days.pop()
                days_to_wait[earlier_day] = today - earlier_day

            waiting_days.append(today)

        return days_to_wait