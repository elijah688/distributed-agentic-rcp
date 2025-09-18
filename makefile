.PHONY: host

host:
	uv run python host.py

judge:
	uv run python judge_runtime.py

players:
	uv run python players_runtime.py
