class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for asteroid in asteroids:
            if len(stack) > 0 and stack[-1] > 0 and asteroid < 0:
                    if abs(stack[-1]) > abs(asteroid):
                        continue
                    elif abs(stack[-1]) == abs(asteroid):
                        stack.pop()
                        continue
                    else:
                        while len(stack) > 0 and stack[-1] > 0 and asteroid < 0 and abs(stack[-1]) < abs(asteroid):
                            stack.pop()

                        if len(stack) == 0 or stack[-1] < 0:
                            stack.append(asteroid)
                        elif abs(stack[-1]) > abs(asteroid):
                            continue
                        elif abs(stack[-1]) == abs(asteroid):
                            stack.pop()
                            continue
                        
            else:
                stack.append(asteroid)

        return stack
