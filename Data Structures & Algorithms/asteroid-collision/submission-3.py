class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            if a > 0:
                stack.append(a)
            else:
                alive = True
                while stack and stack[-1] > 0:
                    b = stack.pop()
                    if a + b == 0:
                        alive = False
                        break
                    elif a + b > 0:
                        stack.append(b)
                        alive = False
                        break
                if alive:
                    stack.append(a)
        return stack