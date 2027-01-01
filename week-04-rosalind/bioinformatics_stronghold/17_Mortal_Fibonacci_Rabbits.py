def mofib(n,m):
    total_pop =[1,1]
    generation = 3
    while generation <= m:
        total_pop.append(total_pop[generation-3]+total_pop[generation-2])
        generation += 1
    total_pop.append(total_pop[generation-3]+total_pop[generation-2]-1)
    generation += 1
    while generation <= n:
        total_pop.append(total_pop[generation - 3] + total_pop[generation - 2] - total_pop[generation-m-2])
        generation += 1
    return total_pop[-1]
print(mofib(84,16))