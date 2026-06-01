# Algoritmo de Ordenamiento Burbuja (Bubble Sort)
# Ejemplo simple para Google Colab
comparaciones = 0
intercambios = 0

def burbuja(lista):
    n = len(lista)
    global comparaciones, intercambios



    # Recorre toda la lista
    for i in range(n):

        # Comparar elementos vecinos
        for j in range(0, n - i - 1):
            comparaciones += 1
            # Intercambiar si están en el orden incorrecto
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambios += 1

    return lista


# Lista de ejemplo con 100200 elementos, ultimo tiempo de ejecucion = 24 minutos
numeros = [4721, 5842, 912, 7345, 2819, 6293, 475, 3821, 6734, 4732, 8175, 2935, 6752, 5938, 8482, 2945, 6763, 5948, 8492, 1856, 5297, 6203, 4307, 8756, 2946, 6396, 4839, 7645, 3865, 6739, 5307, 7965, 3862, 6304, 4773, 8356, 2975, 6413, 4938, 8285, 3769, 6306, 4379, 8748, 2979, 5402, 4746, 8215, 2974, 6399, 4874, 7665, 2879, 6296, 4406, 8293, 2967, 6403, 4814, 8187, 2956, 6493, 5308, 7975, 3849, 6216, 4559, 8778, 2963, 5408, 6765, 4309, 8668, 2957, 6349, 4753, 8197, 2956, 6774, 5959, 8503, 1867, 5308, 6214, 4317, 8767, 2957, 6407, 4849, 7656, 3876, 6749, 5318, 7976, 3873, 6315, 4784, 8367, 2986, 6424, 4949, 8296, 3779, 6317, 4389, 8759, 2990, 5413, 4757, 8226, 2985, 6409, 4885, 7676, 2889, 6307, 4417, 8304, 2978, 6414, 4825, 8198, 2967, 6504, 5319, 7986, 3859, 6227, 4569, 8789, 2974, 5419, 6776, 4319, 8679, 2989, 6425, 4836, 8209, 2978, 6515, 5330, 7997, 3869, 6238, 4579, 8799, 2985, 5430, 6787, 4329, 8690, 2979, 6369, 4775, 8219, 2978, 6796, 5980, 8525]

# Hacer una copia para no modificar la original
lista_para_ordenar = numeros.copy()

print("Lista original:")
print(numeros)
print(f"Total de elementos en la lista: {len(numeros)}")

# Probar el ordenamiento burbuja
print("\n--- Probando ordenamiento burbuja ---")
import time
inicio = time.time()
burbuja(lista_para_ordenar)
fin = time.time()

print("\nLista ordenada:")
print(lista_para_ordenar)
print("\n")
print(f"Tiempo de ejecución: {fin - inicio:.2f} segundos")
print(f"Comparaciones realizadas: {comparaciones:,}")
print(f"Intercambios realizados: {intercambios:,}")