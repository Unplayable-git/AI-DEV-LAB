# AI Development Lab

An independent learning and prototyping repository exploring two connected areas:

1. **AI-assisted game development** — using AI tools to plan, prototype, debug, and iterate on small games.
2. **StarNet and multi-agent systems** — exploring coordinated specialist agents, shared procedures, reusable tools, and oversight.

This is an early-stage lab, not a finished product or a claim of production deployment. The examples are deliberately small and transparent.

## Repository map

- `game-development/` — game-development notes and a small Godot 4 prototype.
- `starnet/` — a deterministic Python example of a simple agent-coordination pattern.
- `ROADMAP.md` — planned experiments and milestones.

## Current status

- [x] Initial repository structure and documentation
- [x] Small local Python agent-coordination example
- [x] Basic Godot 4 collection-game prototype
- [ ] Test and refine the Godot prototype in the Godot editor
- [ ] Document further experiments and lessons learned

## Getting started

### Agent-network demo

Requires Python 3.10 or newer.

```bash
python starnet/agent_network_demo.py
python -m unittest discover -s starnet -p 'test_*.py'
```

The demo is local and deterministic. It illustrates task routing and review; it does not connect to StarNet, call an LLM, or use external APIs.

### Game prototype

Open `game-development/godot-prototype/project.godot` in Godot 4. The prototype is a minimal top-down movement and collection experiment. It uses built-in drawing and does not require downloaded assets.

## Guiding principles

- Start with small, testable experiments.
- Prefer free or low-cost tools until a clear need for paid services is demonstrated.
- Keep human review and clear permission boundaries in place.
- Distinguish working demonstrations from planned integrations.
- Record failures and lessons, not just successful outcomes.

## License

See [LICENSE](LICENSE).
