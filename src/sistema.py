import sqlite3
import hashlib
import os
import random
import datetime
import tkinter as tk
from tkinter import messagebox, ttk

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sistema.db")

CURSOS_POR_CICLO = {
    1: [
        ("Matemática Básica", ["Juan Pérez"]),
        ("Comunicación I", ["María López"]),
        ("Introducción a la Programación", ["Carlos Ruiz", "Pedro Gómez"]),
        ("Metodología del Estudio", ["Ana Torres"]),
        ("Fundamentos de Ingeniería", ["Pedro Gómez"]),
        ("Inglés I", ["Laura Méndez"]),
    ],
    2: [
        ("Matemática I", ["Juan Pérez", "Luis Vega"]),
        ("Comunicación II", ["María López"]),
        ("Programación I", ["Carlos Ruiz", "Diego Silva"]),
        ("Física General", ["Luis Vega"]),
        ("Estadística Descriptiva", ["Diego Silva"]),
        ("Inglés II", ["Laura Méndez"]),
    ],
    3: [
        ("Matemática II", ["Juan Pérez", "Luis Vega"]),
        ("Base de Datos I", ["Ana Torres", "Pedro Gómez"]),
        ("Programación II", ["Carlos Ruiz"]),
        ("Estructuras de Datos", ["Pedro Gómez"]),
        ("Física Aplicada", ["Luis Vega"]),
        ("Inglés III", ["Laura Méndez"]),
    ],
    4: [
        ("Base de Datos II", ["Ana Torres", "Carlos Ruiz"]),
        ("Programación III", ["Carlos Ruiz"]),
        ("Sistemas Operativos", ["Diego Silva", "Luis Vega"]),
        ("Redes I", ["Luis Vega"]),
        ("Investigación Operativa", ["Rosa Medina"]),
        ("Inglés IV", ["Laura Méndez"]),
    ],
    5: [
        ("Ingeniería de Software I", ["Rosa Medina", "Pedro Gómez"]),
        ("Programación Web", ["Carlos Ruiz", "Mario López"]),
        ("Redes II", ["Luis Vega"]),
        ("Arquitectura de Computadoras", ["Mario López"]),
        ("Estadística Inferencial", ["Diego Silva"]),
        ("Inglés V", ["Laura Méndez"]),
    ],
    6: [
        ("Ingeniería de Software II", ["Rosa Medina"]),
        ("Desarrollo Móvil", ["Carlos Ruiz", "Mario López"]),
        ("Inteligencia de Negocios", ["Ana Torres"]),
        ("Seguridad Informática", ["Diego Silva"]),
        ("Gestión de TI", ["Rosa Medina", "Ana Torres"]),
        ("Ética Profesional", ["Laura Méndez"]),
    ],
    7: [
        ("Inteligencia Artificial", ["Sofía Rivas", "Mario López"]),
        ("Desarrollo Cloud", ["Mario López"]),
        ("Auditoría de Sistemas", ["Ana Torres"]),
        ("Calidad de Software", ["Pedro Gómez"]),
        ("Formulación de Proyectos", ["Rosa Medina"]),
        ("Inglés VI", ["Laura Méndez"]),
    ],
    8: [
        ("Compiladores", ["Mario López"]),
        ("Big Data", ["Sofía Rivas"]),
        ("Machine Learning", ["Sofía Rivas", "Diego Silva"]),
        ("Desarrollo DevOps", ["Pedro Gómez"]),
        ("Gestión de Proyectos TI", ["Rosa Medina", "Pedro Gómez"]),
        ("Legislación Informática", ["Laura Méndez"]),
    ],
    9: [
        ("Taller de Proyectos I", ["Pedro Gómez", "Rosa Medina"]),
        ("Robótica", ["Mario López"]),
        ("Ciberseguridad Avanzada", ["Diego Silva"]),
        ("Sistemas Distribuidos", ["Luis Vega"]),
        ("Visión por Computadora", ["Sofía Rivas"]),
        ("Desarrollo Ágil", ["Carlos Ruiz"]),
    ],
    10: [
        ("Taller de Proyectos II", ["Pedro Gómez"]),
        ("Blockchain", ["Sofía Rivas", "Mario López"]),
        ("Computación Cuántica", ["Mario López"]),
        ("Proyecto de Tesis", ["Ana Torres", "Rosa Medina"]),
        ("Dirección de TI", ["Rosa Medina"]),
        ("Prácticas Preprofesionales", ["Laura Méndez"]),
    ],
}


