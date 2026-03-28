# Ejemplos de los principios DRY, KISS y YAGNI en Python

Este repositorio contiene ejemplos básicos en Python para comprender tres principios importantes del desarrollo de software: **DRY**, **KISS** y **YAGNI**.

El objetivo de este proyecto es mostrar, de forma sencilla, cómo se ve un código cuando **no se aplica** cada principio y cómo mejora cuando **sí se aplica**.

---

## Contenido del proyecto

El proyecto incluye tres ejemplos:

- **DRY**
- **KISS**
- **YAGNI**

Cada ejemplo está dividido en dos partes:

1. **Sin aplicar el principio**
2. **Aplicando el principio**

Esto permite comparar ambas formas de programar y entender por qué estos principios ayudan a escribir un código más limpio, simple y mantenible.

---

## 1. Principio DRY

**DRY** significa **Don't Repeat Yourself**, que en español se entiende como **no repetir código innecesariamente**.

En este ejemplo se muestra un caso donde se calcula el total de varios productos con impuesto.

### Sin aplicar DRY
Se repite la misma fórmula para cada producto, lo que provoca duplicación de código.

### Aplicando DRY
Se crea una función que realiza el cálculo y se reutiliza en todos los casos.

### Qué se observa
Al aplicar DRY, el código queda más ordenado, más fácil de mantener y más sencillo de modificar en caso de que cambie el porcentaje del impuesto.

---

## 2. Principio KISS

**KISS** significa **Keep It Simple, Stupid**, que se refiere a **mantener las soluciones lo más simples posible**.

En este ejemplo se evalúa si una persona es mayor de edad.

### Sin aplicar KISS
Se utiliza una lógica más larga y con pasos innecesarios para resolver un problema sencillo.

### Aplicando KISS
Se utiliza una condición directa y clara para obtener el mismo resultado.

### Qué se observa
Al aplicar KISS, el código es más fácil de leer, comprender y mantener.

---

## 3. Principio YAGNI

**YAGNI** significa **You Aren't Gonna Need It**, que en español se interpreta como **no desarrollar cosas que todavía no se necesitan**.

En este ejemplo se plantea una operación simple: sumar dos números.

### Sin aplicar YAGNI
Además de la suma, se agregan funciones como restar, multiplicar y dividir, aunque no fueron solicitadas.

### Aplicando YAGNI
Solo se implementa la función necesaria para sumar.

### Qué se observa
Al aplicar YAGNI, el código se mantiene simple y enfocado únicamente en el requerimiento actual, evitando trabajo innecesario.

---

## Conclusión

Los principios **DRY**, **KISS** y **YAGNI** son buenas prácticas que ayudan a desarrollar software de mejor calidad.

- **DRY** ayuda a evitar repeticiones.
- **KISS** ayuda a mantener la simplicidad.
- **YAGNI** ayuda a no agregar funcionalidades innecesarias.

Aplicar estos principios permite crear programas más claros, más fáciles de mantener y con menor probabilidad de errores.

---

## Autor

Proyecto realizado en Python como ejemplo práctico de principios de desarrollo de software.
