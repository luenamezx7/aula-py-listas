lista = [20, 40, 70, 70, 44, 23]
print("lista = [", end="")
cont = 0
for v in lista:    #valores dos elementos
    if cont != 5:
        print(v, end= ", ")
    else: print(v, end="")
    cont +=1
print("]")
