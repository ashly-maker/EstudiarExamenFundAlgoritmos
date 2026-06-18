def collatz(n):
    pasos = 0
    while n != 1:
        print(n, end=" -> ")
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        pasos += 1
    print(1)
    print("Pasos:", pasos)


# 1. pedir primer número
num1 = int(input("Ingrese un número: "))

# 2. pedir operación
print("Elige una opción:")
print("1: sumar")
print("2: restar")
print("3: multiplicar")
print("4: dividir")
print("5: collatz")

opcion = input("Opción: ")

# 3. decidir qué hacer
if opcion == "1":
    num2 = int(input("Ingrese otro número: "))
    print("Resultado:", num1 + num2)

elif opcion == "2":
    num2 = int(input("Ingrese otro número: "))
    print("Resultado:", num1 - num2)

elif opcion == "3":
    num2 = int(input("Ingrese otro número: "))
    print("Resultado:", num1 * num2)

elif opcion == "4":
    num2 = int(input("Ingrese otro número: "))
    print("Resultado:", num1 / num2)

elif opcion == "5":
    collatz(num1)

else:
    print("Opción no válida")
