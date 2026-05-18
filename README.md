# MotivaCLI

**MotivaCLI** is a single‑file Python script that prints a random motivational quote to the terminal.

## Features
- No external dependencies – just the Python standard library.
- Works on Windows, macOS, and Linux.
- Can be invoked directly or imported as a module.

## Installation
```bash
# Clone the repo (or copy the single file)
git clone https://github.com/yourusername/MotivaCLI.git
cd MotivaCLI

# Make the script executable (Unix‑like systems)
chmod +x motiva.py
```

## Usage
```bash
# From the command line
./motiva.py

# Or using Python interpreter
python3 motiva.py
```
You’ll see a randomly selected quote printed to stdout.

## As a Module
```python
import motiva
print(motiva.get_random_quote())
```

## License
MIT – see the repository for details.
