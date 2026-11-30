# bibliotecas
import os
import math


# variables globales
HORAS_POR_DIA = 24
HORAS_POR_MOMENTO = 6
MOMENTOS = ["Amanecer", "Dia", "Tarde", "Noche"]
DIAS_DE_LA_SEMANA = ["LUNES", "MARTES", "MIERCOLES",
                     "JUEVES", "VIERNES",
                     "SABADO", "DOMINGO"]
DIGITOS_VALIDOS = "0123456789"
SEPARADOR_MENU = "-" * 40
NOMBRE_ARCHIVO_CREADO = "horario.txt"
SEPARADOR_ARCHIVO = "/"


# funciones de calculo de horas y acomodo de dias
def calcular_duracion(hora_1, hora_2):
    """
    uso de operadores y uso de funciones
    recibe: hora_1 numero decimal, hora_2 numero decimal
    convierte cada hora a minutos, los resta y regresa la diferencia en horas
    devuelve: duracion en horas
    """
    minutos = (int(hora_2 * 60) - int(hora_1 * 60))/60
    return minutos


def calcular_porcentaje_dia(duracion_correcta):
    """
    uso de operadores, uso de funciones y bibliotecas
    recibe: duracion_correcta
    calcula que porcentaje de las 24 horas del dia ocupa la duracion y lo
    redondea hacia arriba con math.ceil
    devuelve: porcentaje entero
    """
    return int(math.ceil(duracion_correcta / HORAS_POR_DIA * 100))


def generar_resumen(dia, duracion, porcentaje):
    """
    uso de funciones y listas
    recibe: dia cadena de texto, duracion numero decimal, porcentaje entero
    junta los tres datos en una sola lista
    devuelve: lista [dia, duracion, porcentaje]
    """
    return [dia, duracion, porcentaje]


def convertir_hora(hora):
    """
    uso de operadores, condicionales, cadenas y funciones
    recibe: hora numero decimal entre 0 y 24
    separa la hora en horas y minutos, decide si es AM o PM, la pasa a
    formato de 12 horas y agrega un cero a los minutos menores a 10
    devuelve: cadena de texto con formato AM/PM
    """
    minutos_totales = int(hora * 60)
    horas = minutos_totales // 60
    minutos = minutos_totales % 60
    momento = "AM"
    if horas >= 12 and horas < 24:
        momento = "PM"
    elif horas == 24:
        momento = "AM"
    hora_12 = ((horas - 1) % 12) + 1
    texto_minutos = str(minutos)
    if minutos < 10:
        texto_minutos = "0" + texto_minutos
    return str(hora_12) + ":" + texto_minutos + " " + momento


def formato_hora(hora_1, hora_2):
    """
    uso de funciones y cadenas
    recibe: hora_1 y hora_2
    convierte las dos horas a formato AM/PM y las une en un rango
    devuelve: cadena de texto con formato AM/PM
    """
    return convertir_hora(hora_1) + " a " + convertir_hora(hora_2)


def horas_validas(hora_1, hora_2):
    """
    operadores relacionales y uso de funciones
    recibe: hora_1, hora_2
    compara las horas para ver si la final es mayor que la inicial
    devuelve: boolean
    """
    return hora_2 > hora_1


def verificar_empalme(hora_1, hora_2, actividades):
    """
    uso de funciones, listas anidadas, ciclos y condicionales
    recibe: hora_1, hora_2, actividades
    revisa si el bloque nuevo se cruza con alguna actividad ya registrada
    devuelve: boolean para verificar con True si hay empalme
    """
    for actividad in actividades:
        if hora_1 < actividad[1] and actividad[0] < hora_2:
            return True
    return False


def calcular_horas_libres(horas_usadas):
    """
    uso de operadores y uso de funciones
    recibe: horas_usadas
    resta las horas usadas a las 24 horas del dia
    devuelve: horas libres
    """
    return HORAS_POR_DIA - horas_usadas


def momento_dia(hora_usada):
    """
    uso de operadores, listas, bibliotecas y funciones
    recibe: hora_usada
    divide la hora entre las horas de cada momento y usa el
    resultado como indice de la lista de MOMENTOS
    devuelve: cadena de texto con el momento del dia en que inicia
    """
    parte_dia = math.floor(hora_usada / HORAS_POR_MOMENTO) % 4
    return MOMENTOS[parte_dia]


