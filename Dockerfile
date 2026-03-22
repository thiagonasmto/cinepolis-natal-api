FROM python:3.12-slim

# Evita gerar .pyc e buffer
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Dependências do sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Instalar Poetry
RUN pip install poetry

WORKDIR /app

# Copiar arquivos de dependência primeiro (cache)
COPY pyproject.toml poetry.lock* /app/

# Configurar Poetry para não criar venv
RUN poetry config virtualenvs.create false

# Instalar dependências
RUN poetry install --no-interaction --no-ansi --no-root

# Copiar código
COPY . /app/

# Porta
EXPOSE 8000

# Comando padrão
CMD ["gunicorn", "cinepolis.wsgi:application", "--bind", "0.0.0.0:8000"]