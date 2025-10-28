# 🚗 API de Ejemplo con FastAPI

Este proyecto es una **API simple desarrollada con FastAPI**, pensada para demostrar el uso básico de rutas, parámetros y configuración de CORS sin necesidad de usar modelos de Pydantic.  

---

## 📘 Descripción General

La aplicación expone varios endpoints que permiten:
- Enviar mensajes de bienvenida.
- Consultar información de un ítem.
- Ver configuraciones del servidor.
- Recibir un saludo personalizado.  

Está diseñada para servir como una base ligera para proyectos más grandes o pruebas con FastAPI.

---

## ⚙️ Tecnologías Utilizadas

- **Python 3.10+**
- **FastAPI** – Framework moderno y rápido para construir APIs.
- **Uvicorn** – Servidor ASGI para ejecutar la aplicación.
- **Starlette** – Base subyacente de FastAPI para la gestión de peticiones.
- **CORS Middleware** – Permite peticiones desde cualquier origen.

---

## 🧩 Instalación y Ejecución

Sigue estos pasos para ejecutar la API en tu entorno local:

### 1. Clona el repositorio
```bash
git clone https://github.com/tu_usuario/tu_repositorio.git
cd tu_repositorio
```

### 2. Crea un entorno virtual
```bash
python -m venv venv
```

### 3. Activa el entorno virtual
- En Windows:
  ```bash
  venv\Scripts\activate
  ```
- En Linux/Mac:
  ```bash
  source venv/bin/activate
  ```

### 4. Instala las dependencias
```bash
pip install -r requirements.txt
```

### 5. Ejecuta la aplicación
```bash
uvicorn main:app --reload
```

La aplicación estará disponible en:
👉 **http://127.0.0.1:8000**

---

## 🔍 Endpoints Disponibles

| Método | Ruta | Descripción | Ejemplo |
|--------|------|-------------|----------|
| **GET** | `/` | Mensaje de bienvenida. | `/` |
| **GET** | `/item/{item_id}` | Devuelve datos del ítem con parámetros opcionales. | `/item/1?q=test&activo=true` |
| **GET** | `/config` | Muestra la configuración del modo y versión. | `/config?modo=debug&version=1.2` |
| **GET** | `/saludo/{nombre}` | Devuelve un saludo personalizado. | `/saludo/Carlos` |

---

## 🧠 Ejemplo de Respuesta

**Solicitud:**  
`GET /saludo/Carlos`

**Respuesta:**
```json
{
  "saludo": "¡Hola, Carlos!"
}
```

---

## 🔐 CORS

El middleware CORS está configurado para aceptar solicitudes desde **cualquier origen**, lo que facilita el desarrollo de frontends conectados a esta API sin restricciones.

---

## 🧾 Dependencias Principales

Estas son las librerías más importantes usadas en el proyecto:

```
fastapi==0.120.1
uvicorn==0.38.0
starlette==0.48.0
pydantic==2.12.3
```

Para ver la lista completa, consulta el archivo [`requirements.txt`](./requirements.txt).

---

## 👨‍💻 Autor

**Carlos**  
Desarrollador backend en aprendizaje, enfocado en proyectos ligeros y prácticos con Python y FastAPI.

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia **MIT**.  
Siéntete libre de modificarlo y adaptarlo para tus propios fines.
