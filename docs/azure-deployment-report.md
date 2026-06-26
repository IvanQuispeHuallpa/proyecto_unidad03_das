# Informe de Despliegue — Azure App Service

## Proyecto: Sistema de Tutoría UPT (SISTA) — Java Spring Boot

---

## 1. Resumen del proyecto

| Aspecto | Valor |
|---------|-------|
| Tipo | Spring Boot 3.4 + Java 17 (JAR ejecutable) |
| Framework | Spring MVC, Spring Data JPA, Hibernate |
| Frontend | HTML/CSS/JS plano (SPA) en `static/index.html` |
| Base de datos | H2 (dev) / PostgreSQL (Azure) |
| Dependencias | `spring-boot-starter-web`, `spring-boot-starter-data-jpa`, `h2`, `postgresql` |
| Puerto | 8080 (configurable via `PORT` env var) |
| Java | 17+ |
| Build | Maven 3.9+ via `mvnw.cmd` |
| Tamaño JAR | ~18 MB (fat JAR con todo incluido) |

---

## 2. Servicio Azure recomendado

**Azure App Service (Linux)** — Runtime **Java 17**

| Recurso | Nombre sugerido | Costo aprox |
|---------|----------------|-------------|
| Resource Group | `sista-tutoria-rg` | Gratis |
| App Service Plan | `sista-tutoria-plan` | ~$13–$55/mes |
| Web App | `sista-tutoria-app` | Incluido en el plan |
| Azure Database for PostgreSQL | `sista-tutoria-postgres` | ~$15–$30/mes |

**BD externa requerida** — H2 es solo para desarrollo. Producción en Azure requiere PostgreSQL Flexible Server.

---

## 3. Arquitectura del despliegue

```
Usuario → HTTPS (443) → Azure App Service (Linux, Java 17)
                              │
                              ├── sista-1.0.0.jar ← Spring Boot
                              │       ├── REST API (api/)
                              │       └── Static SPA (index.html)
                              │
                              └── Azure Database for PostgreSQL
                                      └── base sista (6 tablas)
```

Una aplicación de escritorio puede consumir la API REST desde `https://sista-tutoria-app.azurewebsites.net/api/`
gracias a la configuración CORS abierta (`allowedOrigins: "*"`) en `WebConfig.java`.

---

## 4. Estructura del proyecto Java

```
src/main/java/com/upt/sista/
├── SistaApplication.java          # Entry point
├── config/
│   └── WebConfig.java             # CORS (*) para app desktop
├── model/                         # JPA entities
│   ├── Curso.java
│   ├── Estudiante.java
│   ├── Seccion.java
│   ├── Nota.java
│   ├── Unidad.java
│   └── Usuario.java
├── repository/                    # Spring Data repos
├── service/
│   └── DataSeeder.java            # Seed data (100 est, 60 cur, 11 prof)
└── controller/                    # REST controllers
    ├── CursoController.java
    ├── DocenteController.java
    └── AlumnoController.java
```

---

## 5. API Endpoints (idénticos a la versión Python)

| Endpoint | Params | Respuesta |
|----------|--------|-----------|
| `GET /api/cursos` | — | 60 cursos `[{id, nombre, ciclo}]` |
| `GET /api/curso/{id}` | `?unidad=1` | Curso + secciones + estudiantes con promedio |
| `GET /api/docentes` | — | 11 docentes `["Juan Pérez", ...]` |
| `GET /api/docente/{name}` | `?unidad=1` | Docente + cursos + estudiantes |
| `GET /api/alumnos` | `?unidad=1` | 100 alumnos ordenados por promedio ascendente |
| `GET /api/alumno/{id}` | `?unidad=1` | Alumno + cursos + desglose de notas por unidad |

CORS: `Access-Control-Allow-Origin: *` en todos los endpoints `/api/**`.

---

## 6. Base de datos

### 6 tablas (mismo esquema que la versión Python)

| Tabla | Columnas |
|-------|----------|
| `usuarios` | id, email, password, nombre, created_at |
| `estudiantes` | id, nombre, codigo, ciclo |
| `cursos` | id, nombre, ciclo |
| `secciones` | id, curso_id, seccion, profesor |
| `notas` | id, estudiante_id, seccion_id |
| `unidades` | id, nota_id, unidad, actitudinal, procedimental, examen, promedio |

### Seed data (determinista, seed=42)
- 100 estudiantes
- 60 cursos (6 por ciclo × 10 ciclos)
- 11 profesores
- 3 unidades por curso por estudiante con notas aleatorias
- 1 usuario: `navi@virtual.upt.pe` / `123`

---

## 7. Cambios necesarios vs versión Python

| Antes (Python) | Ahora (Java) |
|----------------|--------------|
| `server.py` (http.server) | `SistaApplication.java` (Spring Boot) |
| SQLite (`sistema.db`) | H2 (dev) / PostgreSQL (Azure) |
| Puerto 8000 hardcodeado | Puerto configurable via `PORT` env |
| Sin CORS | CORS abierto en `/api/**` |
| `src/web/index.html` | `src/main/resources/static/index.html` |
| Sin build | Maven `mvnw.cmd clean package` |

---

## 8. Paso a paso del despliegue

### Requisitos previos

```powershell
# Verificar Azure CLI
az version
az login
```

### 8.1 Build local

```powershell
# Desde raíz del proyecto
.\mvnw.cmd clean package -DskipTests
# → genera target/sista-1.0.0.jar
```

### 8.2 Crear recursos Azure

```powershell
$rg="sista-tutoria-rg"
$app="sista-tutoria-app"
$loc="eastus"

# Resource Group
az group create --name $rg --location $loc

# App Service Plan (Linux, B2 para producción)
az appservice plan create --name "$app-plan" --resource-group $rg `
  --sku B2 --is-linux

