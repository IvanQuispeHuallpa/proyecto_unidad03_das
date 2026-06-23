import json, sqlite3, os, urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "sistema.db")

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
    conn.commit()
    conn.close()

def _seed_data(c):
    import hashlib, random
    CURSOS_POR_CICLO = {
        1: [("Matemática Básica", ["Juan Pérez"]), ("Comunicación I", ["María López"]), ("Introducción a la Programación", ["Carlos Ruiz", "Pedro Gómez"]), ("Metodología del Estudio", ["Ana Torres"]), ("Fundamentos de Ingeniería", ["Pedro Gómez"]), ("Inglés I", ["Laura Méndez"])],
        2: [("Matemática I", ["Juan Pérez", "Luis Vega"]), ("Comunicación II", ["María López"]), ("Programación I", ["Carlos Ruiz", "Diego Silva"]), ("Física General", ["Luis Vega"]), ("Estadística Descriptiva", ["Diego Silva"]), ("Inglés II", ["Laura Méndez"])],
        3: [("Matemática II", ["Juan Pérez", "Luis Vega"]), ("Base de Datos I", ["Ana Torres", "Pedro Gómez"]), ("Programación II", ["Carlos Ruiz"]), ("Estructuras de Datos", ["Pedro Gómez"]), ("Física Aplicada", ["Luis Vega"]), ("Inglés III", ["Laura Méndez"])],
        4: [("Base de Datos II", ["Ana Torres", "Carlos Ruiz"]), ("Programación III", ["Carlos Ruiz"]), ("Sistemas Operativos", ["Diego Silva", "Luis Vega"]), ("Redes I", ["Luis Vega"]), ("Investigación Operativa", ["Rosa Medina"]), ("Inglés IV", ["Laura Méndez"])],
        5: [("Ingeniería de Software I", ["Rosa Medina", "Pedro Gómez"]), ("Programación Web", ["Carlos Ruiz", "Mario López"]), ("Redes II", ["Luis Vega"]), ("Arquitectura de Computadoras", ["Mario López"]), ("Estadística Inferencial", ["Diego Silva"]), ("Inglés V", ["Laura Méndez"])],
        6: [("Ingeniería de Software II", ["Rosa Medina"]), ("Desarrollo Móvil", ["Carlos Ruiz", "Mario López"]), ("Inteligencia de Negocios", ["Ana Torres"]), ("Seguridad Informática", ["Diego Silva"]), ("Gestión de TI", ["Rosa Medina", "Ana Torres"]), ("Ética Profesional", ["Laura Méndez"])],
        7: [("Inteligencia Artificial", ["Sofía Rivas", "Mario López"]), ("Desarrollo Cloud", ["Mario López"]), ("Auditoría de Sistemas", ["Ana Torres"]), ("Calidad de Software", ["Pedro Gómez"]), ("Formulación de Proyectos", ["Rosa Medina"]), ("Inglés VI", ["Laura Méndez"])],
        8: [("Compiladores", ["Mario López"]), ("Big Data", ["Sofía Rivas"]), ("Machine Learning", ["Sofía Rivas", "Diego Silva"]), ("Desarrollo DevOps", ["Pedro Gómez"]), ("Gestión de Proyectos TI", ["Rosa Medina", "Pedro Gómez"]), ("Legislación Informática", ["Laura Méndez"])],
        9: [("Taller de Proyectos I", ["Pedro Gómez", "Rosa Medina"]), ("Robótica", ["Mario López"]), ("Ciberseguridad Avanzada", ["Diego Silva"]), ("Sistemas Distribuidos", ["Luis Vega"]), ("Visión por Computadora", ["Sofía Rivas"]), ("Desarrollo Ágil", ["Carlos Ruiz"])],
        10: [("Taller de Proyectos II", ["Pedro Gómez"]), ("Blockchain", ["Sofía Rivas", "Mario López"]), ("Computación Cuántica", ["Mario López"]), ("Proyecto de Tesis", ["Ana Torres", "Rosa Medina"]), ("Dirección de TI", ["Rosa Medina"]), ("Prácticas Preprofesionales", ["Laura Méndez"])],
    }
    nombres = ["Ana", "Carlos", "María", "José", "Lucía", "Pedro", "Rosa", "Diego", "Sofía", "Miguel", "Carmen", "Andrés", "Valeria", "Fernando", "Gabriela", "Hugo", "Isabel", "Javier", "Karla", "Luis", "Mónica", "Nicolás", "Patricia", "Roberto", "Silvia", "Daniela", "Esteban", "Fabiola", "Gustavo", "Helena", "Marco", "Paola", "Renato", "Jimena", "Eduardo", "Natalia", "Sergio", "Camila", "Ricardo", "Andrea", "Alejandro", "Valentina", "Mauricio", "Cristóbal", "Fernanda", "Benjamín", "Antonia", "Sebastián", "Isidora", "Mateo", "Emilia", "Joaquín", "Agustina", "Tomás", "Josefina", "Nicolás", "Sofía", "Ximena", "Álvaro", "Luciana", "Gabriel", "Renata", "Adrián", "Mariana", "Fabián", "Raúl", "Pamela", "Óscar", "Katherine", "Alonso", "Briana", "Iván", "Tania", "Paolo", "Ángela", "Saúl", "Melissa", "Héctor", "Paloma", "Óliver", "Kiara", "Rafael", "Valeria", "César", "Ariana", "Luis", "Fabiola", "Pedro", "Maricielo", "Hans", "Grecia", "Jesús", "Angie", "Piero", "Jazmín"]
    apellidos = ["López", "Mendoza", "García", "Torres", "Fernández", "Sánchez", "Martínez", "Ramírez", "Castillo", "Ruiz", "Vega", "Ortiz", "Díaz", "Herrera", "Campos", "Ríos", "Mora", "Paredes", "Aguilar", "Delgado", "Bravo", "Flores", "Silva", "Peña", "Rivas", "Soto", "León", "Cruz", "Quispe", "Huamán", "Chávez", "Castillo", "Ramos", "Lozano", "Salazar", "Ormeño", "Mendoza", "Ponce", "Molina", "Bravo", "Delgado", "Rojas", "Rivera", "Vargas", "Cáceres", "Tapia", "Medina", "Farfán", "Montoya", "Pacheco", "Huerta", "Zevallos", "Valladares", "Salas", "Cisneros", "Ventura", "Pizarro", "Córdova", "Aponte", "Cárdenas", "Alvarado", "Cornejo", "Gutiérrez", "Pineda", "Valdivia", "Nieto", "Benavides", "Pachas", "Saldaña", "Cuba", "Santillán", "Escobar", "Marticorena", "Ordóñez", "Villanueva", "Neyra", "Quiroz", "Montenegro", "Olórtegui", "Pajuelo"]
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
                c.execute("INSERT INTO secciones (curso_id, seccion, profesor) VALUES (?, ?, ?)", (curso_id, sec, prof))
                secs.append((c.lastrowid, sec))
            curso_a_secciones[curso_id] = secs
    random.seed(42)
    for i, s in enumerate(estudiantes_list):
        codigo = f"E{1000 + i + 1}"
        ciclo = (i // 10) + 1
        c.execute("INSERT INTO estudiantes (nombre, codigo, ciclo) VALUES (?, ?, ?)", (s, codigo, ciclo))
        est_id = c.lastrowid
        for cur_id in ciclo_ids[ciclo]:
            sec_id, _ = random.choice(curso_a_secciones[cur_id])
            c.execute("INSERT INTO notas (estudiante_id, seccion_id) VALUES (?, ?)", (est_id, sec_id))
            nota_id = c.lastrowid
            for unidad in range(1, 4):
                act = round(random.uniform(5.0, 20.0), 1)
                proc = round(random.uniform(5.0, 20.0), 1)
                exam = round(random.uniform(5.0, 20.0), 1)
                prom = round(act * 0.10 + proc * 0.30 + exam * 0.50, 1)
                c.execute("INSERT INTO unidades (nota_id, unidad, actitudinal, procedimental, examen, promedio) VALUES (?, ?, ?, ?, ?, ?)", (nota_id, unidad, act, proc, exam, prom))

STATIC_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css",
    ".js": "application/javascript",
    ".svg": "image/svg+xml",
}

