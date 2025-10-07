class CifradoCesar:
    def __init__(self, alfabeto="ABCDEFGHIJKLMNOPQRSTUVWXYZ", mensaje="", saltos=3):
        self.alfabeto = alfabeto
        self.mensaje = mensaje.upper()
        self.saltos = saltos
        self.tamano = len(self.alfabeto) # Tamaño del alfabeto usado

    def encriptar(self, mensaje=None, saltos=None):
        if mensaje is None:
            mensaje = self.mensaje
        if saltos is None:
            saltos = self.saltos

        mensaje = mensaje.upper()
        resultado = ""

        for letra in mensaje:
            if letra in self.alfabeto:
                pos = self.alfabeto.index(letra)
                nueva_pos = (pos + saltos) % self.tamano
                resultado += self.alfabeto[nueva_pos]
            else:
                # Si no está en el alfabeto, lo dejamos igual
                resultado += letra
        return resultado

    def desencriptar(self, mensaje=None, saltos=None):
        if mensaje is None:
            mensaje = self.mensaje
        if saltos is None:
            saltos = self.saltos

        mensaje = mensaje.upper()
        resultado = ""

        for letra in mensaje:
            if letra in self.alfabeto:
                pos = self.alfabeto.index(letra)
                nueva_pos = (pos - saltos) % self.tamano
                resultado += self.alfabeto[nueva_pos]
            else:
                resultado += letra
        return resultado

    
class CifradoVigenere:
    def __init__(self, alfabeto="ABCDEFGHIJKLMNOPQRSTUVWXYZ", mensaje="", clave="CLAVE"):
        self.alfabeto = alfabeto
        self.mensaje = mensaje.upper()
        self.clave = clave.upper()
        self.tamano = len(self.alfabeto)

    def generar_clave(self, mensaje, clave):
        """
        Genera una clave repetida para que tenga el mismo tamaño que el mensaje
        """
        clave = clave.upper()
        repetida = ""
        i = 0
        for letra in mensaje:
            if letra in self.alfabeto:
                repetida += clave[i % len(clave)]
                i += 1
            else:
                repetida += letra  # conserva espacios u otros símbolos
        return repetida

    def encriptar(self, mensaje=None, clave=None):
        if mensaje is None:
            mensaje = self.mensaje
        if clave is None:
            clave = self.clave

        mensaje = mensaje.upper()
        clave_generada = self.generar_clave(mensaje, clave)
        resultado = ""

        for m, k in zip(mensaje, clave_generada):
            if m in self.alfabeto:
                pos_m = self.alfabeto.index(m)
                pos_k = self.alfabeto.index(k)
                nueva_pos = (pos_m + pos_k) % self.tamano
                resultado += self.alfabeto[nueva_pos]
            else:
                resultado += m
        return resultado

    def desencriptar(self, mensaje=None, clave=None):
        if mensaje is None:
            mensaje = self.mensaje
        if clave is None:
            clave = self.clave

        mensaje = mensaje.upper()
        clave_generada = self.generar_clave(mensaje, clave)
        resultado = ""

        for m, k in zip(mensaje, clave_generada):
            if m in self.alfabeto:
                pos_m = self.alfabeto.index(m)
                pos_k = self.alfabeto.index(k)
                nueva_pos = (pos_m - pos_k) % self.tamano
                resultado += self.alfabeto[nueva_pos]
            else:
                resultado += m
        return resultado

