# 1 _______________
# n = int(input())

# fib_n1 = 1
# fib_n2 = 2
# fib_n = 0
# for i in range(n):
#     if i <= 1:
#         fib_n = 1
#     else:
#         fib_n = fib_n1 + fib_n2
#         fib_n1 = fib_n2
#         fib_n2 = fib_n
# print(fib_n)

# 2 _______________

# n = int(input())
# arr = list(map(int, input().split()))
# arr_inv = [0] * n
# for i in range(n):
#     arr_inv[i] = arr[n - 1 - i]
# print(*arr_inv)


# 3 _______________
# n = int(input())
# arr = list(map(int, input().split()))

# compar = 0
# for i in range(1, n):
#     key = arr[i]
#     j = i - 1

#     while j >= 0 and arr[j] > key:
        
#         arr[j + 1] = arr[j]
#         j -= 1
#     arr[j + 1] = key

#     compar += i - 1 - j
#     if j >= 0:
#         compar += 1
# print(compar)


# 4 _______________
from math import inf

n = int(input())
print(int(n ** (1 / 3)) + 1)
arr = []
for i in range(1, int(n ** (1 / 3)) + 2):
    if n % i == 0:
        arr.append(i)
arr.append(n)
print(*arr)

s = 0
a,b,c = 0,0,0

min_s = inf
for i in arr:
    for j in arr:
        if n % (i * j) != 0:
            continue
        k = n // (i * j)
        s = (i * j + j * k + i * k)
        if i * j * k == n and s < min_s:
            a, b, c = i, j, k
            min_s = s
print(a, b, c)



    