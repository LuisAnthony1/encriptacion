# variables globales
ALFABETO_ESPANOL = " ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
ALFABETO_INGLES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALFABETO_HILL = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ "

MATRIZ_BIFIDO = [
    ['A', 'B', 'C', 'D', 'E'],
    ['F', 'G', 'H', 'I', 'K'],
    ['L', 'M', 'N', 'O', 'P'],
    ['Q', 'R', 'S', 'T', 'U'],
    ['V', 'W', 'X', 'Y', 'Z']
]

# MÉTODO 1: NORMAL

def metodo_normal(mensaje, clave, modo):
    mensaje = mensaje.upper()
    clave = clave.upper()
    clave = clave.replace(" ", "")

    valores_mensaje = []
    for letra in mensaje:
        if letra in ALFABETO_ESPANOL:
            posicion = ALFABETO_ESPANOL.index(letra)
            valores_mensaje.append(posicion)

    valores_clave = []
    for letra in clave:
        if letra in ALFABETO_ESPANOL:
            posicion = ALFABETO_ESPANOL.index(letra)
            valores_clave.append(posicion)

    clave_extendida = []
    contador = 0
    while contador < len(valores_mensaje):
        indice = contador % len(valores_clave)
        clave_extendida.append(valores_clave[indice])
        contador = contador + 1

    resultados = []
    contador = 0
    while contador < len(valores_mensaje):
        if modo == "cifrar":
            valor = valores_mensaje[contador] + clave_extendida[contador]
            if valor >= 28:
                valor = valor - 28
        else:
            valor = valores_mensaje[contador] - clave_extendida[contador]
            if valor < 0:
                valor = valor + 28
        resultados.append(valor)
        contador = contador + 1

    texto_final = ""
    for valor in resultados:
        letra = ALFABETO_ESPANOL[valor]
        texto_final = texto_final + letra

    return texto_final

# MÉTODO 2: HILL

def determinante_3x3(matriz):
    determinante = matriz[0][0] * (matriz[1][1] * matriz[2][2] - matriz[1][2] * matriz[2][1])
    determinante = determinante - matriz[0][1] * (matriz[1][0] * matriz[2][2] - matriz[1][2] * matriz[2][0])
    determinante = determinante + matriz[0][2] * (matriz[1][0] * matriz[2][1] - matriz[1][1] * matriz[2][0])
    return determinante


def matriz_inversa_3x3(matriz):
    determinante = determinante_3x3(matriz)
    if determinante == 0:
        return None

    adjunta = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

    adjunta[0][0] = (matriz[1][1] * matriz[2][2] - matriz[1][2] * matriz[2][1])
    adjunta[0][1] = -(matriz[0][1] * matriz[2][2] - matriz[0][2] * matriz[2][1])
    adjunta[0][2] = (matriz[0][1] * matriz[1][2] - matriz[0][2] * matriz[1][1])
    adjunta[1][0] = -(matriz[1][0] * matriz[2][2] - matriz[1][2] * matriz[2][0])
    adjunta[1][1] = (matriz[0][0] * matriz[2][2] - matriz[0][2] * matriz[2][0])
    adjunta[1][2] = -(matriz[0][0] * matriz[1][2] - matriz[0][2] * matriz[1][0])
    adjunta[2][0] = (matriz[1][0] * matriz[2][1] - matriz[1][1] * matriz[2][0])
    adjunta[2][1] = -(matriz[0][0] * matriz[2][1] - matriz[0][1] * matriz[2][0])
    adjunta[2][2] = (matriz[0][0] * matriz[1][1] - matriz[0][1] * matriz[1][0])

    inversa = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    fila = 0
    while fila < 3:
        columna = 0
        while columna < 3:
            inversa[fila][columna] = adjunta[fila][columna] / determinante
            columna = columna + 1
        fila = fila + 1

    return inversa


def determinante_2x2(matriz):
    return matriz[0][0] * matriz[1][1] - matriz[0][1] * matriz[1][0]


def matriz_inversa_2x2(matriz):
    determinante = determinante_2x2(matriz)
    if determinante == 0:
        return None

    inversa = [[0, 0], [0, 0]]
    inversa[0][0] = matriz[1][1] / determinante
    inversa[0][1] = -matriz[0][1] / determinante
    inversa[1][0] = -matriz[1][0] / determinante
    inversa[1][1] = matriz[0][0] / determinante

    return inversa


