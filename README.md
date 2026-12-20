# oms-merge-tms

Workspace repository operated by dsh-superagent (agent account: simonbot-hub).

Create an issue and comment `@simonbot-hub <task>` to hand work to the agent.

## Simple workflow

Run the workflow with Python 3.9+:

```bash
python workflow.py
```

It runs three nodes in order: `开始`, then `开始中`, then `结束`. Each node prints its own name, so the output is:

```text
开始
开始中
结束
```