class CifradoBifido:
    def __init__(self, mensaje="", clave=""):
        """
        mensaje: texto a trabajar (se convertirá a mayúsculas y J->I)
        clave:  palabra clave para construir el cuadrado de Polibio 
        """
        self.mensaje = mensaje.upper().replace("J", "I")
        self.clave = clave.upper().replace("J", "I")
        # Alfabeto base sin la J
        self._base = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        # Generar alfabeto personalizado usando la clave y completar con el resto de letras
        self.alfabeto = self._generar_alfabeto_con_clave(self.clave)
        # Crear diccionarios letra -> (fila,col) y (fila,col) -> letra
        self.matriz = self._crear_matriz_desde_alfabeto(self.alfabeto)

    def _generar_alfabeto_con_clave(self, clave):
        """Construye el alfabeto 25-letras a partir de la clave y sin duplicados, luego añade
        las letras que faltan del alfabeto base en orden."""
        visto = set()
        resultado = ""
        for ch in clave:
            if ch in self._base and ch not in visto:
                resultado += ch
                visto.add(ch)
        for ch in self._base:
            if ch not in visto:
                resultado += ch
        return resultado

    def _crear_matriz_desde_alfabeto(self, alf):
        """Devuelve (map_letra_a_coord, map_coord_a_letra) usando el alfabeto dado (25 letras)."""
        mapa = {}
        inverso = {}
        fila, col = 1, 1
        for letra in alf:
            mapa[letra] = (fila, col)
            inverso[(fila, col)] = letra
            col += 1
            if col > 5:
                col = 1
                fila += 1
        return (mapa, inverso)

    def encriptar(self, mensaje=None):
        """Encripta usando el procedimiento Bifid con el alfabeto construido por la clave."""
        if mensaje is None:
            mensaje = self.mensaje
        mensaje = mensaje.upper().replace("J", "I")

        # 1) convertir cada letra válida a sus coordenadas y guardarlas en lista de dígitos
        coords = []
        for letra in mensaje:
            if letra in self.alfabeto:
                f, c = self.matriz[0][letra]
                coords.append(str(f))
                coords.append(str(c))
            # si no está en el alfabeto (espacio, signo), lo ignoramos

        # 2) separar filas y columnas
        filas = coords[0::2]   # dígitos en posiciones pares (0,2,4...) -> filas
        cols  = coords[1::2]   # dígitos en posiciones impares (1,3,5...) -> columnas

        # 3) concatenar filas + columnas (este es el reordenamiento típico del Bifid)
        combinado = filas + cols

        # 4) reagrupar en pares y convertir a letras usando la matriz inversa
        resultado = ""
        for i in range(0, len(combinado), 2):
            par = (int(combinado[i]), int(combinado[i + 1]))
            resultado += self.matriz[1][par]

        return resultado

    def desencriptar(self, mensaje=None):
        """Desencripta un texto que fue cifrado con el mismo alfabeto (clave)."""
        if mensaje is None:
            mensaje = self.mensaje
        mensaje = mensaje.upper().replace("J", "I")

        # 1) convertir el texto cifrado a coordenadas (igual que encriptar para el cifrado)
        coords = []
        for letra in mensaje:
            if letra in self.alfabeto:
                f, c = self.matriz[0][letra]
                coords.append(str(f))
                coords.append(str(c))

        # 2) dividir la lista de coordenadas en dos mitades: primeras 'n' -> filas, restantes -> columnas
        mitad = len(coords) // 2
        filas = coords[:mitad]
        cols  = coords[mitad:]

        # 3) recomponer las coordenadas originales (emparejar fila_i con col_i)
        original = []
        for f, c in zip(filas, cols):
            original.append((int(f), int(c)))

        # 4) convertir cada par de coordenadas a la letra correspondiente
        resultado = "".join(self.matriz[1][par] for par in original)
        return resultado


# Ejemplo de uso
cesar = CifradoCesar(mensaje="El cifrado clasico ejemplo de encriptado basico", saltos=7)

cifrado = cesar.encriptar()
print("Cifrado:", cifrado)

descifrado = cesar.desencriptar(cifrado, 7)
print("Descifrado:", descifrado)


# Ejemplo de uso
vigenere = CifradoVigenere(mensaje="Los cifrados clasicos son realmente asombrosos", clave="Indescifrable")

cifrado = vigenere.encriptar()
print("Cifrado:", cifrado)

descifrado = vigenere.desencriptar(cifrado, "Indescifrable")
print("Descifrado:", descifrado)

# Ejemplo de uso
m = "La desventaja del cifrado clasico son los patrones que se repiten y se pueden descifrar con algoritmos matematicos"
c = "Enigma"
bifido = CifradoBifido(mensaje=m, clave=c)

cifrado = bifido.encriptar()
print("Cifrado:", cifrado)  

descifrado = bifido.desencriptar(cifrado)
print("Descifrado:", descifrado) 





