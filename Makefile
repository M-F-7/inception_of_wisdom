NAME      := iow
COMPOSE   := docker compose
HOST_UID  := $(shell id -u)
HOST_GID  := $(shell id -g)
BUG       ?= missing_import

# GID du socket Docker vu depuis le conteneur. Sur Docker Desktop (Mac), le socket monté est root:root.
ifeq ($(shell uname),Darwin)
DOCKER_GID := 0
else
DOCKER_GID := $(shell stat -c %g /var/run/docker.sock 2>/dev/null || echo 0)
endif
export HOST_UID HOST_GID DOCKER_GID

.DEFAULT_GOAL := help
.PHONY: help setup up down logs ps shell break reset-target re clean fclean

help: ## Liste les commandes
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-13s\033[0m %s\n",$$1,$$2}'

setup: ## Crée workspace/target depuis target-template (copie + git init)
	@sh scripts/setup_target.sh

up: setup ## Lance agent + Ollama + service cible
	$(COMPOSE) up -d --build
	@echo "Dashboard agent : http://localhost:8000   |   cible : http://localhost:5000"

down: ## Arrête la stack (garde modèles et index)
	$(COMPOSE) down

logs: ## Suit les logs
	$(COMPOSE) logs -f

ps: ## État des conteneurs
	$(COMPOSE) ps

shell: ## Shell dans le conteneur agent
	$(COMPOSE) exec agent bash

break: ## Plante un bug dans la cible : make break BUG=missing_import|bad_env|syntax_error
	@sh scripts/break_target.sh $(BUG)

reset-target: ## Repart d'une cible saine (efface workspace/target)
	rm -rf workspace/target
	@sh scripts/setup_target.sh
	$(COMPOSE) up -d --build --force-recreate target

re: down up ## Redémarre la stack

clean: ## Arrête et supprime l'index Chroma (garde les modèles)
	$(COMPOSE) down
	docker volume rm -f $(NAME)_chroma

fclean: ## Supprime tout : conteneurs, volumes, images locales, workspace/
	$(COMPOSE) down -v --rmi local
	rm -rf workspace
