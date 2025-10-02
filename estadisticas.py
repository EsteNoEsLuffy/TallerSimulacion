import numpy as np
from collections import Counter

#------------------------------------ ESTADÍSTICAS BÁSICAS ---------------
def calcular_media(datos):
    # Calcula la media aritmética de los datos
    return np.mean(datos)

def calcular_varianza(datos):
    # Calcula la varianza muestral (ddof=1 significa muestra, no población)
    return np.var(datos, ddof=1)

#--------------------------------- PRUEBA DE KOLMOGÓROV-SMIRNOV ----------------
def prueba_ks(datos):
    # Esta prueba contrasta si los datos provienen de una distribución uniforme [0,1]
    n = len(datos)
    datos_ordenados = sorted(datos)  # Ordenamos los datos
    
    print("\n----- Procedimiento de Kolmogórov-Smirnov -----")
    print("j\tRj\tj/n\t(j-1)/n\t|j/n - Rj|\t|Rj - (j-1)/n|")
    
    D = 0  # Estadístico de prueba
    for j, rj in enumerate(datos_ordenados, start=1):
        # Calculamos las dos diferencias que definen D
        val1 = abs(j/n - rj)
        val2 = abs(rj - (j-1)/n)
        D = max(D, val1, val2)  # Se toma el máximo valor
        
        # Mostramos el procedimiento paso a paso
        print(f"{j}\t{rj:.4f}\t{j/n:.4f}\t{(j-1)/n:.4f}\t{val1:.4f}\t\t{val2:.4f}")
    
    # Valor crítico para alfa=0.05
    D_critico = 1.36 / np.sqrt(n)
    
    # Mostramos los resultados finales
    print(f"\nEstadístico D = {D:.4f}")
    print(f"Valor crítico (alfa=0.05) = {D_critico:.4f}")
    
    if D < D_critico:
        print("No se rechaza H0: Los datos provienen de Uniforme")
    else:
        print("Se rechaza H0: Los datos NO son uniformes")

#------------------------------  PRUEBA DE POKER -------------------------------
def prueba_poker(datos):
    # Esta prueba analiza las combinaciones de los dígitos decimales
    # para verificar uniformidad en las secuencias
    print("\n----------------- PRUEBA POKER ------------")
    categorias = {"Todos diferentes":0, "Un par":0, "Dos pares":0, "Tercia":0,
                  "Full":0, "Poker":0, "Quintilla":0 }
    
    for num in datos:
        # Tomamos los primeros 5 decimales de cada número
        digitos = str(num)[2:7]
        conteo = Counter(digitos)  # Contamos la frecuencia de cada dígito
        repeticiones = sorted(conteo.values(), reverse=True)

        # Clasificamos según el patrón de repeticiones
        if repeticiones == [1,1,1,1,1]:
            categorias["Todos diferentes"] += 1
        elif repeticiones == [2,1,1,1]:
            categorias["Un par"] += 1
        elif repeticiones == [2,2,1]:
            categorias["Dos pares"] += 1
        elif repeticiones == [3,1,1]:
            categorias["Tercia"] += 1
        elif repeticiones == [3,2]:
            categorias["Full"] += 1
        elif repeticiones == [4,1]:
            categorias["Poker"] += 1
        elif repeticiones == [5]:
            categorias["Quintilla"] += 1

    # Mostramos la frecuencia de cada categoría
    for k, v in categorias.items():
        print(f"{k}: {v}")

#---------------- PRUEBA DE CORRIDAS -----------------------
def prueba_corridas(datos):
    # Esta prueba analiza si la secuencia de números es independiente
    # considerando corridas por arriba y por debajo de la media
    print("\n----------------- PRUEBA DE CORRIDAS --------------------")
    n = len(datos)
    med = np.mean(datos)  # Calculamos la media de la muestra

    # Generamos una secuencia de signos según si cada número es mayor o menor a la media
    secuencia = ['+' if x >= med else '-' for x in datos]

    # Contamos el número de corridas (cambios de signo)
    corridas = 1
    for i in range(1, n):
        if secuencia[i] != secuencia[i-1]:
            corridas += 1

    # Contamos cuántos son mayores (+) y menores (-) que la media
    n1 = secuencia.count('+')
    n2 = secuencia.count('-')

    # Media y varianza de corridas esperadas
    media_corridas = ((2*n1*n2)/n) + 1
    var_corridas = (2*n1*n2*(2*n1*n2 - n)) / (n**2 * (n-1))

    # Estadístico Z
    z = (corridas - media_corridas) / np.sqrt(var_corridas)

    # Mostramos resultados
    print(f"Secuencia: {''.join(secuencia)}")
    print(f"Corridas observadas: {corridas}")
    print(f"Corridas esperadas: {media_corridas:.2f}")
    print(f"Z = {z:.3f}")
    if abs(z) < 1.96:
        print("No se rechaza H0: Los números son independientes (aleatorios).")
    else:
        print("Se rechaza H0: Los números NO son aleatorios.")

#---------------------- PROGRAMA PRINCIPAL -----------------
def main():
    # Solicitamos al usuario el número de datos a generar
    n = int(input("Ingrese cantidad de números aleatorios: "))
    datos = np.random.rand(n)  # Genera n números aleatorios en [0,1]
    
    print("\nDatos generados:")
    print(datos)
    
    # Estadísticos básicos
    print("\n--- Estadísticos básicos ---")
    print(f"Media = {calcular_media(datos):.4f}")
    print(f"Varianza = {calcular_varianza(datos):.4f}")
    
    # Pruebas estadísticas
    prueba_ks(datos)
    prueba_poker(datos)
    prueba_corridas(datos)

if __name__ == "__main__":
    main()
