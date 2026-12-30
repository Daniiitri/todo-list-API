# Todo List API

Implementasi ulang project roadmap.sh: https://roadmap.sh/projects/todo-list-api

Stack: FastAPI + SQLAlchemy 2.0 + SQLite + Pydantic + PyJWT + passlib/bcrypt. Package manager: `uv`.

## Jalankan

```powershell
uv run uvicorn app.main:app --reload
```

Dok: http://127.0.0.1:8000/docs

## Spec endpoint

| Method | Path | Auth | Keterangan |
|---|---|---|---|
| GET | `/health` | tidak | health check |
| POST | `/register` | tidak | daftar user, balas token JWT |
| POST | `/login` | tidak | login, balas token JWT |
| POST | `/todos` | ya | buat todo |
| GET | `/todos` | ya | list todo, pagination `?page=&limit=` |
| PUT | `/todos/{id}` | ya | update todo (pemilik saja) |
| DELETE | `/todos/{id}` | ya | hapus todo (pemilik saja), balas 204 |

Aturan:
- Token dikirim di header `Authorization: Bearer <token>`.
- Token hilang/invalid -> `401`.
- Todo bukan milik user -> `403`.
- DELETE sukses -> `204` tanpa body.
- List terpaginate: `{ "data": [...], "page": 1, "limit": 10, "total": 12 }`.

Bonus: filter/sort, unit test, rate limit, refresh token.

## Milestone

- [x] 0. Scaffold + `/health` + koneksi DB + `Base.metadata.create_all`
- [ ] 1. `POST /register` (hash password, email unik, token) — 1.1 users model ✅, 1.2 schemas ✅, 1.3 security ✅, 1.4 auth router ⏳
- [ ] 2. `POST /login` (verify password, token)
- [ ] 3. `get_current_user` dependency + 401
- [ ] 4. `POST /todos` (relasi user -> todo)
- [ ] 5. `GET /todos?page=&limit=`
- [ ] 6. `PUT` + `DELETE` (ownership 403, delete 204)
- [ ] 7. Bonus: filter/sort, pytest, rate limit, refresh token

## Struktur

```
app/
  __init__.py
  main.py          # FastAPI app + /health + include routers
  config.py        # baca .env (fail-fast)
  database.py      # engine, SessionLocal, Base, get_db
  models.py        # User, Todo
  schemas.py       # RegisterIn, LoginIn, TokenOut, TodoCreate/Update/Out/Page
  security.py      # hash, verify, create/decode token
  deps.py          # get_current_user
  routers/
    auth.py
    todos.py
tests/
```
