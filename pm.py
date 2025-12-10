n = int(input("pmpm: "))


print("  ", end="")
for i in range(1, n + 1):
    print(i, end=" ")
print()

print("-" * (n * 2 + 2))


for i in range(1, n + 1):
    print(i, "|", end=" ")
    for j in range(1, n + 1):
        print(i * j, end=" ")
    print()
