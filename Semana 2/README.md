# Gestión de Mascotas - Programación Tradicional y POO

## Descripción
Este proyecto compara la programación tradicional y la programación orientada a objetos (POO) en Python, usando el ejemplo de gestión de mascotas.

## Estructura del proyecto
- programacion_tradicional/tradicional.py
- programacion_poo/mascota.py
- programacion_poo/main.py

## Programación Tradicional
El programa pide por teclado el nombre, especie y edad de la mascota, usando funciones y variables, y luego muestra su información.
Para ejecutarlo:
python programacion_tradicional/tradicional.py

## Programación Orientada a Objetos
Se usa la clase Mascota con los atributos nombre, especie y edad, y los métodos mostrar_informacion() y hacer_sonido().
Se crean dos objetos: Firulais (Perro) y Michi (Gato).
Para ejecutarlo:
python programacion_poo/main.py

## Autor
katherine Fernanda Santi Cuji
## Reflexión sobre las diferencias

En la programación tradicional el programa se organiza con funciones y variables sueltas, lo que funciona bien para programas pequeños, pero si el programa crece se vuelve desordenado y difícil de mantener. En cambio, en la POO todo se agrupa en la clase Mascota, donde cada mascota es un objeto con sus propios datos y sus propios métodos. Esto hace que el código sea más ordenado, más fácil de reutilizar y más fácil de entender, porque si quiero crear otra mascota solo creo otro objeto sin volver a escribir todo el código. Por eso, la POO es mejor cuando el programa va a crecer o cuando se trabaja con muchos objetos parecidos.
