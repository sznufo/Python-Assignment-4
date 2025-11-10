# Python 과제 #4
# 과제 #25 ~ # 31

# 25
keys = input().split()
values = list(map(int, input().split()))
output = dict(zip(keys, values))
print(output)

# 26
park = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print(park['english'], park['science'])

# 27
kim = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
for key in kim:
    kim[key] = 100
print(kim)

# 28
lee = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
if 'english' in lee:
    del lee['english']
print(lee)

# 29
lim = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
for key, value in lim.items():
    print(key, value)

# 30
choi = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
high_scores = [key for key, value in choi.items() if value >= 90]
print(high_scores)

# 31
yoo = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
average = sum(yoo.values()) / len(yoo)
print('평균:', average)