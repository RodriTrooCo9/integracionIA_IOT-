# ==============================================================================
# Makefile para el Proyecto de Tesis:
# Sistema Integrado IoT–PID–IA para Invernadero de Papa (La Paz, Bolivia)
# ==============================================================================

SHELL := /bin/bash
PYTHON := $(shell if [ -x .venv/bin/python ]; then echo .venv/bin/python; elif [ -x /home/rodrigo/Desktop/IOTtesis/.venv/bin/python ]; then echo /home/rodrigo/Desktop/IOTtesis/.venv/bin/python; else command -v python3; fi)
PYTEST := $(PYTHON) -m pytest
FLAKE8 := $(PYTHON) -m flake8
BANDIT := $(PYTHON) -m bandit
CLOUDFLARED := $(shell command -v cloudflared 2>/dev/null || echo ".venv/bin/cloudflared")
PORT := 8000
CLI_ARGS ?= status
DASHBOARD_OUT ?= mejoras/benchmarks/panel_mejoras.html

.PHONY: all help setup gen-passwd init-db test test-cov lint security verify-tesis \
	cli dashboard-mejoras check server tunnel run simulador simulator \
	docker-build up down docker-up clean ci version branches \
	colab-status colab-package colab-notebooks

all: help

# Objetivo por defecto: muestra ayuda
help:
	@echo "========================================================================"
	@echo "Tesis IoT–PID–IA Invernadero de Papa (La Paz - 3600 msnm)"
	@echo "========================================================================"
	@echo "Puesta en marcha y operaciones:"
	@echo "  make setup             : Crea .venv (si falta), instala deps y copia .env"
	@echo "  make gen-passwd        : Genera config/mosquitto/passwd local desde .env"
	@echo "  make init-db           : Inicializa tablas SQLite y puebla ensayos E1–E8"
	@echo "  make verify-tesis      : Verifica integridad SHA-256 (77/77) y tag tesis-v1"
	@echo "  make cli CLI_ARGS=...  : Ejecuta scripts/cli.py (ej. CLI_ARGS='status')"
	@echo "  make dashboard-mejoras : Genera panel HTML interactivo en $(DASHBOARD_OUT)"
	@echo ""
	@echo "Calidad y pruebas:"
	@echo "  make test              : Ejecuta suite completa de pruebas Pytest"
	@echo "  make test-cov          : Ejecuta Pytest con reporte de cobertura"
	@echo "  make lint              : Ejecuta flake8 sobre server/, web/, scripts/ y tests/"
	@echo "  make security          : Ejecuta análisis estático de seguridad con bandit"
	@echo "  make check             : Verifica integridad del proyecto Django"
	@echo "  make ci                : Ejecuta check + test + docker config + lint"
	@echo ""
	@echo "Ejecución de servicios y contenedores:"
	@echo "  make server            : Inicia servidor web Django en puerto $(PORT)"
	@echo "  make tunnel            : Inicia túnel Cloudflare hacia puerto $(PORT)"
	@echo "  make run               : Ejecuta BD -> Test -> Django + Cloudflared"
	@echo "  make simulador         : Inicia simulador de telemetría MQTT del ESP32"
	@echo "  make docker-build      : Construye imágenes Docker del backend/worker"
	@echo "  make up                : Levanta infraestructura completa (docker compose up -d)"
	@echo "  make down              : Detiene contenedores Docker Compose"
	@echo "  make colab-status      : Muestra datasets, checkpoints y cuadernos Colab"
	@echo "  make colab-package     : Prepara ZIP local para subir a Drive"
	@echo "  make colab-notebooks   : Regenera flujo 00–04 (descarta salidas)"
	@echo "  make clean             : Limpia archivos temporales y caché de Python"
	@echo "========================================================================"

setup:
	@echo "==> Configurando entorno local reproducible..."
	@if [ ! -d .venv ]; then python3 -m venv .venv; fi
	@$(PYTHON) -m pip install --upgrade pip
	@$(PYTHON) -m pip install -r requirements.txt
	@if [ ! -f .env ]; then cp .env.example .env && echo "Copiado .env.example -> .env"; fi
	@$(PYTHON) scripts/cli.py gen-passwd
	@echo "✔ Entorno base listo."

gen-passwd:
	@echo "==> Generando credenciales locales de Eclipse Mosquitto..."
	@$(PYTHON) scripts/cli.py gen-passwd

