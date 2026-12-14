# agentic-Framework-for-ollama

An open-source, edge-optimised framework for building persistent-memory AI agents on local hardware. It runs a small open-weight language model through Ollama on a modest home server, remembers past conversations, and calls simple tools, all without sending prompts to a cloud AI provider.

Personal agents, including a British-butler-style assistant, can be built on top of it by changing the system prompt, tools and memory settings.

**Authorship:** Designed and built independently by Ghazi, starting around September 2026. This repository was created in December 2026.

## Features

- **Local inference.** Any Ollama model, tuned and tested with a 2B model on a dual-core laptop-class host. With thinking mode disabled, responses stream in roughly 3 seconds.
- **Two-layer memory.**
  - Active chat history and structured user facts are kept as JSON during a session.
  - When a session ends, it is summarised and stored in ChromaDB, then retrieved semantically in later sessions.
- **Dynamic tool gating.** Tool schemas are only sent to the model when the input suggests a tool is needed, which removes an extra inference turn on ordinary conversation.
- **Tool registry.** Tools and their JSON schemas live in `Tools.py` and `extra_Tools.py` (local time, weather, long-term memory retrieval), and are easy to extend.
- **Client/server design.** A FastAPI backend (Uvicorn) runs in Docker next to Ollama and ChromaDB, and a streaming HTTP client connects to it.

## Architecture

```
Client  ->  FastAPI backend (Agha_BackEnd.py)
                |-- Hyppocampus_Remote.py        orchestrator: chat loop, tool gating, summarising
                |-- Tools.py / extra_Tools.py    tool logic and schemas
                |-- UserDB.py                    structured user facts
                |-- ChromaDB_Memory_Longterm.py  long-term semantic memory
                |-- Ollama                       local model
                '-- ChromaDB server              session summaries
```

| File | Role |
| --- | --- |
| `Hyppocampus_Remote.py` | Core orchestrator used by the backend: appends input, gates tools, streams replies, summarises on exit |
| `Agha_BackEnd.py` | FastAPI app exposing the chat endpoint |
| `ChromaDB_Memory_Longterm.py` | Stores and retrieves session summaries |
| `Tools.py`, `extra_Tools.py` | Tool functions and their JSON schemas |
| `UserDB.py` | Structured facts about the user |
| `Credentials_Example.py` | Template for your private server settings |

## Setup

1. Install [uv](https://docs.astral.sh/uv/) and run `uv sync`.
2. Copy `Credentials_Example.py` to `Credentials.py` and fill in your own values. `Credentials.py` is git-ignored and must never be committed.
3. Pull or create your model in Ollama and run a ChromaDB server.
4. Start the backend (in Docker, `docker compose up -d --build <backend-service>`).

## Privacy

The language model and memory run entirely on your own hardware. Optional tools that call external services, such as weather or web search, send only those lookup requests to the third-party service.

## Roadmap

- Persist the ChromaDB embedding cache in a Docker volume to remove the first-query delay
- Configurable timezone for the time tool
- Wider tool and keyword coverage, including profile updates
- Tighter persona rules against deferral and invented actions
- Voice activation with a custom wake word
- Google Calendar integration and `ntfy` notifications

## Origins

This framework builds on Scribe-Agent-Framework-for-ollama, an earlier project by the same author: input-gated tool routing and a two-layer memory lifecycle designed for low-latency agents on edge hardware.

## License

See the `LICENSE` file.


