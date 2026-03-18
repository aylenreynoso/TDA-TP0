import time

def calcular_sum_div(MAX):
    #suma[i] almacena la suma de todos los divisores propios de i
    limite = MAX + 1
    max_div = MAX // 2 + 1
    suma = [0] * limite

    #caso i = 1: es div de todos los num mayores a 1
    for j in range(2, limite):
        suma[j] = 1

    #caso i = 2: es div de todos los num pares mayores a 2
    for j in range(4, limite, 2):
        suma[j] += 2

    for i in range(3, max_div): #posibles divisores hasta el maximo posible divisor de MAX
        min_mult = i + i #2 * i
        for j in range( min_mult, limite, i): #itera multiplos de i mayores a i
            suma[j] += i
    return suma


def amigos(MAX):

    inicio = time.perf_counter()
    
    suma = calcular_sum_div(MAX)
    
    for num in range(0, MAX + 1):
        amigo = suma[num]
        
        # Números amigos
        # div > num omitir pares repetidos ex (220,284) (284,220)
        # div <= MAX controlar que se busquen solo numeros con divisores pre calculados
        # 3) suma[div] == num verifica condicion de amigos
        if amigo > num and amigo <= MAX and suma[amigo] == num:
            print((num, amigo))
        
        # Números perfectos (num == suma[num])
        elif amigo == num:
            print((num, num))

    fin = time.perf_counter()
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")

    return

amigos(50000)
amigos(100000)
amigos(150000)
amigos(200000)
amigos(250000)

amigos(1000000)