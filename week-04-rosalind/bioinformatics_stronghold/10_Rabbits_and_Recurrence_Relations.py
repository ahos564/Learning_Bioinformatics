n1 = 1
n2 = 1
population = 0
n= int(input('Type n:'))
k= int(input('Type k:'))
for month in range(n-2):
    population = (n1*k)+n2
    n1 = n2
    n2 = population
print(population)

#Someone else's:
def fib(n, k):
    previous1, previous2 = 1, 1
    for i in range(2, n):
        current = previous1 + k * previous2
        previous2 = previous1
        previous1 = current
    return current