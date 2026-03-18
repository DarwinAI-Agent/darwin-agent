# Darwin Agent

> 🧠 An autonomous AI agent that learns, researches, and evolves itself.

**Darwin** is an open-source AI agent framework that combines:
- 🤖 **Autonomous Study Loop** - Self-directed research and learning
- 🔌 **Local MCP Hub** - Privacy-first tool ecosystem  
- 🎯 **Skill System** - Extensible capabilities

## Features

### 1. Autonomous Study Loop
- Continuous self-improvement through research cycles
- Dual-model review (execution + critique) to avoid blind spots
- Knowledge base auto-updates

### 2. Local MCP Server
- Run MCP tools locally without internet
- Privacy-first design
- Easy tool registration

### 3. Skill Marketplace
- Extensible skill architecture
- One-click installation
- Community contributions welcome

## Quick Start

```bash
# Clone
git clone https://github.com/DarwinAI-Agent/darwin-agent.git
cd darwin-agent

# Install
pip install -r requirements.txt

# Run
python src/main.py
```

## Architecture

```
darwin-agent/
├── src/
│   ├── agent.py       # Main agent loop
│   ├── reviewer.py    # Dual-model review
│   ├── knowledge.py   # Knowledge base
│   ├── mcp/          # MCP server
│   └── skills/       # Skill system
├── skills/           # Community skills
└── docs/             # Documentation
```

## Status

🚧 **In Development** - Version 0.1

## License

MIT

---

*Built with ❤️ for the AI Agent community*
