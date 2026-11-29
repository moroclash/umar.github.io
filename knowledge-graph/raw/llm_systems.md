# LLM Systems & Applications

## Retrieval
- Retrieval-Augmented Generation (RAG) grounds an LLM in retrieved documents to reduce Hallucination.
- Vector Database stores Embeddings for Semantic Search (nearest-neighbor lookup).
- Chunking splits documents before embedding.
- Knowledge Graph stores entities and relations; GraphRAG combines it with RAG.
- graphify builds a Knowledge Graph from code, docs, and papers using an LLM and Leiden community detection.

## Agents
- AI Agent: an LLM in a loop that plans, calls tools, and observes results.
- Tool Use / Function Calling lets the LLM call APIs.
- Model Context Protocol (MCP) standardizes how agents connect to tools and data.
- Agents rely on Chain-of-Thought for planning.

## Quality & safety
- LLM Evaluation: benchmarks, LLM-as-judge, human review; extends classical Evaluation Metrics.
- Guardrails filter unsafe inputs and outputs.
- AI Safety & Alignment keeps models helpful, honest, and harmless (RLHF is one method).
- LLMOps extends MLOps with prompt versioning, tracing, and cost monitoring.
