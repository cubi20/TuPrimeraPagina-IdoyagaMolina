# CyberBlog 🔐

**Entrega Final — Python (Diplomatura) — CoderHouse**
Autor: **Agustín Idoyaga Molina**

Blog de ciberseguridad desarrollado con **Django** (patrón **MVT**) con autenticación
de usuarios, perfiles, CRUD de posts, mensajería interna y comentarios.

---

## 🧩 Stack

- Python 3.10+
- Django 5.x
- django-ckeditor (texto enriquecido)
- Pillow (manejo de imágenes)
- SQLite
- Bootstrap 5 (CDN)

---

## ⚙️ Instalación

```bash
# 1. Clonar el repo
git clone <url-del-repo>
cd cyberblog

# 2. Entorno virtual
python3 -m venv venv
source venv/bin/activate          # Linux/Mac
# venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Migraciones
python manage.py makemigrations
python manage.py migrate

# 5. Superusuario (para acceder al /admin/)
python manage.py createsuperuser

# 6. Levantar el servidor
python manage.py runserver
```

Abrir: **http://127.0.0.1:8000/**

---

## 📂 Estructura

```
cyberblog/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── cyberblog/              # Configuración del proyecto
├── blog/                   # App principal: posts, categorías, comentarios
├── accounts/               # Login, registro, perfil, cambio de password
├── messages_app/           # Mensajería interna entre usuarios
├── templates/              # Templates con herencia (base.html + hijas)
└── media/                  # Imágenes subidas por usuarios (no se versiona)
```

---

## ✅ Cumplimiento de la consigna

| Requisito | Implementación |
|-----------|----------------|
| Patrón MVT | Apps `blog`, `accounts`, `messages_app` con Models / Views / Templates |
| Herencia de templates | `templates/base.html` con `{% block %}` extendido por todas las páginas |
| Navbar en `base.html` | Sí, con links condicionales según `user.is_authenticated` |
| Modelo principal (Post) con 2 CharField + 1 RichText + 1 Image + 1 Date | `titulo`, `subtitulo` (CharField), `contenido` (RichTextField CKEditor), `imagen` (ImageField), `fecha_publicacion` (DateField) |
| ≥ 2 Class-Based Views | `PostListView`, `PostDetailView`, `PostCreateView`, `PostUpdateView`, `PostDeleteView` |
| 1 Mixin en CBV | `AutorRequeridoMixin` (combina con `LoginRequiredMixin` + `UserPassesTestMixin`) — restringe edit/delete al autor |
| 1 decorador en FBV | `@login_required` en `agregar_comentario` |
| Login, logout, registro | App `accounts` (LoginView y LogoutView built-in + registro custom) |
| Registro pide `username`, `email`, `password` | `RegistroForm` extiende `UserCreationForm` |
| Perfil con nombre, apellido, email, avatar, bio, link, fecha de cumpleaños | Modelo `Profile` (OneToOne con `User`) |
| Edición de perfil + cambio de password | `editar_perfil` y `cambiar_password` |
| App de mensajería | `messages_app` con bandeja entrada/enviados/ver mensaje |
| CRUD de páginas (pages) | Rutas en `/pages/...` con `PostCreateView`, `PostUpdateView`, `PostDeleteView` |
| Mensaje "No hay páginas aún" | Sí, en `inicio.html` y `post_list.html` |
| Edit/Delete solo logueado | Mixins + check de autor |
| Buscador con mensaje de "no encontrado" | `buscar_post` |
| `requirements.txt` | Sí |
| `.gitignore` con `pycache`, `db.sqlite3`, `media` | Sí |
| README | Este archivo |

---

## 🧪 Orden recomendado de prueba

1. **Registrarse** en `/accounts/registro/` (crea User + Profile automáticamente).
2. **Ver el perfil** en `/accounts/perfil/` y completar avatar, bio, link, fecha de cumpleaños desde "Editar perfil".
3. **Cambiar la contraseña** desde el perfil.
4. **Crear una categoría** en `/categoria/nueva/` (ej: Pentesting, OSINT).
5. **Crear un post** en `/pages/nuevo/` (subir imagen + escribir contenido con el editor CKEditor).
6. **Ver el listado** de posts en `/pages/` (paginado, 9 por página).
7. **Entrar al detalle** de un post (`/pages/1/`) y **comentar** (solo logueado).
8. **Editar y borrar** un post (solo el autor puede — probar logueándose con otro usuario para verificar).
9. **Buscar** en `/buscar/` por título — probar también con un término que no exista para ver el mensaje.
10. **Mensajería** en `/messages/` — registrar un segundo usuario y mandarse un mensaje.
11. **Admin** en `/admin/` — todos los modelos están registrados.

---

## 🔧 Decisiones técnicas

- **Usuario unificado:** se usa el `User` built-in de Django como autor de los posts, en
  vez de un modelo `Autor` separado. Más prolijo y permite autenticación nativa.
- **`Profile` con OneToOneField:** todo el perfil extendido (avatar, bio, link, cumpleaños)
  queda en un modelo aparte que se crea automáticamente al registrarse.
- **Mixin custom (`AutorRequeridoMixin`):** centraliza la lógica de "solo el autor puede"
  para no repetir en Update y Delete.
- **CKEditor en `contenido`:** permite formato (negrita, listas, links, imágenes inline).
- **Imports absolutos** (`from blog.models import ...`): respetando PEP 8.

---

## 📌 Notas

- Las imágenes de avatar y de posts se guardan en `media/` (excluida del repo por `.gitignore`).
- La base de datos `db.sqlite3` tampoco se versiona (cada quien corre `migrate` localmente).
- Si CKEditor muestra un warning de versión al hacer `migrate`, es esperado y no afecta la funcionalidad.
