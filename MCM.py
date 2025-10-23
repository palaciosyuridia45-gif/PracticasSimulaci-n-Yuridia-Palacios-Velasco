# Fórmula: X_{n+1} = (a * X_n) % m

def metodo_congruencial_multiplicativo(a, m, semilla, n):
    numeros = []
    x = semilla

    for i in range(n):
        x = (a * x) % m   # Fórmula del MCM
        numeros.append(x / m)  # Normalizar entre 0 y 1

    return numeros


# Ejemplo de uso
a = 5        # multiplicador
m = 16       # módulo
semilla = 7  # semilla inicial
n = 10       # cantidad de números a generar

resultado = metodo_congruencial_multiplicativo(a, m, semilla, n)

print("Números generados (pseudoaleatorios):")
for i, num in enumerate(resultado):
    print(f"{i+1}: {num}")
