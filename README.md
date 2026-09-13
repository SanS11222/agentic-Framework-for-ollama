# Scribe-Agent-Framework-for-ollama
Scribe-Agent-Framework is an open-source, edge-optimized agentic AI orchestration framework designed to enable persistent memory and low-latency tool execution on resource-constrained local hardware. By combining a dual-layer JSON memory lifecycle with dynamic input-gated tool routing, Scribe-Agent-Framework eliminates unnecessary model inference loops and context bloat—delivering fast, context-aware AI interactions without relying on cloud infrastructure or heavy vector databases.
Key Technical Innovations

  Dynamic Tool Gating (Pre-Inference Optimization): Eliminates double-turn latency and CPU throttling by evaluating user input before passing schema payloads to the model. Tool schemas are only exposed to the LLM when intent keywords are detected, reducing base conversational latency by 50% on edge hardware.

   Dual-Layer Memory Lifecycle:

  Ephemeral Buffer (Chat_History.json): Handles real-time session tracking with a lightweight payload structure to optimize token bandwidth during active turns.

  Long-Term Context Store (Conversation_Summaries.json): Automatically distills ending sessions into self-referential Markdown summaries, creating persistent multi-day   recall across system restarts.

  Edge Hardware Efficiency: Engineered specifically to run seamlessly on consumer-grade local servers (such as dual-core/quad-core laptop hosts) over SSH, maintaining    minimal memory footprint and zero external API dependencies.

Deterministic Guardrails: Implements strict system handling around tool-execution boundaries to prevent hallucinated function calls and model looping during multi-turn games or ambient chat.

The project Contains 2 scripts:
1)Hyppocampus.py — The Core Orchestrator
Serves as the primary execution pipeline and state manager for the framework. It handles the active interactive CLI loop, appends real-time user inputs to the ephemeral context buffer, and applies dynamic pre-inference tool gating to strip schema overhead on standard conversational turns. Additionally, it manages tool output injection, streams model responses to the terminal, and executes the Chat_Summarize() wrap-up logic to persist long-term context upon session termination.
2)Tools.py — The Tool Suite & Schema Registry
Acts as the central function repository and schema definition layer for the local agent. It houses the execution logic for system operations—such as retrieving local system timestamps and reading long-term summary logs from disk—and defines the strict JSON schema signatures (time_tool and Past_Memory_Retrieval_Tool) passed to Ollama when tool-calling mode is activated by the orchestrator.


