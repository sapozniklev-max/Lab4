from itertools import combinations

max_cells = 4*2
points = 10

items = {
    "r" : [25, 3],
    "p" : [15, 2],
    "a" : [15, 2],
    "m" : [20, 2],
    "i" : [5, 1],
    "k" : [15, 1],
    "x" : [20, 3],
    "t" : [25, 1],
    "f" : [15, 1],
    # "d" : [10, 1],
    "s" : [20, 2],
    "c" : [20, 2]
}

for i in items:
    # if i == "d": continue
    points -= items[i][0]
max_cells -= 1 #items["d"][1]
points += 10 # очки за антидот

def tabl_memo(items, max_cells, points):
    table = [[0] * max_cells for _ in range(len(items))]
    for ind_val, value in enumerate(items.values()):
        # print(ind_val, value)
        for ind_points in range(1, max_cells+1):
            if ind_val == 0:
                table[ind_val][ind_points-1] = 0 if ind_points < value[1] else value[0]
            else: 
                if value[1] > ind_points:
                    table[ind_val][ind_points-1] = table[ind_val-1][ind_points-1]
                else:
                    used = 0 if value[1] == ind_points else table[ind_val-1][ind_points-value[1]-1]
                    table[ind_val][ind_points-1] = max(table[ind_val-1][ind_points-1], value[0] + used)
    # print(*table, sep='\n')
    # print(points, points+table[-1][-1]*2)
 
 
    keys = list(items.keys())
    vals = list(items.values())
    chosen = []
    i = len(items) - 1
    w = max_cells
    while i >= 0 and w > 0:
        if i == 0:
            if vals[i][1] <= w:
                chosen.append(keys[i])
            break
        if table[i][w-1] != table[i-1][w-1]:
            chosen.append(keys[i])
            w -= vals[i][1]
        i -= 1
    chosen.reverse()
    return chosen, points+table[-1][-1]*2

chosen, total_points = tabl_memo(items, max_cells, points)

items["d"] = [10, 1]
chosen.append("d")

print("Взятые предметы:", chosen)


cells = []
for key in chosen:
    cells += [key] * items[key][1]
for row in range(2):
    print(",".join("[" + cells[row*4 + col] + "]" for col in range(4)))

print("Итоговые очки выживания:", total_points)

if total_points > 0:
    print("Счёт положительный - решение найдено")
else:
    print("Счёт не положительный - решения нет")




#  -------------------------------------------------------------------

def total_for(combo):
    s = 10
    for key, val in items.items():
        if key in combo:
            s += val[0]
        else:
            s -= val[0]
    return s


print("\nДопзадание: инвентарь 7 ячеек")
print("решение 1ым способом:")
unknown, points_for_7 = tabl_memo(items, max_cells-1, points)
if points_for_7 <= 0 :
    print("Решения с положительным счётом для 7 ячеек не существует\n")
else:
    print("Решения с положительным счётом для 7 ячеек существует\n")

print("решение 2ым способом:")

found7 = False
for r in range(0, len(items) + 1):
    for combo in combinations(items.keys(), r):
        if "d" not in combo:
            continue
        size = sum(items[k][1] for k in combo)
        if size <= 7:
            if total_for(combo) > 0:
                found7 = True
                print(combo, "ячеек:", size, "очков:", total_for(combo))
if not found7:
    print("Решения с положительным счётом для 7 ячеек не существует")



print("\nВсе комбинации с положительным счётом (8 ячеек):")
count = 0
for r in range(0, len(items) + 1):
    for combo in combinations(items.keys(), r):
        if "d" not in combo:
            continue
        size = sum(items[k][1] for k in combo)
        if size <= 8:
            t = total_for(combo)
            if t > 0:
                count += 1
                print(combo, "ячеек:", size, "очков:", t)
print("Всего:", count)