def multiplicar_matrices(matriz_a, matriz_b, filas_a, columnas_a, columnas_b):
    resultado = []
    fila = 0
    while fila < filas_a:
        nueva_fila = []
        columna = 0
        while columna < columnas_b:
            suma = 0
            indice = 0
            while indice < columnas_a:
                suma = suma + matriz_a[fila][indice] * matriz_b[indice][columna]
                indice = indice + 1
            nueva_fila.append(suma)
            columna = columna + 1
        resultado.append(nueva_fila)
        fila = fila + 1
    return resultado


def metodo_hill(mensaje, matriz_clave, modo):
    mensaje = mensaje.upper()
    tamano = len(matriz_clave)

    valores = []
    for letra in mensaje:
        if letra == " ":
            valores.append(28)
        elif letra in ALFABETO_HILL:
            posicion = ALFABETO_HILL.index(letra) + 1
            valores.append(posicion)

    while len(valores) % tamano != 0:
        valores.append(28)

    numero_columnas = len(valores) // tamano
    matriz_mensaje = []
    fila = 0
    while fila < tamano:
        nueva_fila = []
        columna = 0
        while columna < numero_columnas:
            indice = columna * tamano + fila
            nueva_fila.append(valores[indice])
            columna = columna + 1
        matriz_mensaje.append(nueva_fila)
        fila = fila + 1

    if modo == "cifrar":
        matriz_resultado = multiplicar_matrices(matriz_clave, matriz_mensaje, tamano, tamano, numero_columnas)
    else:
        if tamano == 2:
            matriz_inversa = matriz_inversa_2x2(matriz_clave)
        else:
            matriz_inversa = matriz_inversa_3x3(matriz_clave)

        if matriz_inversa is None:
            return "ERROR: Matriz no invertible"

        matriz_resultado = multiplicar_matrices(matriz_inversa, matriz_mensaje, tamano, tamano, numero_columnas)

    valores_finales = []
    columna = 0
    while columna < numero_columnas:
        fila = 0
        while fila < tamano:
            valor = matriz_resultado[fila][columna]
            valor = round(valor)
            valores_finales.append(valor)
            fila = fila + 1
        columna = columna + 1

    return valores_finales

# MÉTODO 3: VIGENÈRE

def metodo_vigenere(mensaje, clave, modo):
    mensaje_limpio = ""
    for letra in mensaje:
        letra = letra.upper()
        if letra in ALFABETO_INGLES:
            mensaje_limpio = mensaje_limpio + letra

    clave = clave.upper()

    clave_extendida = ""
    contador = 0
    while contador < len(mensaje_limpio):
        indice = contador % len(clave)
        clave_extendida = clave_extendida + clave[indice]
        contador = contador + 1

    resultado = ""
    contador = 0
    while contador < len(mensaje_limpio):
        posicion_mensaje = ALFABETO_INGLES.index(mensaje_limpio[contador])
        posicion_clave = ALFABETO_INGLES.index(clave_extendida[contador])

        if modo == "cifrar":
            posicion_nueva = posicion_mensaje + posicion_clave
            if posicion_nueva >= 26:
                posicion_nueva = posicion_nueva - 26
        else:
            posicion_nueva = posicion_mensaje - posicion_clave
            if posicion_nueva < 0:
                posicion_nueva = posicion_nueva + 26

        letra = ALFABETO_INGLES[posicion_nueva]
        resultado = resultado + letra
        contador = contador + 1

    return resultado

# MÉTODO 4: GRONSFELD

DESPLAZAMIENTO_GRONSFELD = [2, 3, 5, 7, 11, 13, 17, 19, 23, 2]

