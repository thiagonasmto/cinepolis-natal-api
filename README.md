# 🎬 Cinépolis Natal API

API REST para gerenciamento de filmes, sessões e compra de ingressos de cinema.

## 📌 Visão Geral

A **Cinépolis Natal API** fornece endpoints para:

* Autenticação via JWT
* Cadastro e listagem de filmes
* Criação de sessões
* Gerenciamento de assentos
* Reserva (lock) e compra de ingressos
* Consulta de ingressos do usuário

---

## 🚀 Tecnologias

* Python
* Django
* Django REST Framework
* JWT (autenticação)
* PostgreSQL / SQLite

---

## ⚙️ Setup do Projeto

### 1. Clonar repositório

```bash
git clone git@github.com:seu-usuario/cinepolis-natal-api.git
cd cinepolis-natal-api
```

### 2. Criar ambiente virtual (Poetry)

```bash
poetry install
poetry shell
```

### 3. Configurar banco (SQLite exemplo)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### 4. Rodar migrações

```bash
python manage.py migrate
```

### 5. Criar usuário

```bash
python manage.py createsuperuser
```

### 6. Rodar servidor

```bash
python manage.py runserver
```

---

## 🔐 Autenticação

A API utiliza **JWT (Bearer Token)**.

### Login

```http
POST /api/v1/login/
```

**Request**

```json
{
  "username": "user",
  "password": "123456"
}
```

**Response**

```json
{
  "access": "jwt-access-token",
  "refresh": "jwt-refresh-token"
}
```

### Refresh Token

```http
POST /api/v1/refresh/
```

---

## 🎥 Endpoints Principais

### 📽 Filmes

#### Listar filmes

```http
GET /api/v1/movies/
```

#### Criar filme

```http
POST /api/v1/movies/
```

---

### 🎬 Sessões

#### Listar sessões de um filme

```http
GET /api/v1/movies/{movie_id}/sessions/
```

#### Criar sessão

```http
POST /api/v1/movies/{movie_id}/sessions/
```

---

### 💺 Assentos

#### Mapa de assentos

```http
GET /api/v1/movies/sessions/{session_id}/seats/
```

#### Reservar assento (lock)

```http
POST /api/v1/movies/sessions/{session_id}/seats/{seat_id}/reserve/
```

#### Finalizar compra

```http
POST /api/v1/movies/sessions/{session_id}/seats/{seat_id}/checkout/
```

---

### 🎟 Tickets

#### Listar ingressos do usuário

```http
GET /api/v1/movies/me/tickets/
```

**Filtros:**

* `?type=active` → futuros
* `?type=history` → passados

---

### 👤 Usuário

#### Registrar

```http
POST /api/v1/register/
```

#### Perfil

```http
GET /api/v1/profile/
```

---

## 🧠 Regras de Negócio Importantes

### 🔒 Lock de Assento

* Um assento só pode ser reservado por **um usuário por vez**
* Retorna `409` se já estiver bloqueado
* Lock é temporário

---

### 💳 Checkout (Compra)

Processo transacional:

1. Verifica existência do assento
2. Verifica se já foi comprado
3. Valida ownership do lock
4. Marca como `PURCHASED`
5. Cria ticket
6. Libera o lock

**Tecnicamente:**

* Uso de `select_for_update`
* Operação atômica (evita race condition)

---

### 🎟 Tickets

* `active` → sessões futuras
* `history` → sessões passadas

---

## 📦 Estrutura de Dados

### Movie

```json
{
  "id": 1,
  "title": "Inception",
  "description": "A mind-bending thriller",
  "release_year": 2010
}
```

### Session

```json
{
  "id": 1,
  "movie": 1,
  "show_time": "2026-03-20T20:00:00Z",
  "room": "Sala 1",
  "available_seats": 50
}
```

### Seat

```json
{
  "id": 10,
  "row": "A",
  "number": 5,
  "status": "FREE"
}
```

### Ticket

```json
{
  "id": "uuid",
  "movie": "Inception",
  "show_time": "2026-03-20T20:00:00Z",
  "seat": "A5"
}
```

---

## 📊 Paginação

Todas as listas seguem padrão:

```json
{
  "count": 123,
  "next": "url",
  "previous": "url",
  "results": []
}
```

---

## 🔐 Segurança

* Autenticação via JWT (Bearer)
* Endpoints protegidos exigem:

```http
Authorization: Bearer <access_token>
```
---

## 🛠 Comandos Úteis

```bash
# Migrações
python manage.py makemigrations   # Cria arquivos de migração
python manage.py migrate          # Aplica migrações no banco

# Servidor
python manage.py runserver        # Inicia o servidor local

# Dependências
poetry add djangorestframework               # DRF
poetry add djangorestframework-simplejwt     # JWT

# Testes
poetry run pytest                 # Executa testes
```

---

## 📚 Documentação da API

| Rota                                                                     | Descrição            |
| ------------------------------------------------------------------------ | -------------------- |
| [http://127.0.0.1:8000/api/v1/docs/](http://127.0.0.1:8000/api/v1/docs/) | Swagger / OpenAPI UI |

---

## 📂 Estrutura do Projeto

```bash
cinepolis_natal_api/
├── config/                 # Configurações do Django (settings, urls, wsgi)
├── movies/                 # Domínio principal (filmes, sessões, assentos, tickets)
│   ├── models/             # Modelos separados por entidade
│   ├── serializers/        # Serializers DRF
│   ├── views/              # Views organizadas por responsabilidade
│   └── migrations/
├── users/                  # Autenticação e perfil de usuário
│   ├── serializers/
│   ├── views/
│   └── migrations/
├── services/               # Regras de negócio (ex: seat lock)
├── tests/                  # Testes automatizados (pytest)
├── manage.py
├── pyproject.toml          # Configuração do Poetry
├── docker-compose.yml      # Orquestração de containers
├── Dockerfile              # Build da aplicação
└── README.md
```

---

## 🧠 Organização Arquitetural

O projeto segue uma separação clara de responsabilidades:

* **Apps (`movies`, `users`)** → domínio da aplicação
* **Services** → regras de negócio isoladas (ex: lock de assento)
* **Views** → camada HTTP (DRF)
* **Serializers** → validação e transformação de dados
* **Tests** → cobertura de comportamento da API

Essa estrutura facilita:

* manutenção
* testabilidade
* escalabilidade

---

## 🧪 Testes

Os testes utilizam **pytest** e estão organizados por domínio:

```bash
tests/
├── test_auth.py
├── test_movies.py
├── test_sessions.py
├── test_seats.py
└── test_checkout.py
```

Para rodar:

```bash
poetry run pytest
```
---

## 👨‍💻 Autor

Thiago Lopes