def momento_dia_final(hora_final):
    """
    uso de funciones y operadores
    recibe: hora_final
    le resta un margen pequeno para que una actividad que termine en
    un cambio de momento cuente en el momento anterior
    devuelve: cadena de texto con el momento del dia en que termina
    """
    return momento_dia(hora_final - 0.01)


# funciones de validacion y lectura de datos


def es_digitos(texto):
    """
    uso de funciones, cadenas, ciclos y condicionales
    recibe: texto
    revisa que el texto no este vacio y que cada caracter sea un digito
    valido
    devuelve: boolean
    """
    if len(texto) == 0:
        return False
    for caracter in texto:
        if caracter not in DIGITOS_VALIDOS:
            return False
    return True


def es_numero(texto):
    """
    uso de funciones, cadenas, listas y condicionales
    recibe: texto
    revisa que el texto tenga maximo 10 caracteres y sea un numero positivo,
    separandolo en partes con split
    devuelve: boolean
    """
    if len(texto) > 10:
        return False
    partes = texto.split(".")
    if len(partes) == 1:
        return es_digitos(partes[0])
    if len(partes) == 2:
        return es_digitos(partes[0]) and es_digitos(partes[1])
    return False


def leer_opcion(mensaje, opcion_1, opcion_2):
    """
    uso de funciones, cadenas y ciclos
    recibe: mensaje, opcion_1, opcion_2
    pide una respuesta hasta que sea una de las dos opciones permitidas,
    sin importar mayusculas ni espacios
    devuelve: opcion elegida en minusculas
    """
    opcion = input(mensaje).strip().lower()
    while opcion != opcion_1.lower() and opcion != opcion_2.lower():
        opcion = input("Ingresa una opcion valida: ")
        opcion = opcion.strip().lower()
    return opcion


def leer_entero(mensaje, minimo, maximo):
    """
    uso de funciones, ciclos, condicionales y cadenas
    recibe: mensaje, minimo, maximo
    pide un texto hasta que sean solo digitos y el entero
    resultante este entre el minimo y el maximo
    devuelve: numero entero
    """
    numero = minimo - 1
    while numero < minimo:
        texto = input(mensaje).strip()
        if es_digitos(texto) and len(texto) <= 3:
            if minimo <= int(texto) <= maximo:
                numero = int(texto)
        if numero < minimo:
            print("Ingresa un numero entre", minimo, "y", maximo)
    return numero


def leer_texto(mensaje):
    """
    uso de funciones, cadenas y ciclos
    recibe: mensaje
    pide un texto y lo vuelve a pedir si el usuario no escribe nada
    devuelve: cadena de texto
    """
    texto = input(mensaje).strip()
    while len(texto) == 0:
        texto = input("Escribe algo: ").strip()
    return texto


def leer_hora(mensaje):
    """
    uso de funciones, ciclos, condicionales y operadores
    recibe: mensaje
    pide una hora entre 0 y 24 hasta que sea valida
    devuelve: hora
    """
    hora = -1.0
    while hora < 0.0:
        texto = input(mensaje).strip().replace(",", ".")
        valida = es_numero(texto)
        if valida:
            valor = float(texto)
            valida = valor <= HORAS_POR_DIA and valor * 4 == int(valor * 4)
        if valida:
            hora = valor
        else:
            print("Ingresa un numero entre 0 y 24")
    return hora


def leer_bloque(actividades, total_ocupado):
    """
    uso de funciones, ciclos, condicionales y listas anidadas
    recibe: actividades, total_ocupado
    pide hora de inicio y final hasta formar un bloque valido: final mayor
    que la inicial, sin que haya empalmes y sin pasar de 24 horas en total
    devuelve: hora_inicio y hora_final
    """
    valido = False
    while not valido:
        hora_inicio = leer_hora("Inicio actividad (0 a 24, usa cuartos de hora o enteros): ")
        hora_final = leer_hora("Final actividad (0 a 24, usa cuartos de hora o enteros): ")
        duracion = calcular_duracion(hora_inicio, hora_final)
        if not horas_validas(hora_inicio, hora_final):
            print("La hora final debe ser mayor a la inicial")
        elif verificar_empalme(hora_inicio, hora_final, actividades):
            print("Ese horario se empalma con otra actividad")
        elif total_ocupado + duracion > HORAS_POR_DIA:
            print("La actividad no puede pasar de 24 hrs en total")
        else:
            valido = True
    return hora_inicio, hora_final