def metodo_gronsfeld(mensaje, clave_numerica, modo):
    mensaje_limpio = ""
    for letra in mensaje:
        letra = letra.upper()
        if letra in ALFABETO_INGLES:
            mensaje_limpio = mensaje_limpio + letra

    clave = []
    for digito in clave_numerica:
        if digito.isdigit():
            clave.append(int(digito))

    clave_extendida = []
    contador = 0
    while contador < len(mensaje_limpio):
        indice = contador % len(clave)
        clave_extendida.append(clave[indice])
        contador = contador + 1

    resultado = ""
    contador = 0
    while contador < len(mensaje_limpio):
        posicion_mensaje = ALFABETO_INGLES.index(mensaje_limpio[contador])
        digito_clave = clave_extendida[contador]
        desplazamiento = DESPLAZAMIENTO_GRONSFELD[digito_clave]

        if modo == "cifrar":
            posicion_nueva = posicion_mensaje + desplazamiento
            if posicion_nueva >= 26:
                posicion_nueva = posicion_nueva - 26
        else:
            posicion_nueva = posicion_mensaje - desplazamiento
            if posicion_nueva < 0:
                posicion_nueva = posicion_nueva + 26

        letra = ALFABETO_INGLES[posicion_nueva]
        resultado = resultado + letra
        contador = contador + 1

    return resultado

# MÉTODO 5: BÍFIDO

def buscar_posicion_bifido(letra):
    letra = letra.upper()
    if letra == 'J':
        letra = 'I'

    fila = 0
    while fila < 5:
        columna = 0
        while columna < 5:
            if MATRIZ_BIFIDO[fila][columna] == letra:
                return fila + 1, columna + 1
            columna = columna + 1
        fila = fila + 1

    return None, None


def buscar_letra_bifido(fila, columna):
    return MATRIZ_BIFIDO[fila - 1][columna - 1]


def metodo_bifido(mensaje, modo):
    mensaje_limpio = ""
    for letra in mensaje:
        letra = letra.upper()
        if letra in ALFABETO_INGLES:
            if letra == 'J':
                letra = 'I'
            mensaje_limpio = mensaje_limpio + letra

    filas = []
    columnas = []
    for letra in mensaje_limpio:
        fila_encontrada, columna_encontrada = buscar_posicion_bifido(letra)
        filas.append(fila_encontrada)
        columnas.append(columna_encontrada)

    cadena_digitos = []
    contador = 0
    while contador < len(filas):
        cadena_digitos.append(filas[contador])
        cadena_digitos.append(columnas[contador])
        contador = contador + 1

    if modo == "cifrar":
        mitad = len(cadena_digitos) // 2

        fila_arriba = []
        fila_abajo = []

        contador = 0
        while contador < mitad:
            fila_arriba.append(cadena_digitos[contador])
            contador = contador + 1

        contador = mitad
        while contador < len(cadena_digitos):
            fila_abajo.append(cadena_digitos[contador])
            contador = contador + 1

        resultado = ""
        contador = 0
        while contador < len(fila_arriba):
            nueva_fila = fila_arriba[contador]
            nueva_col = fila_abajo[contador]
            letra = buscar_letra_bifido(nueva_fila, nueva_col)
            resultado = resultado + letra
            contador = contador + 1

    else:
        impares = []
        pares = []
        contador = 0
        while contador < len(cadena_digitos):
            if contador % 2 == 0:
                impares.append(cadena_digitos[contador])
            else:
                pares.append(cadena_digitos[contador])
            contador = contador + 1

        cadena_reconstruida = impares + pares

        resultado = ""
        contador = 0
        while contador < len(cadena_reconstruida) - 1:
            nueva_fila = cadena_reconstruida[contador]
            nueva_col = cadena_reconstruida[contador + 1]
            letra = buscar_letra_bifido(nueva_fila, nueva_col)
            resultado = resultado + letra
            contador = contador + 2

    return resultado

# MENÚ

def menu():
    print("\n" + "="*40)
    print("       MENÚ DE ENCRIPTACIÓN")
    print("="*40)
    print("1. Método Normal")
    print("2. Método Hill")
    print("3. Método Vigenère")
    print("4. Método Gronsfeld")
    print("5. Método Bífido")
    print("0. Salir")
    print("="*40)


def menu_operacion():
    print("\n1. Cifrar")
    print("2. Descifrar")
    print("0. Volver")


