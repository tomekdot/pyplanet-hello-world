---
name: pyplanet-hello-world
description: "Hello World example plugin for PyPlanet — minimal starter template"
version: 1.0.0
author: tome
license: MIT-0
metadata:
  openclaw:
    name: pyplanet-hello-world
    description: "Hello World example plugin for PyPlanet — minimal starter template"
    version: 1.0.0
    author: tome
    license: MIT-0
    tags: [pyplanet, maniaplanet, example, starter, template]
  hermes:
    tags: [pyplanet, maniaplanet, example, starter, template]
    homepage: https://github.com/tomekdot/pyplanet-hello-world
    related_skills: [pyplanet-github-installer]
---

# PyPlanet Hello World

Hello World example plugin for PyPlanet — a minimal starter template for creating your own plugins.

## When to Use

Use this skill when the user wants to:
- Learn how to create a PyPlanet plugin
- Use as a starter template for a new plugin
- Understand the basic AppConfig structure

## Quick Start

### Option 1: GitHub Installer (recommended)

```
/ghinstall tomekdot/pyplanet-hello-world
```

### Option 2: Manual Installation

1. Clone or download from https://github.com/tomekdot/pyplanet-hello-world
2. Place the `hello_world` folder inside your PyPlanet instance's `apps/` directory
3. Add `'apps.hello_world'` to `APPS['default']` in `settings/apps.py`
4. Restart PyPlanet

## Creating Your Own Plugin

Use this as a template:

```python
from pyplanet.apps.config import AppConfig

class MyPlugin(AppConfig):
    name = 'my_plugin'

    async def on_start(self):
        await super().on_start()
        await self.instance.chat('My plugin started!')

    async def on_stop(self):
        await super().on_stop()
        await self.instance.chat('My plugin stopped!')
```

## Requirements

- PyPlanet >= 0.11

## Source

- GitHub: https://github.com/tomekdot/pyplanet-hello-world
- ClawHub: `hermes skills install pyplanet-hello-world`

## License

MIT-0
