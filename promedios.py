# 1. Declaración del método
def calcular_promedio(nota1, nota2, nota3):
    
    # 3. Realiza el cálculo
    promedio = (nota1 + nota2 + nota3) / 3
    
    # 4. Retorna el resultado
    return promedio


# 5. Programa principal (equivalente al main)
nota1 = 8.0
nota2 = 9.0
nota3 = 7.0

# Llamado del método
resultado = calcular_promedio(nota1, nota2, nota3)

# Mostrar resultado en consola
print("El promedio final es:", resultado)