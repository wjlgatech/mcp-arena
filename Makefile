.PHONY: check help
help:
	@echo "mcp-arena — evidence-gated tool-use benchmark over real MCP servers"
	@echo "  make check   offline gate: spec validity + matcher math + self-test mocks"
check:
	python3 -m pytest tests -q
