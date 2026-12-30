import random

n, m = int(input()), int(input())
fa = open('lab15a.txt', 'w')
fb = open('lab15b.txt', 'w')
a = [[random.randint(-10, 10) for _ in range(n)] for _ in range(m)]
b = [[random.randint(-10, 10) for _ in range(n)] for _ in range(m)]

for line in a:
    s = ' '.join(map(str, line))
    fa.write(s + '\n')

for line in b:
    s = ' '.join(map(str, line))
    fb.write(s + '\n')

fa.close()
fb.close()

c = []
for i in range(m):
    row_c = []
    for j in range(n):
        row_c.append(a[i][j] + b[i][j])
    c.append(row_c)

ct = []
for j in range(n):
    row_t = []
    for i in range(m):
        row_t.append(c[i][j])
    ct.append(row_t)

fa = open('lab15a.txt')
fb = open('lab15b.txt')

print('Матрица А')
for l in fa:
    print(l.strip())
print('Матрица B')
for l in fb:
    print(l.strip())

fa.close()
fb.close()

fc = open('fc.txt', 'w')
fc.write('Матрица C = A + B:\n')
for row in c:
    fc.write(' '.join(map(str, row)) + '\n')

fc.write('Транспонированная матрица:\n')
for row in ct:
    fc.write(' '.join(map(str, row)) + '\n')
fc.close()

fc = open('fc.txt')
for line in fc:
    print(line.strip())
fc.close()

'''Пример входных данных:
3
2
Пример выходных данных:
Матрица А
9 2 0
10 0 0
Матрица B
10 -5 8
-1 -7 -10
Матрица C = A + B:
19 -3 8
9 -7 -10
Транспонированная матрица:
19 9
-3 -7
8 -10'''