class Handler(BaseHTTPRequestHandler):
    def _json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode())

    def _conn(self):
        return sqlite3.connect(DB_PATH)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)
        unidad = int(qs.get("unidad", [1])[0])

        if path == "/api/cursos":
            conn = self._conn()
            c = conn.cursor()
            c.execute("SELECT id, nombre, ciclo FROM cursos ORDER BY ciclo, nombre")
            self._json([{"id": r[0], "nombre": r[1], "ciclo": r[2]} for r in c.fetchall()])
            conn.close()
        elif path.startswith("/api/curso/"):
            cid = int(path.split("/")[-1])
            conn = self._conn()
            c = conn.cursor()
            c.execute("SELECT nombre, ciclo FROM cursos WHERE id=?", (cid,))
            row = c.fetchone()
            if not row: self._json({"error": "not found"}, 404); conn.close(); return
            c.execute("SELECT seccion, profesor FROM secciones WHERE curso_id=? ORDER BY seccion", (cid,))
            secciones = [{"seccion": r[0], "profesor": r[1]} for r in c.fetchall()]
            c.execute("SELECT e.id, e.nombre, e.codigo, u.promedio FROM notas n JOIN estudiantes e ON e.id=n.estudiante_id JOIN secciones s ON s.id=n.seccion_id LEFT JOIN unidades u ON u.nota_id=n.id AND u.unidad=? WHERE s.curso_id=? ORDER BY e.nombre", (unidad, cid))
            estudiantes = [{"id": r[0], "nombre": r[1], "codigo": r[2], "promedio": r[3]} for r in c.fetchall()]
            conn.close()
            self._json({"nombre": row[0], "ciclo": row[1], "secciones": secciones, "estudiantes": estudiantes})
        elif path == "/api/docentes":
            conn = self._conn()
            c = conn.cursor()
            c.execute("SELECT DISTINCT profesor FROM secciones ORDER BY profesor")
            self._json([r[0] for r in c.fetchall()])
            conn.close()
        elif path.startswith("/api/docente/"):
            prof = urllib.parse.unquote(path.split("/")[-1])
            conn = self._conn()
            c = conn.cursor()
            c.execute("SELECT cu.id, cu.nombre, cu.ciclo, s.seccion FROM secciones s JOIN cursos cu ON cu.id=s.curso_id WHERE s.profesor=? ORDER BY cu.ciclo, cu.nombre", (prof,))
            cursos = [{"id": r[0], "nombre": r[1], "ciclo": r[2], "seccion": r[3]} for r in c.fetchall()]
            c.execute("SELECT cu.nombre, e.nombre, e.codigo, e.id FROM notas n JOIN estudiantes e ON e.id=n.estudiante_id JOIN secciones s ON s.id=n.seccion_id JOIN cursos cu ON cu.id=s.curso_id WHERE s.profesor=? ORDER BY cu.nombre, e.nombre", (prof,))
            estudiantes = [{"curso": r[0], "nombre": r[1], "codigo": r[2], "id": r[3]} for r in c.fetchall()]
            conn.close()
            total = len(set((e["nombre"], e["codigo"]) for e in estudiantes))
            self._json({"profesor": prof, "cursos": cursos, "estudiantes": estudiantes, "total_alumnos": total})
        elif path == "/api/alumnos":
            conn = self._conn()
            c = conn.cursor()
            c.execute("SELECT e.id, e.nombre, e.codigo, e.ciclo, MIN(u.promedio) FROM estudiantes e JOIN notas n ON n.estudiante_id=e.id JOIN unidades u ON u.nota_id=n.id WHERE u.unidad=? GROUP BY e.id ORDER BY MIN(u.promedio) ASC", (unidad,))
            self._json([{"id": r[0], "nombre": r[1], "codigo": r[2], "ciclo": r[3], "min_prom": r[4]} for r in c.fetchall()])
            conn.close()
        elif path.startswith("/api/alumno/"):
            aid = int(path.split("/")[-1])
            conn = self._conn()
            c = conn.cursor()
            c.execute("SELECT id, nombre, codigo, ciclo FROM estudiantes WHERE id=?", (aid,))
            row = c.fetchone()
            if not row: self._json({"error": "not found"}, 404); conn.close(); return
            c.execute("SELECT cu.nombre, cu.ciclo, s.seccion, s.profesor, n.id, cu.id FROM notas n JOIN secciones s ON s.id=n.seccion_id JOIN cursos cu ON cu.id=s.curso_id WHERE n.estudiante_id=? ORDER BY cu.ciclo, cu.nombre", (aid,))
            rows = c.fetchall()
            cursos = []
            for r in rows:
                c.execute("SELECT unidad, actitudinal, procedimental, examen, promedio FROM unidades WHERE nota_id=? ORDER BY unidad", (r[4],))
                unidades = [{"unidad": u[0], "actitudinal": u[1], "procedimental": u[2], "examen": u[3], "promedio": u[4]} for u in c.fetchall()]
                cursos.append({"nombre": r[0], "ciclo": r[1], "seccion": r[2], "profesor": r[3], "curso_id": r[5], "unidades": unidades})
            conn.close()
            self._json({"id": row[0], "nombre": row[1], "codigo": row[2], "ciclo": row[3], "cursos": cursos})
        else:
            filepath = os.path.join(os.path.dirname(__file__), path.lstrip("/") or "index.html")
            if os.path.isfile(filepath):
                ext = os.path.splitext(filepath)[1]
                ctype = STATIC_TYPES.get(ext, "application/octet-stream")
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.end_headers()
                with open(filepath, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.end_headers()

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    init_db()
    port = 8000
    srv = HTTPServer(("0.0.0.0", port), Handler)
    print(f"http://localhost:{port}")
    srv.serve_forever()
