class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        stack = []

        for day, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]: 
                previous_day = stack.pop()
                days_apart = day - previous_day
                answer[previous_day] = days_apart
            stack.append(day)
        return answer