# funciones de muestras en pantalla y calculos de momento del dia


def mostrar_bloque(nombre_actividad, dia, hora_inicio, hora_final,
                   duracion, porcentaje):
    """
    uso de funciones, cadenas y listas
    recibe: nombre_actividad, dia, hora_inicio, hora_final, duracion,
            porcentaje entero
    imprime los datos de un bloque de tiempo: rango, duracion, porcentaje,
    resumen y momento del dia en que inicia y termina
    """
    resumen = generar_resumen(dia, duracion, porcentaje)
    print(SEPARADOR_MENU)
    print("Tu actividad", nombre_actividad.upper(), "abarca:",
          formato_hora(hora_inicio, hora_final))
    print("Duracion:", duracion, "hrs")
    print("Porcentaje del dia usado:", porcentaje, "%")
    print("Resumen (Dia/Duracion/Uso):", resumen[0], "|",
          resumen[1], "hrs |", resumen[2], "%")
    print("Horario valido?: Si")
    print("Momento del dia en que inicia:", momento_dia(hora_inicio))
    print("Momento del dia en que termina:",
          momento_dia_final(hora_final))


def mostrar_lista_actividades(nombres, actividades):
    """
    uso de funciones, listas, listas anidadas y ciclos
    recibe: nombres, actividades
    imprime una linea por cada actividad registrada por
    el usuario hasta el momento
    """
    for i in range(len(actividades)):
        print("Actividad numero", i + 1, ":", nombres[i], "|",
              formato_hora(actividades[i][0], actividades[i][1]),
              "| duracion:", actividades[i][2], "hrs")


def horas_en_rango(actividades, rango_inicio, rango_fin):
    """
    uso de funciones, listas anidadas, ciclos y condicionales
    recibe: actividades, rango_inicio, rango_fin
    recorre las actividades y suma solo la parte de cada una que cae dentro
    del rango indicado
    devuelve: total de horas dentro del rango
    """
    total = 0.0
    for actividad in actividades:
        inicio = max(actividad[0], rango_inicio)
        fin = min(actividad[1], rango_fin)
        if fin > inicio:
            total = total + fin - inicio
    return total


def horas_por_momento(actividades):
    """
    uso de funciones, listas y funciones
    recibe: actividades
    calcula cuantas horas de actividades caen en cada momento del dia
    devuelve: lista de 4 numeros
    """
    amanecer = horas_en_rango(actividades, 0, 6)
    dia = horas_en_rango(actividades, 6, 12)
    tarde = horas_en_rango(actividades, 12, 18)
    noche = horas_en_rango(actividades, 18, 24)
    return [amanecer, dia, tarde, noche]


def mostrar_resumen_dia(dia, nombres, actividades):
    """
    uso de funciones, listas, listas anidadas y ciclos
    recibe: dia, nombres, actividades
    imprime el resumen final de un dia: cada actividad con su duracion y
    las horas ocupadas en cada momento del dia
    """
    totales = horas_por_momento(actividades)
    print(SEPARADOR_MENU)
    print("Resumen final del dia:", dia)
    for i in range(len(nombres)):
        print(i + 1, "actividad", nombres[i], "que dura:",
              actividades[i][2], "hrs")
    for i in range(len(MOMENTOS)):
        print(MOMENTOS[i], ":", totales[i], "hrs")


# funciones para programar dias


