from functools import reduce

lines = []

with open('01.input', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

count = {}

for line in lines:
    count[line] = count.get(line, 0) + 1

print(count)
sorted_count = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
print(sorted_count)
print(sorted_count.keys())
top3 = [int(v) for v in sorted_count][:3]
print(top3)
product = reduce(lambda acc, x: acc * x, top3)
print(product)
