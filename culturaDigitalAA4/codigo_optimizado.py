import time
import numpy as np

def buscar_primos_optimizado(limite):
    # Usar arrays de NumPy para acelerar 
    primos_bool = np.ones(limite + 1, dtype=bool)
    primos_bool[0:2] = False 
    
    # Reducir el rango del bucle iterando solo hasta la raíz cuadrada de n
    limite_raiz = int(np.sqrt(limite)) + 1
    for n in range(2, limite_raiz):
        if primos_bool[n]:
            # Marcar múltiplos como False usando vectorización de NumPy
            primos_bool[n*n::n] = False
            
    # List comprehension para crear la lista final como pide el requerimiento
    primos = [i for i, es_primo in enumerate(primos_bool) if es_primo]
    return primos

if __name__ == "__main__":
    inicio = time.time()
    primos_encontrados = buscar_primos_optimizado(100000)
    fin = time.time()
    tiempo_total = fin - inicio
    print(f"Tiempo de ejecución optimizado: {tiempo_total:.4f} segundos")
    print(f"Total de primos encontrados: {len(primos_encontrados)}")