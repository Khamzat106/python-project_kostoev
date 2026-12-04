#Дан список размера N. Найти два соседних элемента, сумма которых максимальна,
#и вывести эти элементы в порядке возрастания их индексов.
n = int(input("ВВЕДИТЕ ЧИСЛО : "))
a = []
for i in range(n):
    a.append(int(input("ВВЕДИТЕ ЧИСЛО : ")))

max_sum = a[0] + a[1]
idx = 0

for i in range(1, n - 1):
    s = a[i] + a[i + 1]
    if s > max_sum:
        max_sum = s
        idx = i

print(a[idx], a[idx + 1])
