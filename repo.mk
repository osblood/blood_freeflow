# blood_freeflow: the programs are hfreeflow (the service, which keeps the name blood_freeflow, from server/)
# and hfreeflow_ui (the window, from ui/).
NAME     = hfreeflow
CONTRACT = blood_freeflow

##@ The window (ui/)
UI_HOME ?= $(HOME)/.local/blood-ui
.PHONY: app app-run app-test install-app
app: libs ## The window, in target/hfreeflow_ui
	@mkdir -p target
	@$(BLOOD_LIB)/scripts/build_window.py freeflow_ui.main target/hfreeflow_ui.new && mv -f target/hfreeflow_ui.new target/hfreeflow_ui

install-app: app ## Build the window and put it in ~/hero/bin, as hfreeflow_ui
	@mkdir -p $(BIN) && cp target/hfreeflow_ui $(BIN)/hfreeflow_ui.new && mv -f $(BIN)/hfreeflow_ui.new $(BIN)/hfreeflow_ui

app-run: app ## Build it and open it. The server must run: make run
	@target/hfreeflow_ui

app-test: app ## The window on the service that runs here, about a minute: make app-test PICTURES=<folder>
	@ui/test/window_test.py target/hfreeflow_ui $(PICTURES)

# `make install` puts both there, as soon as there is a window.
ifneq ($(wildcard ui/package.blood),)
install: install-app
endif

##@ Docs
.PHONY: docs-check docs-build
docs-check: ## Check manual chapter order and structure
	@hdocs check docs/blood_freeflow_manual

docs-build: ## Build the Blood FreeFlow manual (PDF + ebook)
	@hdocs build docs/blood_freeflow_manual --strict
