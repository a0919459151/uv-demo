# Get start for python uv (For mac OS)

## install uv

``` bash
brew install uv
```

## install python
``` bash
brew install python 3.13
```

### init project
``` bash
uv init
```

### run project
``` bash
uv run main.py
```

### add package
``` bash
uv add requests

# test package
uv run call.py
```

### restore a uv project
``` bash
uv sync
source .venv/bin/activate
```
