d = {}
d['Россия'] = '17.1'  # млн. кв. км.
d['США'] = '9.9'
d['Китай'] = '9.6'
d['Индия'] = '3.2'
d['Канада'] = '9.9'
d['Австралия'] = '7.6'
print(d)

c = input().strip()
for i in d:
    print(i, ':', d[i])
if c not in d:
    print('Такой страны нет в списке')

d1 = {}
for key, val in d.items():
    d1.setdefault(val, []).append(key)
print(d1)
