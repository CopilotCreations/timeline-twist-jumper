# Time Split Jumper

A 2D side-scrolling platformer where you exist in two parallel timelines simultaneously. Switch between timelines to reveal hidden platforms, avoid hazards, and navigate to the goal.

![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)

## Features

- **Dual Timeline Gameplay**: Navigate through two parallel dimensions
- **Multiple Platform Types**: Static, moving, and disappearing platforms
- **Various Enemies**: Patrolling, jumping, and stationary hazards
- **Smooth Controls**: Responsive keyboard input with multiple key mappings
- **Visual Feedback**: Clear indicators for active/inactive timelines

## Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd timeline-twist-jumper

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run the game
python run.py
```

### Controls

| Action | Keys |
|--------|------|
| Move | A/D or ←/→ |
| Jump | Space, W, or ↑ |
| Switch Timeline | Shift or Tab |
| Pause | Escape |
| Restart | R |

## Gameplay

1. Start in Timeline A (blue tint)
2. Press Shift or Tab to switch to Timeline B (red tint)
3. Platforms and enemies may exist in only one timeline
4. Use timeline switching to navigate obstacles
5. Reach the flag at the end to win!

## Project Structure

```
timeline-twist-jumper/
├── run.py                  # Entry point
├── requirements.txt        # Dependencies
├── .env.example           # Environment template
├── .gitignore             # Git ignore patterns
│
├── src/                   # Source code
│   ├── __init__.py
│   ├── constants.py       # Game configuration
│   ├── game.py            # Main game loop
│   ├── player.py          # Player class
│   ├── timeline.py        # Timeline management
│   ├── platforms.py       # Platform types
│   ├── enemies.py         # Enemy types
│   ├── level.py           # Level loading
│   ├── renderer.py        # Rendering system
│   └── input_handler.py   # Input processing
│
├── tests/                 # Unit tests
│   ├── conftest.py
│   ├── test_constants.py
│   ├── test_player.py
│   ├── test_timeline.py
│   └── ...
│
├── docs/                  # Documentation
│   ├── ARCHITECTURE.md    # Technical architecture
│   ├── USAGE.md          # User guide
│   └── SUGGESTIONS.md     # Future improvements
│
└── .github/workflows/     # CI/CD
    └── ci.yml
```

## Development

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/test_player.py -v
```

### Code Quality

```bash
# Linting
flake8 src/ tests/

# Type checking
mypy src/

# Format code
black src/ tests/
isort src/ tests/
```

## Documentation

- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - Technical architecture and design
- [USAGE.md](docs/USAGE.md) - Complete user guide
- [SUGGESTIONS.md](docs/SUGGESTIONS.md) - Future improvement ideas

## Requirements

- Python 3.9+
- pygame 2.5+

## License

This project is available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## Credits

Built with [Pygame](https://www.pygame.org/)
