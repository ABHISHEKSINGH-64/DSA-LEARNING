# n = int(input("Enter n: "))

# for i in range(n):
#     for j in range(n):
#         print( "*", end = " ")

#     print()

# n = int(input("Enter n: "))
# for i in range(1, n + 1):
#     for j in range(i):
#      print("*", end = " ")

#     print()


# n = int(input("Enter n: "))
# for i in range(1, n + 1):
#     for j in range(i):
#       print(i, end = " ")

#     print()

     
# n = int(input("Enter n: "))
# for i in range(n, 0, -1):
#     for j in range(i):
#       print(i, end = " ")

#     print()


for i in range(1, 6):
    for j in range(5 - i):
        print("  ", end="")

    for j in range(2 * i - 1):
        print("* ", end="")

    print()

