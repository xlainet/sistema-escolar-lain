import json  # permite guardar y leer datos en formato JSON
from datetime import datetime  # permite obtener fecha actual


class Alumno:
    def __init__(self, nombre, curso):
        # datos básicos del alumno
        self.nombre = nombre
        self.curso = curso
        self.notas = []  # lista donde se guardan sus notas

    def convertir_a_diccionario(self):
        # convierte el objeto a diccionario para poder guardarlo en JSON
        return {
            "nombre": self.nombre,
            "curso": self.curso,
            "notas": self.notas
        }

    @classmethod
    def crear_desde_diccionario(cls, datos):
        # reconstruye un objeto Alumno desde un diccionario (al cargar JSON)
        alumno = cls(datos["nombre"], datos["curso"])
        alumno.notas = datos["notas"]
        return alumno

    def agregar_nota(self, materia, valor):
        # crea una nueva nota con materia, valor y fecha actual
        nota = {
            "Materia": materia,
            "Valor": valor,
            "Fecha": datetime.now().strftime("%d/%m/%Y")
        }
        self.notas.append(nota)
        print("Nota agregada correctamente")

    def eliminar_nota(self, indice):
        # elimina una nota según su posición en la lista
        if 0 <= indice < len(self.notas):
            eliminada = self.notas.pop(indice)
            print("Nota eliminada:", eliminada)
        else:
            print("Índice inválido")

    def editar_nota(self, indice, nuevo_valor):
        # modifica el valor de una nota existente
        if 0 <= indice < len(self.notas):
            self.notas[indice]["Valor"] = nuevo_valor
            print("Nota actualizada")
        else:
            print("Índice inválido")

    def ver_notas(self):
        # muestra todas las notas del alumno
        if not self.notas:
            print("No hay notas")
            return

        for i, nota in enumerate(self.notas):
            print(f"{i} = {nota['Materia']} | {nota['Valor']} | {nota['Fecha']}")

    def calcular_promedio(self):
        # calcula el promedio de las notas
        if not self.notas:
            print("No hay notas para calcular promedio")
            return None

        suma = 0
        for nota in self.notas:
            suma += nota["Valor"]

        promedio = suma / len(self.notas)
        return promedio


class SistemaEscolar:
    def __init__(self):
        # lista que guarda todos los alumnos
        self.alumnos = []

    def agregar_alumno(self, nombre, curso):
        # crea un alumno y lo agrega al sistema
        nuevo_alumno = Alumno(nombre, curso)
        self.alumnos.append(nuevo_alumno)
        print("Alumno agregado correctamente")

    def ver_alumnos(self):
        # muestra todos los alumnos registrados
        if not self.alumnos:
            print("No hay alumnos registrados")
            return

        for i, alumno in enumerate(self.alumnos):
            print(f"{i} = {alumno.nombre} ({alumno.curso})")

    def eliminar_alumno(self, indice):
        # elimina un alumno por índice
        if 0 <= indice < len(self.alumnos):
            eliminado = self.alumnos.pop(indice)
            print(f"Alumno eliminado: {eliminado.nombre}")
        else:
            print("Índice inválido")

    def seleccionar_alumno(self, indice):
        # retorna un alumno específico según índice
        if 0 <= indice < len(self.alumnos):
            return self.alumnos[indice]
        else:
            print("Índice inválido")
            return None

    def guardar_datos(self):
        # convierte todos los alumnos a diccionarios y los guarda en JSON
        lista_diccionarios = []

        for alumno in self.alumnos:
            lista_diccionarios.append(alumno.convertir_a_diccionario())

        with open("alumnos.json", "w", encoding="utf-8") as archivo:
            json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)

    def cargar_datos(self):
        # carga datos desde JSON y reconstruye los objetos Alumno
        try:
            with open("alumnos.json", "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

            self.alumnos = []

            for alumno_diccionario in datos:
                alumno = Alumno.crear_desde_diccionario(alumno_diccionario)
                self.alumnos.append(alumno)

        except FileNotFoundError:
            # si no existe el archivo, inicia con lista vacía
            self.alumnos = []