init-db:
	@echo "==> [1/4] Inicializando esquema y datos en SQLite..."
	@$(PYTHON) scripts/init_db.py
	@$(PYTHON) scripts/seed_experiments.py

verify-tesis:
	@echo "==> Verificando integridad inmutable de la tesis (tesis-v1 / SHA-256)..."
	@$(PYTHON) scripts/cli.py verify-tesis

cli:
	@$(PYTHON) scripts/cli.py $(CLI_ARGS)

dashboard-mejoras:
	@echo "==> Generando panel interactivo de mejoras en $(DASHBOARD_OUT)..."
	@$(PYTHON) scripts/dashboard_mejoras.py --out "$(DASHBOARD_OUT)"

test:
	@echo "==> Ejecutando suite de pruebas unitarias y de integración..."
	@$(PYTEST) tests/ -v

test-cov:
	@echo "==> Ejecutando suite Pytest con cobertura..."
	@$(PYTEST) tests/ --cov=server --cov=web --cov=scripts --cov-report=term-missing

lint:
	@echo "==> Ejecutando validación estática con flake8..."
	@$(FLAKE8) . --count --select=E9,F63,F7,F82 --show-source --statistics --exclude=.venv,backups,data,fases
	@$(FLAKE8) server web scripts tests --count --max-complexity=15 --max-line-length=127 --statistics

security:
	@echo "==> Ejecutando auditoría estática de seguridad con bandit..."
	@$(BANDIT) -r server web scripts -ll -ii

check:
	@echo "==> Comprobando integridad del proyecto Django..."
	@$(PYTHON) web/manage.py check

server:
	@echo "==> Iniciando servidor Django en http://localhost:$(PORT)..."
	@$(PYTHON) web/manage.py runserver 0.0.0.0:$(PORT)

tunnel:
	@echo "==> Iniciando Cloudflare Tunnel hacia http://localhost:$(PORT)..."
	@$(CLOUDFLARED) tunnel --url http://localhost:$(PORT)

run: init-db test check
	@echo "==> Levantando servidor web Django y enlazando Cloudflare Tunnel..."
	@bash -c '\
		trap "echo -e \"\n[!] Deteniendo servidor y túnel...\"; kill 0" EXIT SIGINT SIGTERM; \
		$(PYTHON) web/manage.py runserver 0.0.0.0:$(PORT) & \
		echo "Esperando que Django responda en http://localhost:$(PORT)..."; \
		while ! curl -s http://localhost:$(PORT)/ > /dev/null; do sleep 0.5; done; \
		echo "========================================================================"; \
		echo " Servidor Django ACTIVO en http://localhost:$(PORT)"; \
		echo " Lanzando túnel público de Cloudflare..."; \
		echo "========================================================================"; \
		$(CLOUDFLARED) tunnel --url http://localhost:$(PORT); \
	'

simulador:
	@echo "==> Iniciando simulador de ESP32 publicando telemetría MQTT..."
	@$(PYTHON) scripts/simulador_esp32_mqtt.py

simulator: simulador

docker-build:
	@echo "==> Construyendo imágenes Docker..."
	@docker compose build

up:
	@echo "==> Levantando pila completa con Docker Compose..."
	@docker compose up -d

down:
	@echo "==> Deteniendo contenedores Docker Compose..."
	@docker compose down

docker-up:
	@echo "==> Levantando contenedores base de infraestructura Docker..."
	@docker compose up -d mosquitto influxdb telegraf grafana

clean:
	@echo "==> Limpiando archivos temporales y cachés de Python..."
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@rm -rf .pytest_cache .coverage htmlcov

ci: check test
	@echo "==> [CI Local] Validando configuración de Docker Compose..."
	@docker compose config --quiet
	@echo "==> [CI Local] Validando sintaxis de código con flake8..."
	@$(FLAKE8) . --count --select=E9,F63,F7,F82 --show-source --statistics --exclude=.venv,backups,data,fases
	@echo "✔ Pipeline CI local ejecutado con éxito."

version:
	@echo "Versión de archivo: $$(cat VERSION)"
	@echo "Último tag Git   : $$(git describe --tags --always 2>/dev/null || echo 'Sin tag')"

branches:
	@echo "Ramas locales activas:"
	@git branch -v

# Colab: these commands do not start GPU training or contact the ESP32.
colab-status:
	@$(PYTHON) scripts/flujo_colab.py --verify-datasets

colab-package:
	@$(PYTHON) scripts/empaquetar_colab.py

colab-notebooks:
	@$(PYTHON) scripts/crear_notebooks_vision.py
