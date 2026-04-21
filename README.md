nv# ModernCart - Sistema de Carrito de Compras Elegante

Este es un proyecto completo desarrollado con Flask y Jinja2 que implementa un sistema de carrito de compras con gestión de sesiones y cookies.

## Características
- **Diseño Moderno:** Interfaz profesional, limpia y responsive usando Bootstrap 5.
- **Doble Columna:** Lista de productos a la izquierda y carrito dinámico a la derecha.
- **Gestión de Sesión:** El carrito se almacena en la sesión del servidor.
- **Persistencia con Cookies:** Opción para guardar, recuperar y eliminar el carrito en las cookies del navegador.
- **Feedback Visual:** Animaciones suaves y mensajes de alerta integrados.

## Estructura del Proyecto
- `app.py`: Lógica del servidor y rutas.
- `templates/`: Plantillas HTML (base e index).
- `static/css/style.css`: Estilos personalizados y animaciones.
- `requirements.txt`: Dependencias del proyecto.
- `Procfile`: Configuración para despliegue en la nube.

## Cómo ejecutar localmente

1. **Clonar o descargar el proyecto** en una carpeta.
2. **Crear un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # En Windows
   ```
3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Ejecutar la aplicación:**
   ```bash
   python app.py
   ```
5. Abrir en el navegador: `http://127.0.0.1:5000`

## Cómo subir a GitHub

1. Crear un repositorio nuevo en GitHub.
2. En la carpeta de tu proyecto, ejecuta:
   ```bash
   git init
   git add .
   git commit -m "Primer commit: Carrito de compras elegante"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
   git push -u origin main
   ```

## Cómo desplegar en Render

1. Crea una cuenta en [Render.com](https://render.com/).
2. Haz clic en **"New"** -> **"Web Service"**.
3. Conecta tu repositorio de GitHub.
4. Configura los siguientes campos:
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. ¡Haz clic en **Create Web Service** y listo!
