#SIN APLICAR PRINCIPIO YAGNI (You Aren't Gonna Need It)
print("=== YAGNI SIN APLICAR ===")

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    return "No se puede dividir entre 0"

resultado = sumar(5, 3)
print("Resultado de la suma:", resultado)

#APLICANDO EL PRINCIPIO YAGNI (You Aren't Gonna Need It)
print("=== YAGNI APLICADO ===")

def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print("Resultado de la suma:", resultado)