# API de Marcas

## Descripción
API de Marcas es una API RESTful basada en Django que permite a los usuarios gestionar marcas. Proporciona endpoints para crear, recuperar, actualizar y eliminar información de marcas.

## Tabla de Contenidos
1. Instalación
2. Uso
3. Endpoints de la API
4. Modelos
5. Documentacion

## 1. Instalación
Para configurar el proyecto, sigue estos pasos:
- Clona el repositorio:
  ```bash
  git clone <url-del-repositorio>
  cd <directorio-del-repositorio>
  ```
- Instala los paquetes requeridos:
  ```bash
  pip install -r requirements.txt
  ```
- Ejecuta las migraciones:
  ```bash
  python manage.py migrate
  ```
- Recoge los archivos estáticos:
  ```bash
  python manage.py collectstatic --no-input
  ```

## 2. Uso
Para ejecutar el servidor de desarrollo, usa:
```bash
python manage.py runserver
```
La API estará disponible en `http://127.0.0.1:8000/api/`.

## 3. Endpoints de la API
- **Marcas**
  - `GET /api/apiMarca/marcas/` - Listar todas las marcas
  - `POST /api/apiMarca/marcas/` - Crear una nueva marca
  - `GET /api/apiMarca/marcas/{id}/` - Recuperar una marca específica
  - `PUT /api/apiMarca/marcas/{id}/` - Actualizar una marca específica
  - `DELETE /api/apiMarca/marcas/{id}/` - Eliminar una marca específica
- **Documentación**
  - Accede a la documentación de la API en `/docs/`.

## 4. Modelos
El modelo principal en este proyecto es `Marca`, que incluye:
- `nombre_marca`: Nombre de la marca (CharField)
- `descripcion`: Descripción de la marca (TextField)
- `titular`: Titular de la marca (CharField)
- `estado`: Estado de la marca (BooleanField)

## 5. Documentacion
La api esta documentada en:  `https://backend-signa-4az0.onrender.com/api/docs/`.
