# oms-merge-tms

Workspace repository operated by dsh-superagent (agent account: simonbot-hub).

Create an issue and comment `@simonbot-hub <task>` to hand work to the agent.

## Four-node workflow

Run the workflow with Python 3.9+:

```bash
python workflow.py
```

It runs four nodes in order: `开始`, `进行中1`, `进行中2`, then `结束`. Each node prints its own name.

To run the tests:

```bash
python -m unittest
```
