# Agent Network Demonstration

This folder contains a small, local Python demonstration of a coordinator assigning work to specialist agents and checking their results.

It is an educational example of an agent-network pattern. It is **not** a live StarNet integration, does not call an LLM, and does not access external services.

## Run

```bash
python agent_network_demo.py
python -m unittest discover -s . -p 'test_*.py'
```

## Design

- A coordinator receives a task.
- It routes the task to a specialist based on the task category.
- The specialist returns a structured result.
- A reviewer checks that the result is present and relevant.

The example is intentionally deterministic so its behavior can be tested without API keys or paid services.
