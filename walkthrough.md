# Walkthrough y Documentación del Módulo Seguro

## Resumen de la Implementación
El proyecto se ha construido en Django y cumple con absolutamente todos los requisitos de seguridad planteados en la actividad:

1. **Autenticación (Login):** Se configuró una vista de login segura (`/login/`). Las rutas principales usan el decorador `@login_required` por lo que exigen autenticación para acceder.
2. **Roles Distintos e Interfaces Diferentes:** El sistema distingue entre administradores y usuarios normales en el Dashboard.
   * **Administrador:** Puede ver y gestionar **todos** los tickets creados en el sistema.
   * **Usuario Normal:** Únicamente puede ver los tickets que él mismo ha creado.
3. **Validación de Entradas:** Se implementó una validación explícita en [TicketForm](file:///c:/Users/deadp/Desktop/seguridad/Mini-proyecto-integrador/tickets/forms.py#4-19) (archivo [forms.py](file:///c:/Users/deadp/Desktop/seguridad/Mini-proyecto-integrador/tickets/forms.py)) que rechaza la creación si el título del ticket no supera una longitud dada (mínimo 5 caracteres).
4. **Protección CSRF:** Todas las operaciones POST (formularios de login y creación de entradas) están protegidas usando el tag `{% csrf_token %}` para evitar ataques Cross-Site Request Forgery.
5. **Sesiones Seguras:** En [config/settings.py](file:///c:/Users/deadp/Desktop/seguridad/Mini-proyecto-integrador/config/settings.py) se agregaron las siguientes configuraciones de seguridad:
   * `SESSION_COOKIE_SECURE = True`
   * `SESSION_COOKIE_HTTPONLY = True`
   * `SESSION_COOKIE_SAMESITE = 'Strict'`
   * `SESSION_EXPIRE_AT_BROWSER_CLOSE = True`
   * `SESSION_COOKIE_AGE = 1200` (Expiración en 20 minutos)
   * `CSRF_COOKIE_SECURE = True` y `CSRF_COOKIE_HTTPONLY = True`.

> [!WARNING]  
> Dado que configuré **`SESSION_COOKIE_SECURE`** como `True`, el navegador normalmente espera que ingreses al sitio a través de **HTTPS**. Sin embargo, en un entorno local (como `127.0.0.1` o `localhost`), la mayoría de los navegadores modernos igual considerarán segura la cookie para propósitos de prueba de desarrollo.

---

## 🚀 Cómo Ejecutar el Proyecto
Para ver el módulo funcionando:

1. Abre tu terminal en la ruta del proyecto:
   `cd c:\Users\deadp\Desktop\seguridad\Mini-proyecto-integrador`
2. Activa el entorno virtual de Python:
   [.\venv\Scripts\activate](file:///c:/Users/deadp/Desktop/seguridad/Mini-proyecto-integrador/venv/Scripts/activate)
3. Inicia el servidor de prueba:
   `python manage.py runserver`
4. Abre tu navegador y navega a `http://127.0.0.1:8000/`. Serás redirigido a la pantalla de Login automáticamente.

---

## 🔐 Usuarios de Prueba Creados
La base de datos local se generó e inicializó correctamente. Utiliza estas credenciales para probar los distintos roles:

### Administrador
* **Usuario:** `admin`
* **Contraseña:** `adminpass123`
*(Usa este usuario para ver cómo la interfaz muestra los tickets de absolutamente todos los usuarios)*

### Usuario Normal
* **Usuario:** `user`
* **Contraseña:** `userpass123`
*(Usa este usuario y crea un ticket, luego verifica que solo puedes visualizar tus propios tickets y no los del admin u otros usuarios)*
