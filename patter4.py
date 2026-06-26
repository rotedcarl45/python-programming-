n = 3
for i in range(1, 2 * n, 2):
    print(" " * (2 * n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

