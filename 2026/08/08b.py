
lines = []

with open('08.test', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

seed = lines[0].split(' ')[1]
start = int(lines[1].split(' ')[-1]) + 100000000000000
length = int(lines[2].split(' ')[-1])

# print(seed, start, length)

step = 1
s = seed

while len(s) < (start + length):
    copy = (s[(step-1):(step-1)+step])[::-1]
    s += copy
    print(f'Step {step} (length {len(s)}):')
    # print(s)
    # print()
    step += 1


print(f'Password starting at {start}th letter, {length} letters long:')
print(s[(start-1):(start-1+length)])
