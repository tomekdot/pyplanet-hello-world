# pyplanet-hello-world

Hello World example plugin for PyPlanet — a minimal starter template for creating your own plugins.

## Features

* Simple chat messages on start/stop
* Example of `AppConfig` subclass structure
* Great starting point for new plugins

## Installation

### Option 1: GitHub Installer (recommended)

```
/ghinstall tomekdot/pyplanet-hello-world
```

### Option 2: Manual

1. Clone or download this repository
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

* PyPlanet ≥ 0.11

## License

MIT-0
