# Guía de instalación y ejecución — Empleos Python + SQLite

## 1. Preparación
Descarga e instala Python 3.10 o superior. En Windows selecciona la opción **Add Python to PATH** durante la instalación.

## 2. Descomprimir
Extrae `Empleos_Python_SQLite.zip` en una ruta sencilla, por ejemplo `C:\Proyectos\Empleos_Python_SQLite`.

## 3. Ejecutar
Haz doble clic en `run.bat`. El script crea el entorno virtual, instala Flask y arranca el servidor local. La primera instalación requiere Internet.

## 4. Abrir la aplicación
Visita `http://127.0.0.1:5000` desde Chrome, Edge o Firefox.

## 5. Usuarios de prueba
- Administrador: `admin@empleos.demo` / `Admin123*`
- Candidato: `candidata@empleos.demo` / `Demo123*`
- Empresa: `empresa@empleos.demo` / `Demo123*`

## 6. Detener y conservar datos
Presiona `CTRL+C` en la terminal. Los datos quedan guardados en `data/empleos.db` y permanecen después de cerrar el programa.

## 7. Reiniciar demostración
Detén el servidor y elimina `data/empleos.db`. La base se reconstruye con usuarios y vacantes de ejemplo al iniciar de nuevo. Esta acción elimina también los registros creados durante la demostración.


### Corrección SQLite (postulaciones)
Esta versión cierra cada conexión SQLite al terminar su bloque de trabajo y configura un tiempo de espera ante bloqueos temporales. Si tenías la versión anterior abierta, cierra todas las ventanas de la aplicación y vuelve a ejecutar `run.bat`.
