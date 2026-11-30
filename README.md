# Planificador semanal de horarios

Este programa permite organizar al usuario los dias de la semana,
registrando actividades con horarios o dias libres, validando que no existan empalmes ni se superen las 24 horas del dia. 
Calcula duraciones, porcentajes de uso, horas libres y distribucion por momentos del dia, 
ademas de generar estadisticas semanales y guardar o consultar el horario en un archivo de texto.

### Contexto

Organizar el tiempo diario de forma clara ayuda a distribuir mejor las tareas, los descansos y las horas disponibles a lo largo de la semana. 
Este proyecto divide los días en bloques y en cuatro momentos: Amanecer, Día, Tarde y Noche, esto para facilitar el seguimiento de las actividades 
y analizar como se reparte el tiempo.

El programa funciona en consola con Python 3 y utiliza bibliotecas estándar: os y math, usando funciones modulares para validar entradas, evitar cruces de horarios,
mostrar resumenes diarios, construir una matriz de horas por momento y guardar los datos en 'horario.txt'.

Uso de bibliotecas: Se usaron las bibliotecas os y math
- math: math.ceil() Redondea hacia arriba un numero (como 2.2 a 3)
- math.floor() Redondea hacia abajo un numero (como 2.4 a 2)
- os: os.path.exists() Busca si existe un archivo (en este caso horario.txt)
- para que el programa pueda crearlo en caso de no existir o solo leerlo

### Instrucciones

Descargar el archivo 'Proyecto.py' y ejecutalo en terminal con la ruta en la que se encuentra y usa:

py Proyecto.py

Navegar por el menu principal eligiendo una opcion del 1 al 8:

- 1:Programar un día con actividades (nombre, hora de inicio y hora final entre 0 y 24).
- 2:Programar un día libre con un bloque de descanso.
- 3:Ver el resumen de cada dia programado.
- 4:Ver la matriz de horas por momento del dia y las estadisticas semanales.
- 5:Eliminar un día programado.
- 6:Guardar el horario en 'horario.txt'.
- 7:Ver el contenido guardado en 'horario.txt'.
- 8:Salir del programa.

Puedes ejecutar como ejemplo el archivo adjunto 'horario.txt', que incluye actividades que normalmente haría :)
