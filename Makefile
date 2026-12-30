PROJECT = midorianki
SITE_CONFIG = docs/gelyn.json

# Without SHELL, make on Windows runs recipes with any sh.exe on PATH, such as Git's.
ifeq ($(OS),Windows_NT)
SHELL := cmd.exe
NULL = nul
DELETE_DIRECTORY = if exist $(1) rmdir /s /q $(1)
else
NULL = /dev/null
DELETE_DIRECTORY = rm -rf $(1)
endif

setup:
	: the runtime and dev dependencies
	uv sync --all-groups

	: a hook script that every Git version runs, starting prek from the venv of the host or the dev container
	uv run prek install --git-dir .git --hook-command "uv run prek"

	: enforced git settings
	git config --local commit.gpgsign true
	git config --local tag.gpgsign true
	git config --local fetch.prune true

build:
	uv build

install:
	: the local source as a global tool, rebuilt although its version is unchanged
	uv tool install --reinstall .

uninstall:
	: the global tool, if it is installed
	uv tool uninstall $(PROJECT) >$(NULL) 2>&1 || exit 0

lint:
	uv run ruff check
	uv run ruff format --check

docs:
ifeq ($(serve),true)
	gelyn serve --config $(SITE_CONFIG) --launch-browser
else
	gelyn build --config $(SITE_CONFIG)
endif

clean: uninstall
	$(call DELETE_DIRECTORY,dist)
	$(call DELETE_DIRECTORY,_docs)

.PHONY: setup build install uninstall lint docs clean

$(V).SILENT:
