import random

n = int(input())
mx_dist = 0
a = [(random.randint(-50, 50), random.randint(-50, 50)) for _ in range(n)]
for x, y in a:
    if x < 0 and y > 0:
        dist = (x ** 2 + y ** 2) ** 0.5
        if dist > mx_dist:
            mx_dist = dist
            print(x, y, dist)
print(mx_dist)
