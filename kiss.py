#SIN APLICAR PRINCIPIO KISS (Keep It Simple, Stupid)

def mayoria_edad(edad):
    resultado = False

    if edad >0:
        if edad >= 18:
            resultado = True
        else:
            resultado = False
    else:
        resultado = False
    
    if resultado == True:
        return "Es mayor de edad"
    else:
        return "No es mayor de edad"
    
print("KISS SIN APLICAR:")
print(mayoria_edad(20))
print(mayoria_edad(15))

#Aplicado el principio KISS (Keep It Simple, Stupid)

def mayoria_edad_kiss(edad):
    if edad >= 18:
        return "Es mayor de edad"
    return "No es mayor de edad"

print("=== KISS APLICADO ===")
print(mayoria_edad_kiss(20))
print(mayoria_edad_kiss(15))