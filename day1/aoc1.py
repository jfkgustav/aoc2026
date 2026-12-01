f = open("input1.txt", "r")
table = dict()
s = set()
for line in f:
    line = line.strip()
    if line in s:
        table[line] += 1
    else:
        s.add(line)
        table[line] = 1

highest = sorted(table, key=table.get, reverse=True)[:3]
lowest = sorted(table, key=table.get)[:3]

total1 = 1
for h in highest:
    total1 *= int(h)

total2 = 1
for l in lowest:
    total2 *= int(l)
    
print(total1, total2)
