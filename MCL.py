def metodo_congruencial_lineal(a, c, m, semilla, n):
    numeros = []
    x = semilla

    for i in range(n):
        x = (a * x + c) % m  # Fórmula del MCL
        numeros.append(x / m)

    return numeros


# Ejemplo de uso
a = 5      # multiplicador
c = 3      # incremento
m = 16     # módulo
semilla = 7  # semilla inicial
n = 10     # cantidad de números a generar

resultado = metodo_congruencial_lineal(a, c, m, semilla, n)

print("Números generados (pseudoaleatorios):")
for i, num in enumerate(resultado):
    print(f"{i+1}: {num}")
