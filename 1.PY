"""Crea un programa en Python que pida al usuario un númerodeterminado de números decimales, que no pueden ser menor a1000 números y que se generen aleatoriamente. Sus valoresdeben estar comprendidos entre 0 y 1. Estos números se almacenarán en una lista y se calcularásumedia, su varianza y su desviación estándar."""
import random  
n = int(input("Introduce un número: "))
if n < 1000:
    print("El número debe ser mayor o igual a 1000.")
else:   
    numeros = [random.uniform(0, 1) for _ in range(n)]
    media = sum(numeros) / n
    varianza = sum((x - media) ** 2 for x in numeros) / n
    desviacion_estandar = varianza ** 0.5

    print(f"Media: {media}")
    print(f"Varianza: {varianza}")
    print(f"Desviación estándar: {desviacion_estandar}")


