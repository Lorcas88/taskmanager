# Gestor de Tareas Colaborativo

Aplicación web desarrollada con Django para gestionar usuarios y tareas dentro de un equipo de trabajo. El sistema permite registrar usuarios, autenticar sesiones, crear tareas, asignarlas a colaboradores y actualizar su estado según el flujo del proyecto.

## Project Overview

Este proyecto implementa un gestor de tareas con autenticación y control básico por roles:

- `admin`: puede gestionar usuarios y administrar tareas.
- `collaborator`: puede acceder al sistema y trabajar sobre las tareas asignadas.

La aplicación incluye:

- registro e inicio de sesión
- modelo de usuario personalizado
- CRUD de tareas con Django ORM
- asignación de tareas a usuarios
- actualización de estado de tareas
- interfaz basada en Bootstrap

## Tecnologías usadas

- Python 3
- Django
- PostgreSQL
- Bootstrap 5
- HTML
- CSS
- JavaScript

## Estructura general

- `accounts/`: gestión de usuarios, autenticación, roles y vistas relacionadas
- `task/`: modelo de tareas, formularios, vistas y rutas del CRUD
- `templates/`: plantillas base, layouts y componentes reutilizables
- `static/`: archivos estáticos como CSS, JavaScript e imágenes
- `config/`: configuración principal del proyecto Django

## Requisitos previos

Antes de ejecutar el proyecto, asegúrate de tener instalado:

- Python 3
- PostgreSQL
- `pip`
- un entorno virtual de Python

## Cómo recrear el proyecto

### 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd taskmanager
```

### 2. Crear y activar un entorno virtual

En Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear la base de datos en PostgreSQL

Crea una base de datos para el proyecto, por ejemplo:

```sql
CREATE DATABASE taskmanager;
```

### 5. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto usando `.env.example` como referencia.

### 6. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Crear un superusuario

```bash
python manage.py createsuperuser
```

### 8. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

### 9. Abrir la aplicación

Accede en el navegador a:

```text
http://127.0.0.1:8000/
```

## Funcionalidades principales

- registro de usuarios
- autenticación
- creación de usuarios por administrador
- listado de usuarios
- creación de tareas
- edición de tareas
- asignación de tareas
- cambio de estado
- eliminación de tareas
- filtrado de tareas para colaboradores

## Reglas de negocio actuales

- el registro público crea usuarios con rol `collaborator`
- solo los usuarios con rol `admin` pueden gestionar usuarios
- solo los usuarios con rol `admin` pueden crear, editar, asignar y eliminar tareas
- los usuarios `collaborator` ven solo las tareas asignadas a ellos
- el estado de una tarea puede ser:
  - `pending`
  - `in_progress`
  - `finished`

## Diagrama de flujo

![Diagrama de flujo](docs/img/diagram.png)

