class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        if len(asteroids) <= 1:
            return asteroids

        stack = []

        for i in asteroids:
            intact_asteroid = True

            while intact_asteroid and stack and stack[-1] > 0 and i < 0:
                if abs(stack[-1]) < abs(i):
                    stack.pop()
                elif abs(stack[-1]) == abs(i):
                    stack.pop()
                    intact_asteroid  = False
                else:
                    intact_asteroid = False

            if intact_asteroid:
                stack.append(i)

        return stack