def programar_ocupada(dia):
    """
    uso de funciones, ciclos, condicionales, listas y listas anidadas
    recibe: dia cadena de texto
    pide actividades una por una hasta que el usuario ya no quiera
    agregar mas o se llenen las 24 horas, mostrando el resumen de
    cada una
    devuelve: lista en donde actividades es una
              lista de listas
    """
    minutos_ocupados = 0
    total_ocupado = 0.0
    seguir = "si"
    actividades = []
    nombres = []
    while total_ocupado < HORAS_POR_DIA and seguir == "si":
        nombre_actividad = leer_texto("Nombre de la actividad: ")
        hora_inicio, hora_final = leer_bloque(actividades, total_ocupado)
        duracion = calcular_duracion(hora_inicio, hora_final)
        actividades.append([hora_inicio, hora_final, duracion])
        nombres.append(nombre_actividad)
        minutos_actividad = (int(hora_final * 60) - int(hora_inicio * 60))
        minutos_ocupados = minutos_ocupados + minutos_actividad
        total_ocupado = minutos_ocupados / 60
        porcentaje = calcular_porcentaje_dia(total_ocupado)
        mostrar_bloque(nombre_actividad, dia, hora_inicio, hora_final,
                       duracion, porcentaje)
        mostrar_lista_actividades(nombres, actividades)
        print("Horas libres restantes:",
              calcular_horas_libres(total_ocupado))
        if total_ocupado < HORAS_POR_DIA:
            seguir = leer_opcion("Agregar otra actividad? Si o No: ",
                                 "Si", "No")
    return [dia, nombres, actividades]


def programar_libre(dia):
    """
    uso de funciones y listas anidadas
    recibe: dia
    registra un solo bloque de tiempo libre para el dia
    devuelve: lista, en donde actividades es una
              lista de listas
    """
    hora_inicio, hora_final = leer_bloque([], 0.0)
    duracion = calcular_duracion(hora_inicio, hora_final)
    porcentaje = calcular_porcentaje_dia(duracion)
    mostrar_bloque("descanso", dia, hora_inicio, hora_final, duracion,
                   porcentaje)
    print("Horas para usar restantes:", calcular_horas_libres(duracion))
    return [dia, ["descanso"], [[hora_inicio, hora_final, duracion]]]


# funciones de matriz y estadisticas


def llenar_matriz_horas(dias_programados):
    """
    uso de funciones, listas anidadas y ciclos
    recibe: dias_programados
    crea una matriz donde cada fila es un dia programado y cada columna
    un momento del dia con las horas ocupadas en cada uno
    devuelve: matriz
    """
    matriz = []
    for dia_programado in dias_programados:
        matriz.append(horas_por_momento(dia_programado[2]))
    return matriz


def mostrar_matriz_horas(dias_programados, matriz):
    """
    uso de funciones, listas anidadas, ciclos y cadenas
    recibe: dias_programados, matriz
    imprime la matriz de horas, poniendo al inicio de cada fila las 3
    primeras letras del dia
    """
    print("Matriz de horas (filas = dias, columnas = momentos)")
    print("Momentos:", MOMENTOS)
    for i in range(len(matriz)):
        print(dias_programados[i][0][:3], ":", matriz[i])


def totales_por_dia(matriz):
    """
    uso de funciones, listas anidadas y ciclos anidados
    recibe: matriz
    suma cada fila de la matriz
    devuelve: lista con las horas ocupadas en cada dia
    """
    totales = []
    for fila in matriz:
        suma_dia = 0.0
        for horas in fila:
            suma_dia = suma_dia + horas
        totales.append(suma_dia)
    return totales


def totales_por_momento_semana(matriz):
    """
    uso de funciones, listas anidadas y listas
    recibe: matriz
    suma cada columna de la matriz
    devuelve: lista con las horas ocupadas en cada momento de la semana
    """
    totales = [0.0, 0.0, 0.0, 0.0]
    for fila in matriz:
        totales[0] = totales[0] + fila[0]
        totales[1] = totales[1] + fila[1]
        totales[2] = totales[2] + fila[2]
        totales[3] = totales[3] + fila[3]
    return totales


def actividad_mas_larga_dia(dia_programado):
    """
    uso de funciones, listas, ciclos y condicionales
    recibe: dia_programado
    busca la actividad con mayor duracion de un solo dia
    devuelve: nombre de la actividad y su duracion
    """
    nombres = dia_programado[1]
    datos = dia_programado[2]
    mayor = 0
    nombre_mayor = ""
    for i in range(len(nombres)):
        duracion = datos[i][2]
        if duracion > mayor:
            mayor = duracion
            nombre_mayor = nombres[i]
    return nombre_mayor, mayor


