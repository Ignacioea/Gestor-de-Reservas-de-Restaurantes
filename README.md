# Gestor-de-Reservas-de-Restaurantes

Sistema web backend desarrollado en **Django** y **Django REST Framework** para la gestión centralizada de reservas, mesas, sectores, bloqueos y control de acceso basado en roles y permisos.

---

## Instalación y Configuración Local

1. **Clonar el repositorio y entrar al directorio:**
   ```bash
   git clone https://github.com/Ignacioea/Gestor-de-Reservas-de-Restaurantes.git
   cd Gestor-de-Reservas-de-Restaurantes
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv env
   # En Windows (PowerShell):
   .\env\Scripts\Activate.ps1
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno:**
   Copiar la plantilla `.env.example` a un nuevo archivo `.env` en la raíz del proyecto y completar las credenciales locales de MySQL y la `SECRET_KEY`:
   ```bash
   cp .env.example .env
   ```

5. **Ejecutar migraciones y levantar el servidor:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

---

## Seguridad, Autenticación y Autorización (Evaluación 4)

* **Gestión de Sesiones y Autenticación:** Implementación de inicio y cierre de sesión nativos de Django (`LoginView` y `LogoutView`) con control de expiración de sesión (`SESSION_COOKIE_AGE` y `SESSION_EXPIRE_AT_BROWSER_CLOSE`).
* **Protección de Vistas (`Mixins`):** Todas las vistas CRUD web (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`) están protegidas mediante `LoginRequiredMixin` y `PermissionRequiredMixin`, validando los permisos específicos (`view`, `add`, `change`, `delete`) de cada entidad.
* **Grupos y Perfiles de Acceso:** Administración de roles mediante grupos de Django (`Administrador`, `Supervisor`, `Recepcionista`, `Consulta`) con asignación granular de permisos CRUD desde `/admin/`.
* **Desacoplamiento de Credenciales:** Tanto la `SECRET_KEY` como las credenciales de conexión a MySQL se gestionan exclusivamente mediante variables de entorno (`.env`), excluidas del control de versiones mediante `.gitignore`.

---

## Rutas Principales y Documentación de API

* **Panel de Administración:** `http://127.0.0.1:8000/admin/`
* **Inicio de Sesión:** `http://127.0.0.1:8000/login/`
* **Documentación Interactiva (Swagger UI):** `http://127.0.0.1:8000/swagger/`
* **Documentación Técnica (ReDoc):** `http://127.0.0.1:8000/redoc/`
* **Endpoints API REST:** `http://127.0.0.1:8000/reservations/api/`

---

## Decisiones de Arquitectura y Justificación Técnica (Vistas CRUD)

De acuerdo con el modelo de datos implementado, todas las entidades principales del negocio (`Rol`, `Usuario`, `Restaurante`, `Sector`, `Mesa`, `Bloqueo` y `Reserva`) cuentan con sus respectivas vistas genéricas basadas en clases (`ListView`, `DetailView`, `CreateView`, `UpdateView` y `DeleteView`) completamente funcionales.

Por razones de diseño de base de datos, integridad referencial y lógica de negocio, se han omitido las vistas CRUD independientes para las siguientes dos entidades:

### 1. `CambioReserva` (Historial de Estados)
- **Rol en el modelo:** Tabla de trazabilidad encargada de registrar cada transición de estado de una reserva (`estado_anterior`, `estado_actual`, `fecha_cambio`, `motivo_cambio` y `usuario`).
- **Justificación técnica de omisión:** Al tratarse de un registro de auditoría del sistema, **no debe ser creado, editado ni eliminado manualmente** por los usuarios a través de formularios independientes, ya que esto comprometería la integridad histórica y la confiabilidad de los datos.

### 2. `ReservaMesa` (Tabla Intermedia)
- **Rol en el modelo:** Tabla puente que resuelve la relación Muchos a Muchos (`M:N`) entre `Reserva` y `Mesa` (con restricción de unicidad `UniqueConstraint`), permitiendo asignar una o múltiples mesas físicas a una misma reserva.
- **Justificación técnica de omisión:** Esta entidad no representa un recurso de negocio autónomo, sino una asociación dependiente del ciclo de vida de una reserva. Exponer un CRUD separado fragmentaría la experiencia de usuario y permitiría crear asignaciones huérfanas o inconsistentes fuera del flujo de validación de una reserva.