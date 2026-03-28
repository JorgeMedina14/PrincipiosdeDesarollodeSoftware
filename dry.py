#SIN UTILIZAR EL PRINCIPIO DRY (Don't Repeat Yourself)

precio_laptop = 4000
precio_mouse = 500
precio_teclado = 1000

total_laptop = precio_laptop + (precio_laptop * 0.12)
total_mouse = precio_mouse + (precio_mouse * 0.12)
total_teclado = precio_teclado + (precio_teclado * 0.12)

print("DRY SIN APLICAR:")
print(f"El precio total de la laptop es: Q{total_laptop}")
print(f"El precio total del mouse es: Q{total_mouse}")
print(f"El precio total del teclado es: Q{total_teclado}")


#APLICANDO EL PRINCIPIO DRY (Don't Repeat Yourself)
def calcular_total(precio, impuesto=0.12):
    return precio + (precio * impuesto)

precio_laptop = 4000
precio_mouse = 500
precio_teclado = 1000

print("=== DRY APLICADO ===")
print(f"Total laptop: Q{calcular_total(precio_laptop):.2f}")
print(f"Total mouse: Q{calcular_total(precio_mouse):.2f}")
print(f"Total teclado: Q{calcular_total(precio_teclado):.2f}")