def actividad_mas_larga(dias_programados):
    """
    uso de funciones, listas anidadas, ciclos y condicionales
    recibe: dias_programados
    busca la actividad con mayor duracion de toda la semana
    devuelve: dia, nombre y duracion
    """
    mayor = 0.0
    nombre_mayor = ""
    dia_mayor = ""
    for dia_programado in dias_programados:
        nombre, duracion = actividad_mas_larga_dia(dia_programado)
        if duracion > mayor:
            mayor = duracion
            nombre_mayor = nombre
            dia_mayor = dia_programado[0]
    return dia_mayor, nombre_mayor, mayor


# funciones de dias, archivos y menu


def nombres_programados(dias_programados):
    """
    uso de funciones, listas anidadas y ciclos
    recibe: dias_programados
    recorre los dias y saca solo el nombre de cada uno
    devuelve: lista de cadenas de texto
    """
    nombres = []
    for dia_programado in dias_programados:
        nombres.append(dia_programado[0])
    return nombres


def leer_dia(dias_programados):
    """
    uso de funciones, listas, ciclos y condicionales
    recibe: dias_programados
    muestra los dias de la semana marcando los ya programados y pide uno
    que todavia este libre, tambien se puede cancelar
    devuelve: nombre del dia, cadena de texto, nada si se cancelo
    """
    programados = nombres_programados(dias_programados)
    print("Dias de la semana:")
    for i in range(len(DIAS_DE_LA_SEMANA)):
        marca = ""
        if DIAS_DE_LA_SEMANA[i] in programados:
            marca = "(ya programado)"
        print(i + 1, "-", DIAS_DE_LA_SEMANA[i], marca)
    dia = ""
    elegido = -1
    while dia == "" and elegido != 0:
        elegido = leer_entero("Dia a programar (0 para cancelar): ", 0, 7)
        if elegido != 0:
            if DIAS_DE_LA_SEMANA[elegido - 1] in programados:
                print("Ese dia ya esta programado")
            else:
                dia = DIAS_DE_LA_SEMANA[elegido - 1]
    return dia


def agregar_dia(dias_programados, es_ocupado):
    """
    uso de funciones, condicionales y listas anidadas
    recibe: dias_programados, es_ocupado
    pide un dia que no este programado, lo programa segun el tipo y lo
    agrega a la lista, si ya estan todos avisa que hay que eliminar uno
    """
    if len(dias_programados) == len(DIAS_DE_LA_SEMANA):
        print("Ya programaste los 7 dias,elimina uno para poder cambiarlo")
    else:
        dia = leer_dia(dias_programados)
        if dia == "":
            print("Programacion cancelada")
        elif es_ocupado:
            dias_programados.append(programar_ocupada(dia))
        else:
            dias_programados.append(programar_libre(dia))


def ver_resumenes(dias_programados):
    """
    uso de funciones, listas anidadas, ciclos y condicionales
    recibe: dias_programados
    muestra el resumen de cada dia programado o avisa si no hay ninguno
    """
    if len(dias_programados) == 0:
        print("Aun no hay dias programados")
    for dia_programado in dias_programados:
        mostrar_resumen_dia(dia_programado[0], dia_programado[1],
                            dia_programado[2])


def ver_estadisticas(dias_programados):
    """
    uso de funciones, listas anidadas, condicionales y bibliotecas
    recibe: dias_programados
    funcion para integrar: arma la matriz de horas, saca totales por dia,
    por momento y el total semanal y muestra la actividad mas larga
    """
    if len(dias_programados) == 0:
        print("Aun no hay dias programados")
    else:
        matriz_horas = llenar_matriz_horas(dias_programados)
        totales_dias = totales_por_dia(matriz_horas)
        total_semana = 0.0
        for horas_dia in totales_dias:
            total_semana = total_semana + horas_dia
        print(SEPARADOR_MENU)
        mostrar_matriz_horas(dias_programados, matriz_horas)
        print("Horas ocupadas por dia:", totales_dias)
        print("Total semanal redondeado hacia arriba:",
              math.ceil(total_semana), "hrs")
        print("Horas ocupadas por momento (todos los dias):",
              totales_por_momento_semana(matriz_horas))
        print("Actividad mas larga (Dia/Nombre/Duracion):",
              actividad_mas_larga(dias_programados))


