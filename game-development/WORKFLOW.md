# Game Development Workflow

A lightweight workflow for small AI-assisted game experiments.

## 1. Define the experiment

Write down:
- The player action or core mechanic
- The intended short gameplay loop
- The smallest playable version
- What would count as a successful test

Avoid adding features before the core interaction works.

## 2. Plan before implementation

Ask an AI assistant to produce:
- A short implementation plan
- A list of files to change
- Risks or assumptions
- A manual test checklist

Review the plan before applying broad changes.

## 3. Implement in small steps

- Make one focused change at a time.
- Prefer built-in engine features before adding dependencies.
- Keep scripts and scenes understandable.
- Do not add assets or plugins without checking their source and license.

## 4. Verify

For each change:
- Open the project in the target Godot 4 version.
- Run the scene.
- Test the relevant input and gameplay behavior.
- Check the debugger/output panel for errors.
- Fix issues and rerun the checks.

## 5. Record the result

Document:
- What changed
- What was actually tested
- What failed
- What remains unverified
- The next smallest useful experiment

Never describe an untested feature as verified.