def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='unidades'")
    if not c.fetchone():
        c.execute("DROP TABLE IF EXISTS notas")
        c.execute("DROP TABLE IF EXISTS secciones")
        c.execute("DROP TABLE IF EXISTS cursos")

    c.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            nombre TEXT NOT NULL DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            codigo TEXT UNIQUE NOT NULL,
            ciclo INTEGER NOT NULL DEFAULT 1
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS cursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            ciclo INTEGER NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS secciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            curso_id INTEGER NOT NULL,
            seccion TEXT NOT NULL,
            profesor TEXT NOT NULL,
            FOREIGN KEY (curso_id) REFERENCES cursos(id)
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS notas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudiante_id INTEGER NOT NULL,
            seccion_id INTEGER NOT NULL,
            FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
            FOREIGN KEY (seccion_id) REFERENCES secciones(id)
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS unidades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nota_id INTEGER NOT NULL,
            unidad INTEGER NOT NULL CHECK(unidad IN (1,2,3)),
            actitudinal REAL NOT NULL DEFAULT 0,
            procedimental REAL NOT NULL DEFAULT 0,
            examen REAL NOT NULL DEFAULT 0,
            promedio REAL NOT NULL DEFAULT 0,
            FOREIGN KEY (nota_id) REFERENCES notas(id)
        )
    """)

    c.execute("PRAGMA table_info(unidades)")
    ucols = {r[1] for r in c.fetchall()}
    if "actitudinal" not in ucols:
        c.execute("ALTER TABLE unidades ADD COLUMN actitudinal REAL NOT NULL DEFAULT 0")
    if "procedimental" not in ucols:
        c.execute("ALTER TABLE unidades ADD COLUMN procedimental REAL NOT NULL DEFAULT 0")
    if "examen" not in ucols:
        c.execute("ALTER TABLE unidades ADD COLUMN examen REAL NOT NULL DEFAULT 0")

    c.execute("PRAGMA table_info(estudiantes)")
    cols = [r[1] for r in c.fetchall()]
    if "ciclo" not in cols:
        c.execute("ALTER TABLE estudiantes ADD COLUMN ciclo INTEGER NOT NULL DEFAULT 1")

    c.execute("SELECT COUNT(*) FROM estudiantes")
    if c.fetchone()[0] == 0:
        _seed_data(c)
    c.execute("SELECT COUNT(*) FROM usuarios")
    if c.fetchone()[0] == 0:
        pw = hashlib.sha256("123".encode()).hexdigest()
        c.execute(
            "INSERT INTO usuarios (email, password, nombre) VALUES (?, ?, ?)",
            ("navi@virtual.upt.pe", pw, "Navi"),
        )
    conn.commit()
    conn.close()


def _seed_data(c):
    nombres = [
        "Ana", "Carlos", "María", "José", "Lucía", "Pedro", "Rosa", "Diego",
        "Sofía", "Miguel", "Carmen", "Andrés", "Valeria", "Fernando", "Gabriela",
        "Hugo", "Isabel", "Javier", "Karla", "Luis", "Mónica", "Nicolás",
        "Patricia", "Roberto", "Silvia", "Daniela", "Esteban", "Fabiola",
        "Gustavo", "Helena", "Marco", "Paola", "Renato", "Jimena", "Eduardo",
        "Natalia", "Sergio", "Camila", "Ricardo", "Andrea", "Alejandro",
        "Valentina", "Mauricio", "Cristóbal", "Fernanda", "Benjamín", "Antonia",
        "Sebastián", "Isidora", "Mateo", "Emilia", "Joaquín", "Agustina",
        "Tomás", "Josefina", "Nicolás", "Sofía", "Ximena", "Álvaro", "Luciana",
        "Gabriel", "Renata", "Adrián", "Mariana", "Fabián", "Raúl", "Pamela",
        "Óscar", "Katherine", "Alonso", "Briana", "Iván", "Tania", "Paolo",
        "Ángela", "Saúl", "Melissa", "Héctor", "Paloma", "Óliver", "Kiara",
        "Rafael", "Valeria", "César", "Ariana", "Luis", "Fabiola", "Pedro",
        "Maricielo", "Hans", "Grecia", "Jesús", "Angie", "Piero", "Jazmín",
    ]
    apellidos = [
        "López", "Mendoza", "García", "Torres", "Fernández", "Sánchez",
        "Martínez", "Ramírez", "Castillo", "Ruiz", "Vega", "Ortiz", "Díaz",
        "Herrera", "Campos", "Ríos", "Mora", "Paredes", "Aguilar", "Delgado",
        "Bravo", "Flores", "Silva", "Peña", "Rivas", "Soto", "León", "Cruz",
        "Quispe", "Huamán", "Chávez", "Castillo", "Ramos", "Lozano", "Salazar",
        "Ormeño", "Mendoza", "Ponce", "Molina", "Bravo", "Delgado", "Rojas",
        "Rivera", "Vargas", "Cáceres", "Tapia", "Medina", "Farfán", "Montoya",
        "Pacheco", "Huerta", "Zevallos", "Valladares", "Salas", "Cisneros",
        "Ventura", "Pizarro", "Córdova", "Aponte", "Cárdenas", "Alvarado",
        "Cornejo", "Gutiérrez", "Pineda", "Valdivia", "Nieto", "Benavides",
        "Pachas", "Saldaña", "Cuba", "Santillán", "Escobar", "Marticorena",
        "Ordóñez", "Villanueva", "Neyra", "Quiroz", "Montenegro", "Olórtegui",
        "Pajuelo",
    ]
    estudiantes_list = []
    used = set()
    random.seed(42)
    for _ in range(100):
        for _ in range(200):
            name = f"{random.choice(nombres)} {random.choice(apellidos)}"
            if name not in used:
                used.add(name)
                estudiantes_list.append(name)
                break
        else:
            estudiantes_list.append(f"Estudiante {len(estudiantes_list) + 1}")
    curso_a_secciones = {}
    ciclo_ids = {c: [] for c in range(1, 11)}
    for ciclo, cursos in sorted(CURSOS_POR_CICLO.items()):
        for nombre, profesores in cursos:
            c.execute("INSERT INTO cursos (nombre, ciclo) VALUES (?, ?)", (nombre, ciclo))
            curso_id = c.lastrowid
            ciclo_ids[ciclo].append(curso_id)
            secs = []
            for j, prof in enumerate(profesores):
                sec = "A" if j == 0 else "B"
                c.execute(
                    "INSERT INTO secciones (curso_id, seccion, profesor) VALUES (?, ?, ?)",
                    (curso_id, sec, prof),
                )
                secs.append((c.lastrowid, sec))
            curso_a_secciones[curso_id] = secs

    random.seed(42)
    for i, s in enumerate(estudiantes_list):
        codigo = f"E{1000 + i + 1}"
        ciclo = (i // 10) + 1
        c.execute("INSERT INTO estudiantes (nombre, codigo, ciclo) VALUES (?, ?, ?)", (s, codigo, ciclo))
        est_id = c.lastrowid
        # Cada estudiante lleva todos los 6 cursos de su ciclo
        for cur_id in ciclo_ids[ciclo]:
            sec_id, _ = random.choice(curso_a_secciones[cur_id])
            c.execute(
                "INSERT INTO notas (estudiante_id, seccion_id) VALUES (?, ?)",
                (est_id, sec_id),
            )
            nota_id = c.lastrowid
            for unidad in range(1, 4):
                act = round(random.uniform(5.0, 20.0), 1)
                proc = round(random.uniform(5.0, 20.0), 1)
                exam = round(random.uniform(5.0, 20.0), 1)
                prom = round(act * 0.10 + proc * 0.30 + exam * 0.50, 1)
                c.execute(
                    "INSERT INTO unidades (nota_id, unidad, actitudinal, procedimental, examen, promedio) VALUES (?, ?, ?, ?, ?, ?)",
                    (nota_id, unidad, act, proc, exam, prom),
                )


def hash_pw(password):
    return hashlib.sha256(password.encode()).hexdigest()


def autenticar(email, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "SELECT id, email, nombre FROM usuarios WHERE email = ? AND password = ?",
        (email, hash_pw(password)),
    )
    user = c.fetchone()
    conn.close()
    return user


class Login(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema - Iniciar Sesión")
        self.resizable(False, False)
        self.geometry("420x370")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", padding=(8, 5))
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

        frame = ttk.Frame(self, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Inicio de Sesión", font=("Segoe UI", 14, "bold")).pack(
            pady=(0, 15)
        )
        ttk.Label(frame, text="Correo electrónico:").pack(anchor="w")
        self.email_entry = ttk.Entry(frame, width=40)
        self.email_entry.pack(fill="x", pady=(0, 8))
        self.email_entry.insert(0, "navi@virtual.upt.pe")
        ttk.Label(frame, text="Contraseña:").pack(anchor="w")
        self.pw_entry = ttk.Entry(frame, width=40, show="*")
        self.pw_entry.pack(fill="x", pady=(0, 8))
        self.pw_entry.insert(0, "123")
        self.pw_entry.bind("<Return>", lambda e: self.ingresar())

        ttk.Button(frame, text="Ingresar", command=self.ingresar).pack()

    def ingresar(self):
        email = self.email_entry.get().strip()
        password = self.pw_entry.get()
        if not email or not password:
            messagebox.showerror("Error", "Completa todos los campos.")
            return
        user = autenticar(email, password)
        if user:
            self.destroy()
            app = DashboardWindow(user)
            app.mainloop()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas.")


class DashboardWindow(tk.Tk):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.sim_unidad = 1
        self.title(f"Sistema de Tutoría UPT — {user[2]}")
        self.geometry("1150x720")
        self.minsize(950, 550)

        self._build_ui()
        self._cargar_datos()

    def _build_ui(self):
        # ── Header ──────────────────────────────────────────────
        header = ttk.Frame(self, padding=(15, 8, 15, 8))
        header.pack(fill="x")
        ttk.Label(
            header, text="Sistema de Tutoría UPT",
            font=("Segoe UI", 14, "bold"),
        ).pack(side="left")
        ttk.Label(
            header, text=f"  |  {self.user[2]}  ({self.user[1]})",
            font=("Segoe UI", 10),
        ).pack(side="left")
        ttk.Button(
            header, text="Cerrar Sesión", command=self._cerrar_sesion,
        ).pack(side="right")

        ttk.Separator(self, orient="horizontal").pack(fill="x")

        # ── Body: sidebar + content ─────────────────────────────
        body = ttk.Frame(self)
        body.pack(fill="both", expand=True)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        # ── Sidebar ─────────────────────────────────────────────
        sidebar = ttk.Frame(body, padding=(10, 10, 10, 10), width=180)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        ttk.Label(
            sidebar, text="Módulos", font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        self.btn_dashboard = ttk.Button(
            sidebar, text="Dashboard", command=self._refresh_dashboard,
        )
        self.btn_dashboard.pack(fill="x", pady=3, ipady=4)

        ttk.Button(
            sidebar, text="Módulo Académico",
            command=self._ir_academico,
        ).pack(fill="x", pady=3, ipady=4)

        ttk.Button(
            sidebar, text="Desarrollador",
            command=self._ir_desarrollador,
        ).pack(fill="x", pady=3, ipady=4)

        ttk.Separator(sidebar, orient="horizontal").pack(fill="x", pady=12)

        ttk.Label(
            sidebar, text="Simulación", font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", pady=(0, 5))
        self.sim_combo = ttk.Combobox(
            sidebar,
            values=["Unidad 1", "Unidad 2", "Unidad 3"],
            state="readonly",
            width=12,
        )
        self.sim_combo.current(0)
        self.sim_combo.pack(fill="x", pady=(0, 5))
        self.sim_combo.bind("<<ComboboxSelected>>", self._on_sim_change)

        # ── Content area ────────────────────────────────────────
        self.content_frame = ttk.Frame(body, padding=(15, 10, 15, 10))
        self.content_frame.grid(row=0, column=1, sticky="nsew")

        self._build_dashboard_content()

    # ── Dashboard content ─────────────────────────────────────
    def _build_dashboard_content(self):
        main = self.content_frame

        # Limpiar contenido previo
        for w in main.winfo_children():
            w.destroy()

        # Fecha
        hoy = datetime.date.today()
        fecha_str = hoy.strftime("%A %d de %B %Y")

        ttk.Label(
            main, text="Dashboard", font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w")
        ttk.Label(
            main, text=fecha_str, font=("Segoe UI", 10), foreground="gray",
        ).pack(anchor="w", pady=(0, 10))

        # ── Banner de alerta ────────────────────────────────────
        self.alert_frame = ttk.Frame(main)
        self.alert_frame.pack(fill="x", pady=(0, 8))

        # ── Stats cards ─────────────────────────────────────────
        stats_frame = ttk.Frame(main)
        stats_frame.pack(fill="x", pady=(0, 10))
        for i in range(4):
            stats_frame.columnconfigure(i, weight=1)

        self.stat_total = self._crear_stat_card(stats_frame, "Total Estudiantes", "0")
        self.stat_total.grid(row=0, column=0, padx=4, sticky="nsew")
        self.stat_riesgo = self._crear_stat_card(stats_frame, "En Riesgo (<12)", "0")
        self.stat_riesgo.grid(row=0, column=1, padx=4, sticky="nsew")
        self.stat_critico = self._crear_stat_card(stats_frame, "Crítico (<10)", "0")
        self.stat_critico.grid(row=0, column=2, padx=4, sticky="nsew")
        self.stat_cursos = self._crear_stat_card(stats_frame, "Cursos Activos", "0")
        self.stat_cursos.grid(row=0, column=3, padx=4, sticky="nsew")

        # ── Contenido principal (2 columnas) ────────────────────
        content = ttk.Frame(main)
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        # ── Columna izquierda: Estudiantes en riesgo ────────────
        left = ttk.LabelFrame(content, text="Estudiantes en Riesgo Académico", padding=10)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        self.risk_tree = ttk.Treeview(
            left,
            columns=("codigo", "nombre", "ciclo", "curso", "promedio", "riesgo"),
            show="headings",
            height=12,
        )
        self.risk_tree.heading("codigo", text="Código")
        self.risk_tree.heading("nombre", text="Nombre")
        self.risk_tree.heading("ciclo", text="Ciclo")
        self.risk_tree.heading("curso", text="Curso con menor promedio")
        self.risk_tree.heading("promedio", text="Promedio")
        self.risk_tree.heading("riesgo", text="Riesgo")

        self.risk_tree.column("codigo", width=80, minwidth=70)
        self.risk_tree.column("nombre", width=160, minwidth=120)
        self.risk_tree.column("ciclo", width=55, minwidth=45)
        self.risk_tree.column("curso", width=200, minwidth=140)
        self.risk_tree.column("promedio", width=80, minwidth=60)
        self.risk_tree.column("riesgo", width=80, minwidth=70)

        vsb = ttk.Scrollbar(left, orient="vertical", command=self.risk_tree.yview)
        self.risk_tree.configure(yscrollcommand=vsb.set)
        self.risk_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        self.risk_tree.tag_configure("critico", background="#FEE2E2")
        self.risk_tree.tag_configure("alto", background="#FFEDD5")
        self.risk_tree.tag_configure("moderado", background="#FEF3C7")

        btn_frame_left = ttk.Frame(left)
        btn_frame_left.pack(fill="x", pady=(8, 0))
        ttk.Button(
            btn_frame_left, text="Ver Ficha del Estudiante",
            command=self._ver_ficha_estudiante,
        ).pack(side="left")

        # ── Columna derecha ─────────────────────────────────────
        right = ttk.Frame(content)
        right.grid(row=0, column=1, sticky="nsew")

        # Actividad reciente
        act_rec = ttk.LabelFrame(right, text="Actividad Reciente", padding=10)
        act_rec.pack(fill="both", expand=True)

        self.actividad_listbox = tk.Listbox(
            act_rec, font=("Segoe UI", 9), activestyle="none",
        )
        self.actividad_listbox.pack(fill="both", expand=True)

    def _crear_stat_card(self, parent, titulo, valor):
        card = ttk.Frame(parent, relief="solid", borderwidth=1, padding=12)
        ttk.Label(card, text=titulo, font=("Segoe UI", 9), foreground="gray").pack(anchor="w")
        lbl_valor = ttk.Label(card, text=valor, font=("Segoe UI", 20, "bold"))
        lbl_valor.pack(anchor="w", pady=(4, 0))
        card._lbl_valor = lbl_valor
        return card

    def _cargar_datos(self):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()

        c.execute("SELECT COUNT(*) FROM estudiantes")
        total = c.fetchone()[0]

        c.execute("""
            SELECT COUNT(DISTINCT e.id)
            FROM estudiantes e
            JOIN notas n ON n.estudiante_id = e.id
            JOIN unidades u ON u.nota_id = n.id
            WHERE u.promedio < 12
        """)
        en_riesgo = c.fetchone()[0]

        c.execute("""
            SELECT COUNT(DISTINCT e.id)
            FROM estudiantes e
            JOIN notas n ON n.estudiante_id = e.id
            JOIN unidades u ON u.nota_id = n.id
            WHERE u.promedio < 10
        """)
        critico = c.fetchone()[0]

        c.execute("SELECT COUNT(*) FROM cursos")
        total_cursos = c.fetchone()[0]

        self.stat_total._lbl_valor.config(text=str(total))
        self.stat_riesgo._lbl_valor.config(text=str(en_riesgo))
        self.stat_critico._lbl_valor.config(text=str(critico))
        self.stat_cursos._lbl_valor.config(text=str(total_cursos))

        # Banner de alerta
        for w in self.alert_frame.winfo_children():
            w.destroy()
        if critico > 0:
            alerta = ttk.Frame(self.alert_frame, relief="solid", borderwidth=1)
            alerta.pack(fill="x")
            ttk.Label(
                alerta,
                text=f"  Tienes {critico} estudiante(s) en situacion critica que requieren atencion inmediata.",
                font=("Segoe UI", 10), foreground="#991B1B", background="#FEE2E2",
            ).pack(fill="x", padx=2, pady=6)

        # Estudiantes en riesgo
        c.execute("""
            SELECT e.codigo, e.nombre, e.ciclo, cu.nombre, MIN(u.promedio) as min_prom
            FROM estudiantes e
            JOIN notas n ON n.estudiante_id = e.id
            JOIN secciones s ON s.id = n.seccion_id
            JOIN cursos cu ON cu.id = s.curso_id
            JOIN unidades u ON u.nota_id = n.id
            GROUP BY e.id, cu.nombre
            HAVING min_prom < 14
            ORDER BY min_prom ASC
            LIMIT 30
        """)
        rows = c.fetchall()
        conn.close()

        seen = {}
        for codigo, nombre, ciclo, curso, min_prom in rows:
            if codigo not in seen:
                seen[codigo] = (codigo, nombre, ciclo, curso, min_prom)

        for item in self.risk_tree.get_children():
            self.risk_tree.delete(item)

        for codigo, nombre, ciclo, curso, prom in list(seen.values())[:10]:
            if prom < 10:
                riesgo, tag = "Critico", "critico"
            elif prom < 12:
                riesgo, tag = "Alto", "alto"
            else:
                riesgo, tag = "Moderado", "moderado"
            self.risk_tree.insert(
                "", "end",
                values=(codigo, nombre, ciclo, curso, f"{prom:.1f}", riesgo),
                tags=(tag,),
            )

        # Actividad reciente simulada
        actividades = [
            "Entrevista completada - Ana Lopez (Matematica Basica)",
            "Justificacion revisada - Carlos Mendoza (Comunicacion I)",
            "Seguimiento registrado - Maria Garcia (Programacion I)",
            "Entrevista programada - Jose Torres (Fisica General)",
            "Acuerdo de seguimiento - Lucia Fernandez (Redes I)",
        ]
        self.actividad_listbox.delete(0, "end")
        for act in actividades:
            self.actividad_listbox.insert("end", act)

    # ── Navegación ─────────────────────────────────────────────
    def _ver_ficha_estudiante(self):
        sel = self.risk_tree.selection()
        if not sel:
            messagebox.showinfo("Detalle", "Selecciona un estudiante de la tabla.")
            return
        valores = self.risk_tree.item(sel[0], "values")
        DetalleEstudiante(self, valores[0], valores[1], self.sim_unidad)

    def _ir_academico(self):
        AcademicoWindow(self)

    def _ir_desarrollador(self):
        DesarrolladorWindow(self)

    def _refresh_dashboard(self):
        self._build_dashboard_content()
        self._cargar_datos()

    def _on_sim_change(self, event=None):
        self.sim_unidad = self.sim_combo.current() + 1

    def _cerrar_sesion(self):
        self.destroy()
        init_db()
        login = Login()
        login.mainloop()


class DetalleEstudiante(tk.Toplevel):
    def __init__(self, parent, codigo, nombre, sim_unidad=1):
        super().__init__(parent)
        self.main = parent
        self.sim_unidad = sim_unidad
        self.codigo = codigo
        self.title(f"Detalle - {nombre}")
        self.geometry("800x500")
        self.minsize(700, 400)

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT id, nombre, codigo, ciclo FROM estudiantes WHERE codigo = ?", (self.codigo,))
        est = c.fetchone()
        conn.close()
        if not est:
            messagebox.showerror("Error", "Estudiante no encontrado.")
            self.destroy()
            return
        self.estudiante_id = est[0]
        self._nombre = est[1]
        self._codigo = est[2]
        self._ciclo = est[3]

        self._build_ui()
        self._cargar_cursos()

    def _build_ui(self):
        main = ttk.Frame(self, padding=15)
        main.pack(fill="both", expand=True)

        ttk.Label(
            main, text="Ficha del Estudiante", font=("Segoe UI", 14, "bold")
        ).pack(anchor="w")

        info = ttk.Frame(main)
        info.pack(fill="x", pady=8)
        ttk.Label(
            info,
            text=f"{self._nombre}  |  {self._codigo}  |  Ciclo {self._ciclo}",
            font=("Segoe UI", 11),
        ).pack(anchor="w")

        ttk.Separator(main, orient="horizontal").pack(fill="x", pady=5)

        ttk.Label(main, text="Cursos:", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        list_frame = ttk.Frame(main)
        list_frame.pack(fill="x", pady=(2, 8))

        self.cursos_listbox = tk.Listbox(list_frame, font=("Segoe UI", 10), height=6)
        scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.cursos_listbox.yview)
        self.cursos_listbox.configure(yscrollcommand=scroll.set)
        self.cursos_listbox.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.cursos_listbox.bind("<<ListboxSelect>>", self._on_curso_select)

        ttk.Separator(main, orient="horizontal").pack(fill="x", pady=5)

        self.detail_frame = ttk.LabelFrame(main, text="Detalle del Curso", padding=10)
        self.detail_frame.pack(fill="both", expand=True)

        self._placeholder = ttk.Label(
            self.detail_frame,
            text="Selecciona un curso de la lista para ver sus notas.",
            font=("Segoe UI", 10),
        )
        self._placeholder.pack(anchor="w")

        self._curso_nota_ids = []

    def _cargar_cursos(self):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            SELECT cu.nombre, cu.ciclo, s.seccion, s.profesor, n.id
            FROM notas n
            JOIN secciones s ON s.id = n.seccion_id
            JOIN cursos cu ON cu.id = s.curso_id
            WHERE n.estudiante_id = ?
            ORDER BY cu.ciclo, cu.nombre
        """, (self.estudiante_id,))
        rows = c.fetchall()
        conn.close()

        self._curso_nota_ids = []
        for r in rows:
            display = f"{r[0]} (Ciclo {r[1]}, Sec. {r[2]} - {r[3]})"
            self.cursos_listbox.insert("end", display)
            self._curso_nota_ids.append(r[4])

    def _on_curso_select(self, event=None):
        sel = self.cursos_listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        nota_id = self._curso_nota_ids[idx]

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()

        c.execute("""
            SELECT cu.nombre, cu.ciclo, s.seccion, s.profesor
            FROM notas n
            JOIN secciones s ON s.id = n.seccion_id
            JOIN cursos cu ON cu.id = s.curso_id
            WHERE n.id = ?
        """, (nota_id,))
        curso_info = c.fetchone()

        c.execute(
            "SELECT unidad, actitudinal, procedimental, examen, promedio FROM unidades WHERE nota_id = ? ORDER BY unidad",
            (nota_id,),
        )
        unidades_rows = c.fetchall()
        conn.close()

        for w in self.detail_frame.winfo_children():
            w.destroy()

        cabecera = ttk.Frame(self.detail_frame)
        cabecera.pack(fill="x", pady=(0, 8))
        ttk.Label(
            cabecera,
            text=f"{curso_info[0]}",
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w")
        info_line = ttk.Frame(cabecera)
        info_line.pack(anchor="w")
        ttk.Label(
            info_line,
            text=f"Ciclo {curso_info[1]}  |  Sección {curso_info[2]}  |  ",
            font=("Segoe UI", 10),
        ).pack(side="left")
        prof_link = ttk.Label(
            info_line,
            text=curso_info[3],
            font=("Segoe UI", 10, "underline"),
            foreground="#2563EB",
            cursor="hand2",
        )
        prof_link.pack(side="left")
        prof_link.bind(
            "<Button-1>",
            lambda e, p=curso_info[3]: AcademicoWindow(self, profesor_seleccionado=p),
        )

        cols = ("unidad", "actitudinal", "procedimental", "examen", "promedio")
        tree = ttk.Treeview(
            self.detail_frame,
            columns=cols,
            show="headings",
            height=3,
        )
        tree.heading("unidad", text="Unidad")
        tree.heading("actitudinal", text="Actitudinal (10%)")
        tree.heading("procedimental", text="Procedimental (30%)")
        tree.heading("examen", text="Examen (50%)")
        tree.heading("promedio", text="Promedio")

        tree.column("unidad", width=80, anchor="center", minwidth=60)
        tree.column("actitudinal", width=150, anchor="center", minwidth=100)
        tree.column("procedimental", width=150, anchor="center", minwidth=100)
        tree.column("examen", width=140, anchor="center", minwidth=90)
        tree.column("promedio", width=120, anchor="center", minwidth=80)

        for row in unidades_rows:
            unidad, act, proc, exam, prom = row
            tree.insert(
                "", "end",
                values=(f"Unidad {unidad}", f"{act:.1f}", f"{proc:.1f}", f"{exam:.1f}", f"{prom:.1f}"),
            )

        tree.tag_configure("rojo", background="#ffcccc")
        tree.tag_configure("verde", background="#ccffcc")

        for child in tree.get_children():
            vals = tree.item(child, "values")
            prom_val = float(vals[4])
            if prom_val < 12:
                tree.item(child, tags=("rojo",))
            elif prom_val > 16:
                tree.item(child, tags=("verde",))

        tree.pack(fill="x", pady=(5, 0))


class DesarrolladorWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.main = parent
        self.title("Módulo de Desarrollador")
        self.resizable(False, False)
        self.geometry("350x150")

        frame = ttk.Frame(self, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame, text="Módulo de Desarrollador", font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 15))

        row = ttk.Frame(frame)
        row.pack(fill="x")
        ttk.Label(row, text="Unidad de simulación:").pack(side="left")
        self.dev_combo = ttk.Combobox(
            row,
            values=["Unidad 1", "Unidad 2", "Unidad 3"],
            state="readonly",
            width=14,
        )
        self.dev_combo.current(parent.sim_unidad - 1)
        self.dev_combo.pack(side="left", padx=10)
        self.dev_combo.bind("<<ComboboxSelected>>", self._on_dev_unit_change)

    def _on_dev_unit_change(self, event=None):
        self.main.sim_unidad = self.dev_combo.current() + 1