# Web App con Java 17
az webapp create --resource-group $rg --plan "$app-plan" --name $app `
  --runtime "JAVA:17-java17"

# HTTPS obligatorio
az webapp update --resource-group $rg --name $app --https-only true
```

### 8.3 Crear base de datos PostgreSQL

```powershell
# Servidor PostgreSQL Flexible
$dbServer="$app-postgres"
$dbAdmin="sistaadmin"
$dbPassword="<generar-contraseña-segura>"

az postgres flexible-server create --resource-group $rg `
  --name $dbServer --location $loc `
  --admin-user $dbAdmin --admin-password $dbPassword `
  --sku-name Standard_B1ms --tier Burstable --public-access 0.0.0.0

# Base de datos
az postgres flexible-server db create --resource-group $rg `
  --server-name $dbServer --database-name "sista"

# Obtener URL de conexión
# jdbc:postgresql://<servidor>.postgres.database.azure.com:5432/sista?sslmode=require
```

### 8.4 Configurar App Settings

```powershell
az webapp config appsettings set --resource-group $rg --name $app --settings `
  SPRING_PROFILES_ACTIVE=azure `
  DATABASE_URL="jdbc:postgresql://$dbServer.postgres.database.azure.com:5432/sista?sslmode=require" `
  DB_USER="$dbAdmin" `
  DB_PASSWORD="<password>" `
  PORT="8080"
```

### 8.5 Deploy

```powershell
# Opción recomendada: az webapp deploy
az webapp deploy --resource-group $rg --name $app `
  --src-path "target/sista-1.0.0.jar" --type jar

# Opción alternativa: ZIP deploy
# Compress-Archive -Path "target/sista-1.0.0.jar" -DestinationPath "$env:TEMP\deploy.zip" -Force
# az webapp deploy --resource-group $rg --name $app --src-path "$env:TEMP\deploy.zip" --type zip
```

### 8.6 Verificar

```powershell
az webapp restart --resource-group $rg --name $app
Start-Sleep 30
Invoke-WebRequest -Uri "https://$app.azurewebsites.net/api/cursos" -UseBasicParsing
```

---

## 9. Post-deployment checklist

```
[ ] App responde HTTP 200 en https://sista-tutoria-app.azurewebsites.net
[ ] GET /api/cursos → 60 cursos
[ ] GET /api/docentes → 11 docentes
[ ] GET /api/alumnos?unidad=1 → 100 alumnos
[ ] GET /api/curso/1?unidad=1 → curso con estudiantes y promedios
[ ] GET /api/docente/Juan%20Pérez?unidad=1 → profesor con cursos
[ ] GET /api/alumno/1?unidad=1 → alumno con desglose de notas
[ ] Frontend SPA carga en la raíz (index.html)
[ ] HTTPS redirige correctamente
[ ] CORS funciona desde app desktop (Access-Control-Allow-Origin: *)
[ ] No hay secretos en los logs
```

---

## 10. Troubleshooting

| Problema | Causa | Solución |
|----------|-------|----------|
| HTTP 502 | App crasheó al iniciar | `az webapp log tail` y buscar `Exception` |
| HTTP 500 | BD no conecta | Verificar `DATABASE_URL`, `DB_USER`, `DB_PASSWORD` en App Settings |
| "Driver not found" | Falta dependencia JDBC | PostgreSQL driver incluido en pom.xml |
| Tablas no creadas | `ddl-auto=update` no funcionó | Verificar permisos de BD |
| Seed data no aparece | Usuario ya existía | Borrar BD y reiniciar, o borrar `data/` en dev |

---

## 11. Costos estimados (USD/mes)

| Recurso | B1 (dev) | B2 (prod) |
|---------|----------|-----------|
| App Service | ~$13 | ~$55 |
| PostgreSQL Flexible (B1ms) | ~$15 | ~$30 |
| Storage (logs, etc) | ~$1 | ~$1 |
| **Total** | **~$29/mes** | **~$86/mes** |

---

## 12. Comando único (todo en uno)

```powershell
# Requiere: az login, .\mvnw.cmd clean package -DskipTests
$rg="sista-tutoria-rg"; $app="sista-tutoria-app"; $loc="eastus"
$pw="S1st4P@ss!" # CAMBIAR
az group create -n $rg -l $loc
az appservice plan create -n "$app-plan" -g $rg --sku B2 --is-linux
az webapp create -g $rg -p "$app-plan" -n $app --runtime "JAVA:17-java17"
az webapp update -g $rg -n $app --https-only true
az postgres flexible-server create -g $rg -n "$app-postgres" -l $loc --admin-user sistaadmin --admin-password $pw --sku-name Standard_B1ms --tier Burstable --public-access 0.0.0.0
az postgres flexible-server db create -g $rg --server-name "$app-postgres" --database-name "sista"
az webapp config appsettings set -g $rg -n $app --settings SPRING_PROFILES_ACTIVE=azure DATABASE_URL="jdbc:postgresql://$app-postgres.postgres.database.azure.com:5432/sista?sslmode=require" DB_USER="sistaadmin" DB_PASSWORD="$pw"
az webapp deploy -g $rg -n $app --src-path "target/sista-1.0.0.jar" --type jar
az webapp restart -g $rg -n $app
Write-Output "https://$app.azurewebsites.net"
```

---

## 13. Conexión desde aplicación de escritorio

Cualquier aplicación de escritorio puede conectarse al sistema vía HTTP/HTTPS:

```
GET https://sista-tutoria-app.azurewebsites.net/api/cursos
GET https://sista-tutoria-app.azurewebsites.net/api/alumnos?unidad=1
```

CORS está configurado para aceptar peticiones desde cualquier origen
(`allowedOrigins = "*"` en `WebConfig.java`).