def main():
    print("\n" + "*"*40)
    print("  SISTEMA DE ENCRIPTACIÓN")
    print("*"*40)

    while True:
        menu()
        opcion = input("\nOpción: ")

        if opcion == "0":
            print("\nSaliendo ...")
            break

        elif opcion == "1":
            menu_operacion()
            opcion_operacion = input("\nOpción: ")
            if opcion_operacion == "0":
                continue

            modo = "cifrar"
            if opcion_operacion == "2":
                modo = "descifrar"

            print("\nFormato: Letras A-Z, Ñ y espacios")

            mensaje = ""
            while len(mensaje) == 0:
                mensaje = input("Mensaje: ")
                if len(mensaje) == 0:
                    print("ERROR: Ingrese un mensaje")

            clave = ""
            while len(clave) == 0:
                clave = input("Clave (letras): ")
                if len(clave) == 0:
                    print("ERROR: Ingrese una clave")

            resultado = metodo_normal(mensaje, clave, modo)
            print("\n" + "="*40)
            print("RESULTADO: " + resultado)
            print("="*40)

        elif opcion == "2":
            menu_operacion()
            opcion_operacion = input("\nOpción: ")
            if opcion_operacion == "0":
                continue

            tamano = 0
            while tamano != 2 and tamano != 3:
                print("\nTamaño matriz (2 o 3): ")
                entrada_tamano = input("Tamaño: ")
                if entrada_tamano == "2":
                    tamano = 2
                elif entrada_tamano == "3":
                    tamano = 3
                else:
                    print("ERROR: Ingrese 2 o 3")

            cantidad_esperada = tamano * tamano
            numeros = []
            while len(numeros) != cantidad_esperada:
                print("Matriz CLAVE (" + str(cantidad_esperada) + " números):")
                texto_matriz = input("Clave: ")
                partes = texto_matriz.split(",")
                numeros = []
                hay_error = False
                for parte in partes:
                    parte = parte.strip()
                    if parte == "" or parte == "-":
                        hay_error = True
                    else:
                        try:
                            numeros.append(int(parte))
                        except:
                            hay_error = True
                if hay_error or len(numeros) != cantidad_esperada:
                    print("ERROR: Debe ingresar " + str(cantidad_esperada) + " números separados por coma")
                    numeros = []

            if tamano == 2:
                matriz = [[numeros[0], numeros[1]],
                          [numeros[2], numeros[3]]]
            else:
                matriz = [[numeros[0], numeros[1], numeros[2]],
                          [numeros[3], numeros[4], numeros[5]],
                          [numeros[6], numeros[7], numeros[8]]]

            if tamano == 2:
                determinante = determinante_2x2(matriz)
            else:
                determinante = determinante_3x3(matriz)

            if determinante == 0:
                print("\n" + "="*40)
                print("ERROR: Determinante = 0")
                print("No se puede cifrar ni descifrar")
                print("="*40)

            elif opcion_operacion == "1":
                mensaje = ""
                while len(mensaje) == 0:
                    print("Mensaje (letras): ")
                    mensaje = input("Mensaje: ")
                    if len(mensaje) == 0:
                        print("ERROR: Ingrese un mensaje")

                resultado = metodo_hill(mensaje, matriz, "cifrar")

                print("\n" + "="*40)
                print("MATRIZ CIFRADA:")
                numero_columnas = len(resultado) // tamano
                fila = 0
                while fila < tamano:
                    linea = ""
                    columna = 0
                    while columna < numero_columnas:
                        indice = columna * tamano + fila
                        linea = linea + str(resultado[indice]).rjust(5)
                        columna = columna + 1
                    print(linea)
                    fila = fila + 1
                print("="*40)

            else:
                print("Matriz CIFRADA (fila por fila):")
                matriz_cifrada = []
                numero_columnas = 0
                fila = 0
                while fila < tamano:
                    fila_valida = False
                    while fila_valida == False:
                        texto_fila = input("Fila " + str(fila + 1) + ": ")
                        partes = texto_fila.split(",")
                        fila_numeros = []
                        hay_error = False
                        for parte in partes:
                            parte = parte.strip()
                            if parte == "" or parte == "-":
                                hay_error = True
                            else:
                                try:
                                    fila_numeros.append(int(parte))
                                except:
                                    hay_error = True

                        if hay_error:
                            print("ERROR: Ingrese solo números separados por coma")
                        elif fila == 0:
                            numero_columnas = len(fila_numeros)
                            if numero_columnas == 0:
                                print("ERROR: Ingrese al menos un número")
                            else:
                                fila_valida = True
                        elif len(fila_numeros) != numero_columnas:
                            print("ERROR: La matriz tiene " + str(numero_columnas) + " columnas, ingrese " + str(numero_columnas) + " números")
                        else:
                            fila_valida = True

                    matriz_cifrada.append(fila_numeros)
                    fila = fila + 1

                if tamano == 2:
                    matriz_inversa = matriz_inversa_2x2(matriz)
                else:
                    matriz_inversa = matriz_inversa_3x3(matriz)

                matriz_resultado = multiplicar_matrices(matriz_inversa, matriz_cifrada, tamano, tamano, numero_columnas)

                valores_finales = []
                columna = 0
                while columna < numero_columnas:
                    fila = 0
                    while fila < tamano:
                        valor = matriz_resultado[fila][columna]
                        valor = round(valor)
                        valores_finales.append(valor)
                        fila = fila + 1
                    columna = columna + 1

                texto = ""
                for valor in valores_finales:
                    if valor == 28 or valor == 0:
                        texto = texto + " "
                    elif valor >= 1 and valor <= 27:
                        texto = texto + ALFABETO_HILL[valor - 1]
                    else:
                        texto = texto + "?"

                print("\n" + "="*40)
                print("VALORES: " + str(valores_finales))
                print("MENSAJE: " + texto)
                print("="*40)

        elif opcion == "3":
            menu_operacion()
            opcion_operacion = input("\nOpción: ")
            if opcion_operacion == "0":
                continue

            modo = "cifrar"
            if opcion_operacion == "2":
                modo = "descifrar"

            print("\nFormato: Solo letras A-Z (sin Ñ, sin espacios)")

            mensaje = ""
            while len(mensaje) == 0:
                mensaje = input("Mensaje: ")
                if len(mensaje) == 0:
                    print("ERROR: Ingrese un mensaje")

            clave = ""
            while len(clave) == 0:
                clave = input("Clave (letras): ")
                if len(clave) == 0:
                    print("ERROR: Ingrese una clave")

            resultado = metodo_vigenere(mensaje, clave, modo)
            print("\n" + "="*40)
            print("RESULTADO: " + resultado)
            print("="*40)

        elif opcion == "4":
            menu_operacion()
            opcion_operacion = input("\nOpción: ")
            if opcion_operacion == "0":
                continue

            modo = "cifrar"
            if opcion_operacion == "2":
                modo = "descifrar"

            print("\nFormato: Solo letras A-Z (sin Ñ, sin espacios)")

            mensaje = ""
            while len(mensaje) == 0:
                mensaje = input("Mensaje: ")
                if len(mensaje) == 0:
                    print("ERROR: Ingrese un mensaje")

            print("Clave: Solo números")
            clave = ""
            tiene_digitos = False
            while tiene_digitos == False:
                clave = input("Clave numérica: ")
                for caracter in clave:
                    if caracter.isdigit():
                        tiene_digitos = True
                if tiene_digitos == False:
                    print("ERROR: Ingrese al menos un número")

            resultado = metodo_gronsfeld(mensaje, clave, modo)
            print("\n" + "="*40)
            print("RESULTADO: " + resultado)
            print("="*40)

        elif opcion == "5":
            menu_operacion()
            opcion_operacion = input("\nOpción: ")
            if opcion_operacion == "0":
                continue

            modo = "cifrar"
            if opcion_operacion == "2":
                modo = "descifrar"

            print("\nFormato: Solo letras A-Z (sin espacios)")
            print("Nota: No requiere clave, usa matriz 5x5 fija")

            mensaje = ""
            while len(mensaje) == 0:
                mensaje = input("Mensaje: ")
                if len(mensaje) == 0:
                    print("ERROR: Ingrese un mensaje")

            resultado = metodo_bifido(mensaje, modo)
            print("\n" + "="*40)
            print("RESULTADO: " + resultado)
            print("="*40)

        else:
            print("\nOpción no válida")

        input("\nPresione ENTER para continuar...")


if __name__ == "__main__":
    main()

