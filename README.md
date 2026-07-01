# Multi-Agent Debate — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · LLM Agent Architect · Project 6.**

🤖 **Agent project.** This repo provides the project scaffold, function stubs, and contract tests. Read the full brief on Square 1 for guidance.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# P6: Multi-Agent Debate

Build a multi-agent debate system where AI agents argue different positions on a topic, moderated by a central agent that synthesises consensus from opposing viewpoints.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # Add your ANTHROPIC_API_KEY
```

## Usage

```bash
python -m src.cli --topic "Should AI systems be open-sourced?" --rounds 3
```

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
src/
  agents.py      - DebateAgent: argues a position with citations
  moderator.py   - Moderator: manages turns and synthesises consensus
  scoring.py     - Argument quality scoring
  cli.py         - Command-line interface
tests/
  test_debate.py - Contract tests
```
