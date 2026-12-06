# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = docs_source
BUILDDIR      = docs

DOCKERIMAGE   := workout-tracker-backend:latest

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile docker-build docker-run pkg-build

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
doc: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)


# Python
pkg-build: src/workout_tracker_webapp_backend/main.py
	uv build

# Container
docker-build: dist/workout_tracker_webapp_backend*.whl pkg-build
	docker build -t $(DOCKERIMAGE) .

docker-run: docker-build .env
	docker run --env-file ./.env -p 8000:8000 $(DOCKERIMAGE)
