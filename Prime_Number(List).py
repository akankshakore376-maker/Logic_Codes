numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10]
prime = []
for n in numbers:
    i = 2
    while i < n:
        if n % i == 0:
            break
        i += 1
    if i == n and n > 1:
        prime.append(n)
print("Prime numbers:", prime)