def eliminar_dia(dias_programados):
    """
    uso de funciones, listas, ciclos y condicionales
    recibe: dias_programados
    muestra los dias programados, pregunta al usuario
    cual eliminar de querer y si el usuario quiere
    lo elimina de la lista
    """
    if len(dias_programados) == 0:
        print("Aun no hay dias programados")
    else:
        for i in range(len(dias_programados)):
            print(i + 1, "-", dias_programados[i][0])
        dia_elegido = leer_entero("Dia a eliminar (0 para cancelar): ", 0,
                                  len(dias_programados))
        if dia_elegido != 0:
            confirmar = leer_opcion("Seguro? Si o No: ", "Si", "No")
            if confirmar == "si":
                dias_programados.pop(dia_elegido - 1)
                print("Dia eliminado")


def guardar_horario(dias_programados):
    """
    uso de archivos de texto, uso de funciones y ciclos anidados
    recibe: dias_programados
    escribe en horario.txt una linea por actividad con el formato
    dia/nombre/inicio/final y sobrescribe el archivo anterior
    """
    if len(dias_programados) == 0:
        print("Aun no hay dias programados para guardar")
    else:
        archivo = open(NOMBRE_ARCHIVO_CREADO, "w")
        for dia_programado in dias_programados:
            for i in range(len(dia_programado[1])):
                nombre = dia_programado[1][i].replace(SEPARADOR_ARCHIVO, "-")
                actividad = dia_programado[2][i]
                archivo.write(dia_programado[0] + SEPARADOR_ARCHIVO +
                              nombre + SEPARADOR_ARCHIVO +
                              str(actividad[0]) + SEPARADOR_ARCHIVO +
                              str(actividad[1]) + "\n")
        archivo.close()
        print("Horario guardado en", NOMBRE_ARCHIVO_CREADO)


def ver_archivo_horario():
    """
    uso de archivos de texto, bibliotecas y condicionales
    revisa con os.path.exists si ya existe horario.txt, si existe
    imprime su contenido en consola
    """
    if not os.path.exists(NOMBRE_ARCHIVO_CREADO):
        print("No existe ningun archivo", NOMBRE_ARCHIVO_CREADO)
    else:
        archivo = open(NOMBRE_ARCHIVO_CREADO, "r")
        print(SEPARADOR_MENU)
        print(archivo.read().strip())
        archivo.close()


def mostrar_menu():
    """
    uso de funciones
    imprime en pantalla las opciones del menu principal
    """
    print(SEPARADOR_MENU)
    print("MENU PRINCIPAL")
    print("1- Programar un dia con actividades")
    print("2- Programar un dia libre")
    print("3- Ver resumen de los dias")
    print("4- Ver matriz y estadisticas de la semana")
    print("5- Eliminar un dia programado")
    print("6- Guardar horario en archivo")
    print("7- Ver archivo de horario")
    print("8- Salir")


# menu del programa
# lista de dias programados, cada dia es [dia, nombres, actividades]
dias_programados = []
opcion = 0
# ciclo del menu principal, termina cuando el usuario elige la opcion 8
while opcion != 8:
    mostrar_menu()
    opcion = leer_entero("Elige una opcion (1 a 8): ", 1, 8)
    # cada opcion llama a la funcion que le corresponde
    if opcion == 1:
        agregar_dia(dias_programados, True)
    elif opcion == 2:
        agregar_dia(dias_programados, False)
    elif opcion == 3:
        ver_resumenes(dias_programados)
    elif opcion == 4:
        ver_estadisticas(dias_programados)
    elif opcion == 5:
        eliminar_dia(dias_programados)
    elif opcion == 6:
        guardar_horario(dias_programados)
    elif opcion == 7:
        ver_archivo_horario()
print("Bye")