a = int(input("ingresa un numero: "))
b = int(input("ingresa otro numero: "))

if b == 0:
    print("no se puede dividir por cero")
    exit()

def sumar(a, b):
    return a+b

def restar(a, b):
    return a-b

def multiplicar(a, b):
    return a*b

def dividir(a, b):
    return a/b

print("1. sumar")
print("2. restar")
print("3. multiplicar")
print("4. dividir")

while True:
    opcion = int(input("ingresa una opcion: "))
    if opcion == 1:
        print(sumar(a, b))
    elif opcion == 2:
        print(restar(a, b))
    elif opcion == 3:
        print(multiplicar(a, b))
    elif opcion == 4:
        print(dividir(a, b))
    else:
        print("opcion invalida")
        break



