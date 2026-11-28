# NeuronCopilot AgenEducation

An agentic AI tutor that bridges foundational math and machine learning
coursework. It combines retrieval over course materials (RAG), a Neo4j
prerequisite knowledge graph, and four adaptive teaching behaviors.
It runs entirely on your own machine: no API keys and no per-query cost.

**Demo video:** https://youtu.be/9tne0ydZZeA
**Website:** https://www.neuronmachinellc.com

## Features
- **Four teaching behaviors:** Socratic questions, clarification, quizzes, and code explanations. The app picks one from the wording of the student's question.
- **Prerequisite knowledge graph:** Neo4j stores concept dependencies and each student's mastered concepts, and recommends what to learn next.
- **RAG:** LlamaIndex with HuggingFace embeddings answers from your own course documents.
- **Local LLM:** Ollama (`qwen2.5:0.5b`).
- **UI:** Streamlit.

## Requirements
- Python 3.13
- [Ollama](https://ollama.com)
- [Neo4j Desktop 2](https://neo4j.com/download/)

## Setup

1. **Clone and create a virtual environment**
   ```bash
   git clone https://github.com/kurban100/neuroncopilot.git
   cd neuroncopilot
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install packages**
   ```bash
   python -m pip install streamlit llama-index llama-index-llms-ollama llama-index-embeddings-huggingface neo4j torch torchvision
   ```

3. **Pull the model**
   ```bash
   ollama pull qwen2.5:0.5b
   ```

4. **Start Neo4j.** In Neo4j Desktop, create a local instance, set a password, and start it. Then set the password for this project (never commit it):
   ```powershell
   setx NEO4J_PASSWORD "your-password"
   ```
   Open a new terminal afterward so the variable takes effect.

5. **Seed the knowledge graph**
   ```bash
   python seed_graph.py
   ```
   This creates 11 ML concepts, their prerequisites, and a demo student (`test_student`). It is safe to run more than once.

6. **Build the RAG index.** Put your course documents (PDF or TXT) in the `lectures/` folder, then run:
   ```bash
   python build_index.py
   ```
   This creates the `storage/` folder that the app loads. The first run downloads the embedding model.

## Run
Keep Ollama and Neo4j running, then:
```bash
python -m streamlit run app.py
```
Open http://localhost:8501 and log in as `test_student`.

## Example queries
| Behavior | Try |
|---|---|
| Socratic | `Tell me about gradient descent` |
| Quiz | `Quiz me on neural networks` |
| Code explanation | `Explain this code: theta = theta - alpha * gradient` |
| Clarification | `Gradient Descent?` |

## Architecture
```
Student question -> behavior classifier -> RAG retrieval (LlamaIndex) -> local LLM (Ollama)
                                        -> Neo4j (prerequisites and mastery) -> Streamlit UI
```

## Known limitations
- The 0.5B model sometimes ignores formatting instructions, so the clarification behavior is inconsistent on some inputs.
- Student progress is read from the graph, but quiz scores are not yet written back as mastery.
- Single-user, local only.

## Roadmap
- Record quiz results as mastery in the graph
- LangGraph agent orchestration with memory and tracing
- Cloud deployment (e.g., AWS Bedrock). Planned, not yet implemented.

## AI assistance disclosure
This project was built with the help of AI assistants (Claude, Microsoft Copilot, and Google) for design discussion, debugging, and code drafting. The author ran, tested, and debugged the system.

## Author
Kurban Niroomand, Neuron Machine LLC
