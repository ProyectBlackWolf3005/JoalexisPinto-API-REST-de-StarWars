# API REST de StarWars con Flask

API REST desarrollada con Flask y SQLAlchemy para gestionar un blog de StarWars, que permite administrar usuarios, personajes, planetas y favoritos mediante endpoints REST.

## Funcionalidades

- Listar todos los personajes.
- Obtener un personaje por ID.
- Listar todos los planetas.
- Obtener un planeta por ID.
- Listar usuarios registrados.
- Consultar favoritos del usuario actual.
- Agregar planetas a favoritos.
- Agregar personajes a favoritos.
- Eliminar planetas de favoritos.
- Eliminar personajes de favoritos.
- Administración de datos mediante Flask Admin.

---

## Cómo ejecutar el proyecto

1. Clona este repositorio:

```bash
git clone https://github.com/ProyectBlackWolf3005/JoalexisPinto-API-REST-de-StarWars.git
```

2. Instalar dependencias:

```bash
pipenv install
```

3. Ejecutar migraciones:

```bash
pipenv run flask --app src/app.py db upgrade
```

4. Iniciar el servidor:

```bash
pipenv run python src/app.py
```

5. Abre en el navegador:

```bash
http://127.0.0.1:3000
```

---

## Endpoints principales

```txt
GET /people
GET /people/<people_id>

GET /planets
GET /planets/<planet_id>

GET /users
GET /users/favorites

POST /favorite/planet/<planet_id>
POST /favorite/people/<people_id>

DELETE /favorite/planet/<planet_id>
DELETE /favorite/people/<people_id>
```

---

**Autor:** Joalexis Pinto