class AcademicoWindow(tk.Toplevel):
    def __init__(self, parent, profesor_seleccionado=None, alumno_seleccionado=None):
        super().__init__(parent)
        self.main = parent
        self.title("Módulo de Consulta Académica")
        self.geometry("1100x600")
        self.minsize(900, 450)

        self.modo = "curso"
        self._build_ui()
        self._cargar_datos_iniciales()

        if profesor_seleccionado:
            self.modo = "docente"
            self._actualizar_modo()
            self._seleccionar_profesor(profesor_seleccionado)
        elif alumno_seleccionado:
            self.modo = "alumno"
            self._actualizar_modo()
            self._seleccionar_alumno(alumno_seleccionado)

    def _build_ui(self):
        main = ttk.Frame(self)
        main.pack(fill="both", expand=True)

        left = ttk.LabelFrame(main, text="Sintonizador", padding=(12, 8), width=320)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        mode_frame = ttk.Frame(left)
        mode_frame.pack(fill="x", pady=(5, 10))
        self.btn_curso = ttk.Button(
            mode_frame, text="▸ Ver por Curso", command=lambda: self._cambiar_modo("curso")
        )
        self.btn_curso.pack(side="left", fill="x", expand=True, padx=(0, 1))
        self.btn_docente = ttk.Button(
            mode_frame, text="  Ver por Docente", command=lambda: self._cambiar_modo("docente")
        )
        self.btn_docente.pack(side="left", fill="x", expand=True, padx=(1, 1))
        self.btn_alumno = ttk.Button(
            mode_frame, text="  Ver por Alumno", command=lambda: self._cambiar_modo("alumno")
        )
        self.btn_alumno.pack(side="left", fill="x", expand=True, padx=(1, 0))

        ttk.Label(left, text="Buscar:").pack(anchor="w")
        self.search_entry = ttk.Entry(left)
        self.search_entry.pack(fill="x", pady=(2, 5))
        self.search_entry.bind("<KeyRelease>", self._filtrar_resultados)

        ttk.Label(left, text="Resultados:").pack(anchor="w")
        list_frame = ttk.Frame(left)
        list_frame.pack(fill="both", expand=True, pady=(2, 0))
        self.result_listbox = tk.Listbox(list_frame, font=("Segoe UI", 10))
        scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.result_listbox.yview)
        self.result_listbox.configure(yscrollcommand=scroll.set)
        self.result_listbox.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.result_listbox.bind("<<ListboxSelect>>", self._on_select_result)

        self.right_frame = ttk.Frame(main, padding=20)
        self.right_frame.pack(side="left", fill="both", expand=True)

        self._placeholder = ttk.Label(
            self.right_frame,
            text="Selecciona un modo y busca para comenzar.",
            font=("Segoe UI", 11),
            foreground="gray",
        )
        self._placeholder.pack(expand=True)

        self.cursos_data = []
        self.docentes_data = []
        self.alumnos_data = []
        self._current_data = []

    def _cargar_datos_iniciales(self):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT id, nombre, ciclo FROM cursos ORDER BY ciclo, nombre")
        self.cursos_data = c.fetchall()
        c.execute("SELECT DISTINCT profesor FROM secciones ORDER BY profesor")
        self.docentes_data = [r[0] for r in c.fetchall()]
        sim = self._get_sim_unidad()
        c.execute("""
            SELECT e.id, e.nombre, e.codigo, e.ciclo, MIN(u.promedio)
            FROM estudiantes e
            JOIN notas n ON n.estudiante_id = e.id
            JOIN unidades u ON u.nota_id = n.id
            WHERE u.unidad = ?
            GROUP BY e.id
            ORDER BY MIN(u.promedio) ASC
        """, (sim,))
        self.alumnos_data = c.fetchall()
        conn.close()
        self._filtrar_resultados()

    def _cambiar_modo(self, modo):
        self.modo = modo
        self._actualizar_modo()
        self._limpiar_panel_derecho()

    def _actualizar_modo(self):
        self.btn_curso.config(text="▸ Ver por Curso" if self.modo == "curso" else "  Ver por Curso")
        self.btn_docente.config(text="▸ Ver por Docente" if self.modo == "docente" else "  Ver por Docente")
        self.btn_alumno.config(text="▸ Ver por Alumno" if self.modo == "alumno" else "  Ver por Alumno")
        self._filtrar_resultados()

    def _get_sim_unidad(self):
        if hasattr(self.main, "sim_unidad"):
            return self.main.sim_unidad
        return 1

    def _filtrar_resultados(self, event=None):
        query = self.search_entry.get().lower()
        self.result_listbox.delete(0, "end")
        self._current_data = []

        if self.modo == "curso":
            for cid, nombre, ciclo in self.cursos_data:
                if not query or query in nombre.lower() or query in str(ciclo):
                    self.result_listbox.insert("end", f"{nombre} (Ciclo {ciclo})")
                    self._current_data.append(("curso", cid))
        elif self.modo == "docente":
            for prof in self.docentes_data:
                if not query or query in prof.lower():
                    self.result_listbox.insert("end", prof)
                    self._current_data.append(("docente", prof))
        else:
            for eid, nombre, codigo, ciclo, min_prom in self.alumnos_data:
                if not query or query in nombre.lower() or query in codigo.lower():
                    riesgo = "⚠" if min_prom is not None and min_prom < 12 else ""
                    display = f"{codigo} - {nombre} {riesgo}"
                    self.result_listbox.insert("end", display)
                    self._current_data.append(("alumno", eid))

    def _on_select_result(self, event=None):
        sel = self.result_listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        tipo, valor = self._current_data[idx]
        if tipo == "curso":
            self._mostrar_curso(valor)
        elif tipo == "docente":
            self._mostrar_docente(valor)
        else:
            self._mostrar_alumno(valor)

    def _limpiar_panel_derecho(self):
        for w in self.right_frame.winfo_children():
            w.destroy()

    def _mostrar_curso(self, curso_id):
        self._limpiar_panel_derecho()
        sim = self._get_sim_unidad()

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            SELECT cu.nombre, cu.ciclo, s.seccion, s.profesor
            FROM cursos cu
            JOIN secciones s ON s.curso_id = cu.id
            WHERE cu.id = ?
            ORDER BY s.seccion
        """, (curso_id,))
        rows = c.fetchall()
        if not rows:
            conn.close()
            return
        nombre_curso, ciclo = rows[0][0], rows[0][1]

        c.execute("""
            SELECT e.nombre, e.codigo, u.promedio, e.id
            FROM notas n
            JOIN estudiantes e ON e.id = n.estudiante_id
            JOIN secciones s ON s.id = n.seccion_id
            LEFT JOIN unidades u ON u.nota_id = n.id AND u.unidad = ?
            WHERE s.curso_id = ?
            ORDER BY e.nombre
        """, (sim, curso_id))
        estudiantes = c.fetchall()
        conn.close()

        ttk.Label(
            self.right_frame, text=nombre_curso, font=("Segoe UI", 16, "bold")
        ).pack(anchor="w")
        ttk.Label(
            self.right_frame, text=f"Ciclo {ciclo}", font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(0, 8))

        for r in rows:
            pf = ttk.Frame(self.right_frame)
            pf.pack(fill="x", pady=2)
            ttk.Label(pf, text=f"Sección {r[2]}:", font=("Segoe UI", 10)).pack(side="left")
            link = ttk.Label(
                pf, text=r[3], font=("Segoe UI", 10, "underline"),
                foreground="#2563EB", cursor="hand2"
            )
            link.pack(side="left", padx=4)
            link.bind("<Button-1>", lambda e, p=r[3]: self._ir_a_docente(p))

        ttk.Separator(self.right_frame, orient="horizontal").pack(fill="x", pady=10)
        ttk.Label(
            self.right_frame, text=f"Alumnos inscritos ({len(estudiantes)})",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 5))

        if estudiantes:
            tree = ttk.Treeview(
                self.right_frame,
                columns=("nombre", "codigo", "promedio"),
                show="headings",
                height=min(len(estudiantes), 10),
            )
            tree.heading("nombre", text="Nombre")
            tree.heading("codigo", text="Código")
            tree.heading("promedio", text=f"Promedio U{sim}")
            tree.column("nombre", width=200)
            tree.column("codigo", width=100)
            tree.column("promedio", width=100)
            for e in estudiantes:
                prom_text = f"{e[2]:.1f}" if e[2] is not None else "—"
                tree.insert("", "end", iid=str(e[3]), values=(e[0], e[1], prom_text))
            tree.bind("<Double-1>", lambda e, t=tree: self._ir_a_alumno(int(t.selection()[0])) if t.selection() else None)
            tree.pack(fill="x")

    def _mostrar_docente(self, profesor):
        self._limpiar_panel_derecho()
        sim = self._get_sim_unidad()

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            SELECT cu.id, cu.nombre, cu.ciclo, s.seccion
            FROM secciones s
            JOIN cursos cu ON cu.id = s.curso_id
            WHERE s.profesor = ?
            ORDER BY cu.ciclo, cu.nombre
        """, (profesor,))
        cursos = c.fetchall()

        c.execute("""
            SELECT cu.nombre, e.nombre, e.codigo, e.id
            FROM notas n
            JOIN estudiantes e ON e.id = n.estudiante_id
            JOIN secciones s ON s.id = n.seccion_id
            JOIN cursos cu ON cu.id = s.curso_id
            WHERE s.profesor = ?
            ORDER BY cu.nombre, e.nombre
        """, (profesor,))
        estudiantes = c.fetchall()
        conn.close()

        ttk.Label(
            self.right_frame, text=profesor, font=("Segoe UI", 16, "bold")
        ).pack(anchor="w")
        total = len(set((e[1], e[2]) for e in estudiantes))
        ttk.Label(
            self.right_frame, text=f"Total de alumnos: {total}",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(0, 10))

        ttk.Label(
            self.right_frame, text=f"Cursos asignados ({len(cursos)})",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 5))

        for cu in cursos:
            cid, nombre, ciclo, seccion = cu
            card = ttk.Frame(self.right_frame, relief="solid", borderwidth=1)
            card.pack(fill="x", pady=3)
            lbl = ttk.Label(
                card, text=f"  {nombre} (Ciclo {ciclo}, Sec. {seccion})",
                font=("Segoe UI", 10), cursor="hand2"
            )
            lbl.pack(padx=10, pady=6, anchor="w")
            lbl.bind("<Button-1>", lambda e, cid=cid: self._ir_a_curso(cid))
            card.bind("<Button-1>", lambda e, cid=cid: self._ir_a_curso(cid))

        ttk.Separator(self.right_frame, orient="horizontal").pack(fill="x", pady=10)
        ttk.Label(
            self.right_frame, text=f"Todos los alumnos ({len(estudiantes)})",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 5))

        if estudiantes:
            tree = ttk.Treeview(
                self.right_frame,
                columns=("curso", "nombre", "codigo"),
                show="headings",
                height=min(len(estudiantes), 10),
            )
            tree.heading("curso", text="Curso")
            tree.heading("nombre", text="Nombre")
            tree.heading("codigo", text="Código")
            tree.column("curso", width=200)
            tree.column("nombre", width=200)
            tree.column("codigo", width=100)
            for e in estudiantes:
                tree.insert("", "end", iid=str(e[3]), values=(e[0], e[1], e[2]))
            tree.bind("<Double-1>", lambda e, t=tree: self._ir_a_alumno(int(t.selection()[0])) if t.selection() else None)
            tree.pack(fill="x")

    def _mostrar_alumno(self, estudiante_id):
        self._limpiar_panel_derecho()
        sim = self._get_sim_unidad()

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT nombre, codigo, ciclo FROM estudiantes WHERE id = ?", (estudiante_id,))
        est = c.fetchone()
        if not est:
            conn.close()
            return
        nombre, codigo, ciclo = est

        ttk.Label(
            self.right_frame, text=nombre, font=("Segoe UI", 16, "bold")
        ).pack(anchor="w")
        ttk.Label(
            self.right_frame, text=f"{codigo}  |  Ciclo {ciclo}", font=("Segoe UI", 11)
        ).pack(anchor="w")
        ttk.Separator(self.right_frame, orient="horizontal").pack(fill="x", pady=10)

        c.execute("""
            SELECT cu.nombre, cu.ciclo, s.seccion, s.profesor, n.id, cu.id
            FROM notas n
            JOIN secciones s ON s.id = n.seccion_id
            JOIN cursos cu ON cu.id = s.curso_id
            WHERE n.estudiante_id = ?
            ORDER BY cu.ciclo, cu.nombre
        """, (estudiante_id,))
        cursos = c.fetchall()

        for curso_nombre, curso_ciclo, seccion, profesor, nota_id, curso_id in cursos:
            card = ttk.LabelFrame(self.right_frame, text=curso_nombre, padding=8)
            card.pack(fill="x", pady=4)

            row = ttk.Frame(card)
            row.pack(fill="x")
            ttk.Label(row, text="Docente: ", font=("Segoe UI", 10)).pack(side="left")
            link = ttk.Label(
                row, text=profesor, font=("Segoe UI", 10, "underline"),
                foreground="#2563EB", cursor="hand2",
            )
            link.pack(side="left")
            link.bind("<Button-1>", lambda e, p=profesor: self._ir_a_docente(p))

            row2 = ttk.Frame(card)
            row2.pack(fill="x")
            ttk.Label(row2, text=f"Ciclo {curso_ciclo}, Sec. {seccion}  ").pack(side="left")
            link2 = ttk.Label(
                row2, text="[Ver curso]", font=("Segoe UI", 9, "underline"),
                foreground="#2563EB", cursor="hand2",
            )
            link2.pack(side="left")
            link2.bind("<Button-1>", lambda e, cid=curso_id: self._ir_a_curso(cid))

            c.execute(
                "SELECT unidad, actitudinal, procedimental, examen, promedio FROM unidades WHERE nota_id = ? ORDER BY unidad",
                (nota_id,),
            )
            units = c.fetchall()

            cols = ("unidad", "actitudinal", "procedimental", "examen", "promedio")
            tree = ttk.Treeview(card, columns=cols, show="headings", height=len(units))
            tree.heading("unidad", text="Unidad")
            tree.heading("actitudinal", text="Actitudinal (10%)")
            tree.heading("procedimental", text="Procedimental (30%)")
            tree.heading("examen", text="Examen (50%)")
            tree.heading("promedio", text="Promedio")
            tree.column("unidad", width=80, anchor="center")
            tree.column("actitudinal", width=120, anchor="center")
            tree.column("procedimental", width=120, anchor="center")
            tree.column("examen", width=120, anchor="center")
            tree.column("promedio", width=100, anchor="center")

            for u, act, proc, exam, prom in units:
                tags = ("rojo",) if prom < 12 else ("verde",) if prom > 16 else ()
                tree.insert("", "end",
                    values=(f"Unidad {u}", f"{act:.1f}", f"{proc:.1f}", f"{exam:.1f}", f"{prom:.1f}"),
                    tags=tags)

            tree.tag_configure("rojo", background="#ffcccc")
            tree.tag_configure("verde", background="#ccffcc")
            tree.pack(fill="x", pady=(5, 0))

        conn.close()

    def _ir_a_curso(self, curso_id):
        self.modo = "curso"
        self._actualizar_modo()
        self._mostrar_curso(curso_id)
        for i, (t, v) in enumerate(self._current_data):
            if t == "curso" and v == curso_id:
                self.result_listbox.selection_clear(0, "end")
                self.result_listbox.selection_set(i)
                self.result_listbox.see(i)
                break

    def _ir_a_docente(self, profesor):
        self.modo = "docente"
        self._actualizar_modo()
        self._mostrar_docente(profesor)
        for i, (t, v) in enumerate(self._current_data):
            if t == "docente" and v == profesor:
                self.result_listbox.selection_clear(0, "end")
                self.result_listbox.selection_set(i)
                self.result_listbox.see(i)
                break

    def _ir_a_alumno(self, estudiante_id):
        self.modo = "alumno"
        self.search_entry.delete(0, "end")
        self._actualizar_modo()
        self._mostrar_alumno(estudiante_id)
        for i, (t, v) in enumerate(self._current_data):
            if t == "alumno" and v == estudiante_id:
                self.result_listbox.selection_clear(0, "end")
                self.result_listbox.selection_set(i)
                self.result_listbox.see(i)
                break

    def _seleccionar_profesor(self, profesor):
        self.search_entry.delete(0, "end")
        self.search_entry.insert(0, profesor)
        self._filtrar_resultados()
        self._mostrar_docente(profesor)
        for i, (t, v) in enumerate(self._current_data):
            if t == "docente" and v == profesor:
                self.result_listbox.selection_clear(0, "end")
                self.result_listbox.selection_set(i)
                self.result_listbox.see(i)
                break

    def _seleccionar_alumno(self, estudiante_id):
        self.search_entry.delete(0, "end")
        self._filtrar_resultados()
        self._mostrar_alumno(estudiante_id)
        for i, (t, v) in enumerate(self._current_data):
            if t == "alumno" and v == estudiante_id:
                self.search_entry.insert(0, self.result_listbox.get(i))
                self.result_listbox.selection_clear(0, "end")
                self.result_listbox.selection_set(i)
                self.result_listbox.see(i)
                break


if __name__ == "__main__":
    init_db()
    app = Login()
    app.mainloop()
