import tkinter as tk
from tkinter import messagebox
from school import SistemaEscolar

try:
    import winsound
except ImportError:
    winsound = None


class AppEscolar:
    def __init__(self, root):
        # ventana principal
        self.root = root
        self.root.title("Sistema Escolar")
        self.root.geometry("1100x650")
        self.root.configure(bg="#0a0a0a")
        self.root.withdraw()  # oculta la ventana principal mientras aparece la intro

        # sistema principal
        self.sistema = SistemaEscolar()
        self.sistema.cargar_datos()

        # alumno seleccionado
        self.alumno_actual = None

        # colores estilo oscuro
        self.bg = "#0a0a0a"
        self.panel = "#111111"
        self.panel2 = "#151515"
        self.texto = "#b7ffb7"
        self.acento = "#4aff4a"
        self.borde = "#2f6b2f"
        self.input_bg = "#0d0d0d"
        self.select_bg = "#1e3a1e"
        self.texto_suave = "#8fd68f"

        # primero se muestra la intro
        self.mostrar_intro()

    def mostrar_intro(self):
        # crea una pantalla de inicio antes de abrir la interfaz principal
        self.intro = tk.Toplevel()
        self.intro.title("Conexión")
        self.intro.geometry("900x500")
        self.intro.configure(bg="#050505")
        self.intro.overrideredirect(True)

        # centra la ventana de inicio
        ancho = 900
        alto = 500
        x = (self.intro.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self.intro.winfo_screenheight() // 2) - (alto // 2)
        self.intro.geometry(f"{ancho}x{alto}+{x}+{y}")

        # marco principal de la intro
        self.frame_intro = tk.Frame(
            self.intro,
            bg="#050505",
            highlightbackground="#2f6b2f",
            highlightthickness=1
        )
        self.frame_intro.pack(fill="both", expand=True, padx=12, pady=12)

        self.titulo_intro = tk.Label(
            self.frame_intro,
            text="WIRED",
            bg="#050505",
            fg="#4aff4a",
            font=("Consolas", 32, "bold")
        )
        self.titulo_intro.pack(pady=(70, 15))

        self.subtitulo_intro = tk.Label(
            self.frame_intro,
            text="iniciando conexión...",
            bg="#050505",
            fg="#9dff9d",
            font=("Consolas", 12)
        )
        self.subtitulo_intro.pack()

        self.texto_intro = tk.Label(
            self.frame_intro,
            text="",
            justify="left",
            anchor="w",
            bg="#050505",
            fg="#b7ffb7",
            font=("Consolas", 11)
        )
        self.texto_intro.pack(fill="both", expand=True, padx=40, pady=30)

        self.lineas_intro = [
            "estableciendo enlace con la red...",
            "verificando memoria local...",
            "sincronizando registros de alumnos...",
            "cargando interfaz del sistema...",
            "acceso concedido"
        ]

        self.indice_intro = 0
        self.contenido_intro = ""

        self.pitido_inicio()
        self.animar_intro()

    def pitido_inicio(self):
        # reproduce un pitido corto de arranque
        if winsound:
            try:
                winsound.Beep(880, 120)
                winsound.Beep(660, 120)
            except RuntimeError:
                self.intro.bell()
        else:
            self.intro.bell()

    def animar_intro(self):
        # muestra el texto de arranque línea por línea
        if self.indice_intro < len(self.lineas_intro):
            self.contenido_intro += self.lineas_intro[self.indice_intro] + "\n"
            self.texto_intro.config(text=self.contenido_intro)
            self.indice_intro += 1
            self.intro.after(550, self.animar_intro)
        else:
            self.intro.after(700, self.cerrar_intro_y_mostrar_app)

    def cerrar_intro_y_mostrar_app(self):
        # cierra la intro y abre la interfaz principal
        self.intro.destroy()
        self.root.deiconify()
        self.construir_interfaz()

    def construir_interfaz(self):
        # contenedor principal
        self.main = tk.Frame(self.root, bg=self.bg)
        self.main.pack(fill="both", expand=True, padx=10, pady=10)

        # encabezado
        self.header = tk.Frame(
            self.main,
            bg=self.bg,
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.header.pack(fill="x", pady=(0, 10))

        self.titulo = tk.Label(
            self.header,
            text="Sistema Escolar",
            bg=self.bg,
            fg=self.acento,
            font=("Consolas", 18, "bold"),
            pady=10
        )
        self.titulo.pack()

        self.subtitulo = tk.Label(
            self.header,
            text="nodo conectado",
            bg=self.bg,
            fg=self.texto_suave,
            font=("Consolas", 10)
        )
        self.subtitulo.pack(pady=(0, 8))

        # panel principal
        self.body = tk.Frame(self.main, bg=self.bg)
        self.body.pack(fill="both", expand=True)

        # panel izquierdo (alumnos)
        self.izquierda = tk.Frame(
            self.body,
            bg=self.panel,
            padx=10,
            pady=10,
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.izquierda.pack(side="left", fill="y", padx=(0, 10))

        # panel derecho (notas)
        self.derecha = tk.Frame(
            self.body,
            bg=self.panel2,
            padx=10,
            pady=10,
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.derecha.pack(side="right", fill="both", expand=True)

        # entrada nombre
        tk.Label(
            self.izquierda,
            text="Nombre",
            bg=self.panel,
            fg=self.texto,
            font=("Consolas", 11)
        ).pack(anchor="w")

        self.entry_nombre = tk.Entry(
            self.izquierda,
            bg=self.input_bg,
            fg=self.texto,
            insertbackground=self.texto,
            font=("Consolas", 11),
            relief="flat",
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.entry_nombre.pack(fill="x", pady=5)

        # entrada curso
        tk.Label(
            self.izquierda,
            text="Curso",
            bg=self.panel,
            fg=self.texto,
            font=("Consolas", 11)
        ).pack(anchor="w")

        self.entry_curso = tk.Entry(
            self.izquierda,
            bg=self.input_bg,
            fg=self.texto,
            insertbackground=self.texto,
            font=("Consolas", 11),
            relief="flat",
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.entry_curso.pack(fill="x", pady=5)

        # botón agregar alumno
        tk.Button(
            self.izquierda,
            text="Agregar alumno",
            command=self.agregar_alumno,
            bg="#101810",
            fg=self.acento,
            activebackground="#172417",
            activeforeground="#eaffea",
            relief="flat",
            font=("Consolas", 11, "bold"),
            highlightbackground=self.borde,
            highlightthickness=1
        ).pack(fill="x", pady=8)

        # lista alumnos
        tk.Label(
            self.izquierda,
            text="Alumnos",
            bg=self.panel,
            fg=self.acento,
            font=("Consolas", 11, "bold")
        ).pack(anchor="w", pady=(10, 5))

        self.lista_alumnos = tk.Listbox(
            self.izquierda,
            bg=self.input_bg,
            fg=self.texto,
            selectbackground=self.select_bg,
            selectforeground="#f0fff0",
            font=("Consolas", 11),
            relief="flat",
            highlightbackground=self.borde,
            highlightthickness=1,
            width=30,
            height=20
        )
        self.lista_alumnos.pack(fill="both", expand=True)
        self.lista_alumnos.bind("<<ListboxSelect>>", self.seleccionar_alumno)

        # botón eliminar alumno
        tk.Button(
            self.izquierda,
            text="Eliminar alumno",
            command=self.eliminar_alumno,
            bg="#181010",
            fg="#ff8888",
            activebackground="#241717",
            activeforeground="#ffd6d6",
            relief="flat",
            font=("Consolas", 11, "bold"),
            highlightbackground=self.borde,
            highlightthickness=1
        ).pack(fill="x", pady=8)

        # título alumno seleccionado
        self.label_alumno = tk.Label(
            self.derecha,
            text="Alumno seleccionado: ninguno",
            bg=self.panel2,
            fg=self.acento,
            font=("Consolas", 13, "bold")
        )
        self.label_alumno.pack(anchor="w", pady=5)

        self.label_estado = tk.Label(
            self.derecha,
            text="Estado: en espera",
            bg=self.panel2,
            fg=self.texto_suave,
            font=("Consolas", 10)
        )
        self.label_estado.pack(anchor="w", pady=(0, 10))

        # entrada materia
        tk.Label(
            self.derecha,
            text="Materia",
            bg=self.panel2,
            fg=self.texto,
            font=("Consolas", 11)
        ).pack(anchor="w")

        self.entry_materia = tk.Entry(
            self.derecha,
            bg=self.input_bg,
            fg=self.texto,
            insertbackground=self.texto,
            font=("Consolas", 11),
            relief="flat",
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.entry_materia.pack(fill="x", pady=5)

        # entrada nota
        tk.Label(
            self.derecha,
            text="Nota",
            bg=self.panel2,
            fg=self.texto,
            font=("Consolas", 11)
        ).pack(anchor="w")

        self.entry_nota = tk.Entry(
            self.derecha,
            bg=self.input_bg,
            fg=self.texto,
            insertbackground=self.texto,
            font=("Consolas", 11),
            relief="flat",
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.entry_nota.pack(fill="x", pady=5)

        # botones de notas
        frame_botones = tk.Frame(self.derecha, bg=self.panel2)
        frame_botones.pack(fill="x", pady=8)

        tk.Button(
            frame_botones,
            text="Agregar",
            command=self.agregar_nota,
            bg="#101810",
            fg=self.acento,
            relief="flat",
            font=("Consolas", 11, "bold"),
            highlightbackground=self.borde,
            highlightthickness=1
        ).pack(side="left", expand=True, fill="x", padx=3)

        tk.Button(
            frame_botones,
            text="Editar",
            command=self.editar_nota,
            bg="#101810",
            fg=self.acento,
            relief="flat",
            font=("Consolas", 11, "bold"),
            highlightbackground=self.borde,
            highlightthickness=1
        ).pack(side="left", expand=True, fill="x", padx=3)

        tk.Button(
            frame_botones,
            text="Eliminar",
            command=self.eliminar_nota,
            bg="#181010",
            fg="#ff9b9b",
            relief="flat",
            font=("Consolas", 11, "bold"),
            highlightbackground=self.borde,
            highlightthickness=1
        ).pack(side="left", expand=True, fill="x", padx=3)

        # lista notas
        tk.Label(
            self.derecha,
            text="Notas",
            bg=self.panel2,
            fg=self.acento,
            font=("Consolas", 11, "bold")
        ).pack(anchor="w", pady=(10, 5))

        self.lista_notas = tk.Listbox(
            self.derecha,
            bg=self.input_bg,
            fg=self.texto,
            selectbackground=self.select_bg,
            selectforeground="#f0fff0",
            font=("Consolas", 11),
            relief="flat",
            highlightbackground=self.borde,
            highlightthickness=1
        )
        self.lista_notas.pack(fill="both", expand=True)
        self.lista_notas.bind("<<ListboxSelect>>", self.cargar_nota_seleccionada)

        # promedio
        self.label_promedio = tk.Label(
            self.derecha,
            text="Promedio: -",
            bg=self.panel2,
            fg=self.texto,
            font=("Consolas", 12, "bold")
        )
        self.label_promedio.pack(anchor="w", pady=8)

        # carga inicial
        self.actualizar_lista_alumnos()

    def actualizar_lista_alumnos(self):
        # limpia y vuelve a mostrar la lista de alumnos
        self.lista_alumnos.delete(0, tk.END)
        for i, alumno in enumerate(self.sistema.alumnos):
            self.lista_alumnos.insert(tk.END, f"{i} - {alumno.nombre} ({alumno.curso})")

    def actualizar_lista_notas(self):
        # limpia y vuelve a mostrar las notas del alumno seleccionado
        self.lista_notas.delete(0, tk.END)

        if self.alumno_actual is None:
            self.label_promedio.config(text="Promedio: -")
            return

        for i, nota in enumerate(self.alumno_actual.notas):
            materia = nota.get("Materia", "Sin materia")
            valor = nota.get("Valor", "")
            fecha = nota.get("Fecha", "")
            self.lista_notas.insert(
                tk.END,
                f"{i} - {materia} | {valor} ({fecha})"
            )

        promedio = self.alumno_actual.calcular_promedio()
        if promedio is not None:
            self.label_promedio.config(text=f"Promedio: {round(promedio, 2)}")
        else:
            self.label_promedio.config(text="Promedio: -")

    def agregar_alumno(self):
        # toma los datos de entrada y agrega un alumno nuevo
        nombre = self.entry_nombre.get().strip()
        curso = self.entry_curso.get().strip()

        if not nombre or not curso:
            messagebox.showerror("Error", "Datos inválidos")
            return

        self.sistema.agregar_alumno(nombre, curso)
        self.sistema.guardar_datos()

        self.entry_nombre.delete(0, tk.END)
        self.entry_curso.delete(0, tk.END)

        self.actualizar_lista_alumnos()
        self.label_estado.config(text="Estado: alumno agregado")

    def seleccionar_alumno(self, event=None):
        # obtiene el alumno seleccionado desde la lista visual
        seleccion = self.lista_alumnos.curselection()
        if not seleccion:
            return

        indice = seleccion[0]
        self.alumno_actual = self.sistema.seleccionar_alumno(indice)

        if self.alumno_actual:
            self.label_alumno.config(
                text=f"Alumno seleccionado: {self.alumno_actual.nombre} ({self.alumno_actual.curso})"
            )
            self.label_estado.config(text="Estado: alumno enlazado")
            self.actualizar_lista_notas()

    def eliminar_alumno(self):
        # elimina el alumno seleccionado en la lista
        seleccion = self.lista_alumnos.curselection()
        if not seleccion:
            messagebox.showerror("Error", "Selecciona un alumno")
            return

        indice = seleccion[0]
        self.sistema.eliminar_alumno(indice)
        self.sistema.guardar_datos()

        self.alumno_actual = None
        self.label_alumno.config(text="Alumno seleccionado: ninguno")
        self.label_estado.config(text="Estado: alumno eliminado")
        self.actualizar_lista_alumnos()
        self.actualizar_lista_notas()

    def agregar_nota(self):
        # agrega una nota al alumno seleccionado
        if self.alumno_actual is None:
            messagebox.showerror("Error", "Selecciona un alumno")
            return

        materia = self.entry_materia.get().strip()
        if not materia:
            messagebox.showerror("Error", "Ingresa una materia")
            return

        try:
            valor = float(self.entry_nota.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Ingresa una nota válida")
            return

        self.alumno_actual.agregar_nota(materia, valor)
        self.sistema.guardar_datos()

        self.entry_materia.delete(0, tk.END)
        self.entry_nota.delete(0, tk.END)
        self.actualizar_lista_notas()
        self.label_estado.config(text="Estado: nota agregada")

    def editar_nota(self):
        # edita la nota seleccionada del alumno actual
        if self.alumno_actual is None:
            messagebox.showerror("Error", "Selecciona un alumno")
            return

        seleccion = self.lista_notas.curselection()
        if not seleccion:
            messagebox.showerror("Error", "Selecciona una nota")
            return

        try:
            valor = float(self.entry_nota.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Ingresa una nota válida")
            return

        indice = seleccion[0]
        self.alumno_actual.editar_nota(indice, valor)
        self.sistema.guardar_datos()

        self.entry_nota.delete(0, tk.END)
        self.actualizar_lista_notas()
        self.label_estado.config(text="Estado: nota editada")

    def eliminar_nota(self):
        # elimina la nota seleccionada del alumno actual
        if self.alumno_actual is None:
            messagebox.showerror("Error", "Selecciona un alumno")
            return

        seleccion = self.lista_notas.curselection()
        if not seleccion:
            messagebox.showerror("Error", "Selecciona una nota")
            return

        indice = seleccion[0]
        self.alumno_actual.eliminar_nota(indice)
        self.sistema.guardar_datos()
        self.actualizar_lista_notas()
        self.label_estado.config(text="Estado: nota eliminada")

    def cargar_nota_seleccionada(self, event=None):
        # carga en las entradas la nota seleccionada para editarla más rápido
        if self.alumno_actual is None:
            return

        seleccion = self.lista_notas.curselection()
        if not seleccion:
            return

        indice = seleccion[0]
        nota = self.alumno_actual.notas[indice]

        materia = nota.get("Materia", "")
        valor = nota.get("Valor", "")

        self.entry_materia.delete(0, tk.END)
        self.entry_materia.insert(0, str(materia))

        self.entry_nota.delete(0, tk.END)
        self.entry_nota.insert(0, str(valor))


# iniciar aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = AppEscolar(root)
    root.mainloop()