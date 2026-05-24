import time

def buscar_primos_original(limite):
    primos = []
    # Iterar por todos los números desde 2 hasta el límite
    for n in range(2, limite + 1):
        es_primo = True
        # Comprobar divisibilidad con todos los números menores a 'n'
        for i in range(2, n):
            if n % i == 0:
                es_primo = False
                break
        if es_primo:
            primos.append(n)
    return primos

if __name__ == "__main__":
    inicio = time.time()
    primos_encontrados = buscar_primos_original(100000)
    fin = time.time()
    tiempo_total = fin - inicio
    print(f"Tiempo de ejecución original: {tiempo_total:.4f} segundos")
    print(f"Total de primos encontrados: {len(primos_encontrados)}")