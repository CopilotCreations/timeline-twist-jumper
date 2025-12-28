# Time Split Jumper - User Guide

## Table of Contents

1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Quick Start](#quick-start)
4. [Controls](#controls)
5. [Gameplay](#gameplay)
6. [Timeline Mechanics](#timeline-mechanics)
7. [Platforms](#platforms)
8. [Enemies and Hazards](#enemies-and-hazards)
9. [Tips and Strategies](#tips-and-strategies)
10. [Troubleshooting](#troubleshooting)

## Introduction

**Time Split Jumper** is a 2D side-scrolling platformer with a unique twist: you exist in two parallel timelines simultaneously! Each timeline contains different platforms, enemies, and hazards. Master the art of timeline switching to navigate through challenging levels and reach the goal.

### Features

- Dual timeline gameplay mechanics
- Multiple platform types (static, moving, disappearing)
- Various enemy types with unique behaviors
- Smooth 60 FPS gameplay
- Keyboard controls with multiple key mappings
- Visual indicators for active/inactive timelines

## Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Steps

1. **Clone or download the project**
   ```bash
   cd timeline-twist-jumper
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/macOS
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the game**
   ```bash
   python run.py
   ```

## Quick Start

1. Launch the game with `python run.py`
2. Press **SPACE** on the title screen to start
3. Use **A/D** or **Arrow Keys** to move left/right
4. Press **SPACE** or **W** to jump
5. Press **SHIFT** or **TAB** to switch timelines
6. Reach the flag at the end of the level!

## Controls

| Action | Primary Key | Alternative Keys |
|--------|-------------|------------------|
| Move Left | A | Left Arrow |
| Move Right | D | Right Arrow |
| Jump | Space | W, Up Arrow |
| Switch Timeline | Left Shift | Right Shift, Tab |
| Pause | Escape | - |
| Restart | R | - |

### Control Tips

- Hold movement keys for continuous movement
- Jump is tap-based with a small cooldown
- Timeline switch is instant - use it mid-air!
- Restart quickly after death with R

## Gameplay

### Objective

Navigate from the spawn point to the goal flag at the end of each level while avoiding enemies and hazards. The catch? Some platforms only exist in one timeline, so you must switch between timelines to progress.

### Game States

| State | Description |
|-------|-------------|
| Title Screen | Press SPACE to start |
| Playing | Main gameplay |
| Paused | Press ESC to pause/resume |
| Game Over | Displayed on death, press R to restart |
| Victory | Displayed on level completion |

### Scoring

Currently, the game focuses on completion rather than scoring. Future updates may include:
- Time-based scoring
- Collectibles
- Death counters

## Timeline Mechanics

### Understanding Timelines

The game world exists in two parallel timelines:

- **Timeline A** (Blue) - The default starting timeline
- **Timeline B** (Red) - The alternate timeline

### Visual Indicators

- **Active Timeline**: Fully visible, bright colors
- **Inactive Timeline**: Semi-transparent, dimmed
- **Player Indicator**: Small colored square on player shows current timeline

### Platform Visibility

| Platform Type | Timeline A | Timeline B |
|--------------|------------|------------|
| Blue Platform | ✓ Solid | ✗ Pass-through |
| Red Platform | ✗ Pass-through | ✓ Solid |
| Gray Platform | ✓ Solid | ✓ Solid |

### Switching Strategy

1. **Look Ahead**: Both timelines are always visible (inactive one is dimmed)
2. **Plan Your Path**: Identify which platforms exist in which timeline
3. **Switch Mid-Air**: You can switch timelines while jumping!
4. **Emergency Switch**: If you're about to hit an enemy, try switching timelines

### Common Timeline Puzzles

- **Gap Crossing**: Platform only exists in alternate timeline
- **Vertical Climbing**: Alternating platforms require switching
- **Enemy Avoidance**: Enemy only exists in one timeline
- **Path Selection**: Different routes in each timeline

## Platforms

### Platform Types

#### Static Platform
- Fixed position
- May exist in one or both timelines
- Color indicates timeline (blue=A, red=B, gray=both)

#### Moving Platform
- Oscillates between two points
- Carries the player when stood on
- Pattern continues regardless of timeline

#### Disappearing Platform
- Starts visible and solid
- Begins fading when touched
- Disappears after a short delay
- Respawns after a longer delay

### Platform Behavior Table

| Type | Moves | Disappears | Carries Player |
|------|-------|------------|----------------|
| Static | No | No | No |
| Moving | Yes | No | Yes |
| Disappearing | No | Yes | No |

## Enemies and Hazards

### Enemy Types

#### Patrol Enemy
- Walks back and forth on a platform
- Turns around at patrol boundaries
- Kills player on contact

#### Jumping Enemy
- Bounces up and down in place
- Predictable timing pattern
- Kills player on contact

#### Stationary Hazard (Spikes)
- Does not move
- Always lethal on contact
- Often placed on ground or platforms

### Enemy Timeline Behavior

- Enemies can exist in one or both timelines
- An enemy in Timeline A only cannot hurt you in Timeline B
- Use timeline switching to pass through enemy positions

### Avoiding Enemies

1. **Jump Over**: Time your jump to clear the enemy
2. **Switch Timeline**: If enemy is in only one timeline
3. **Wait for Pattern**: Patrol and jumping enemies have predictable patterns
4. **Use Height**: Some paths have platforms above enemies

## Tips and Strategies

### Beginner Tips

1. **Take Your Time**: There's no timer, explore safely
2. **Watch the Patterns**: Enemies and moving platforms have cycles
3. **Use Both Timelines**: The inactive timeline shows what's available
4. **Stay on Ground**: Jumping is riskier than walking

### Advanced Strategies

1. **Timeline Chaining**: Switch timelines multiple times in one jump
2. **Edge Jumping**: Platforms have forgiving collision for better jumps
3. **Moving Platform Riding**: Stand still and let platforms carry you
4. **Disappearing Platform Rush**: Cross quickly before they vanish

### Level-Specific Tips

#### Demo Level
- Start by learning basic movement
- Practice timeline switching at the first gap
- Watch for the patrol enemy at the start
- The moving platform section requires patience
- Final stretch has timeline-specific hazards

#### Tutorial Level
- Designed for learning
- Simple left-to-right progression
- Safe environment to practice switching

## Troubleshooting

### Common Issues

#### Game Won't Start
```
Error: pygame not found
```
**Solution**: Install dependencies with `pip install -r requirements.txt`

#### Black Screen / No Display
**Solution**: Ensure your graphics drivers are up to date

#### Controls Not Working
**Solution**: 
1. Make sure the game window is focused
2. Try alternative keys (e.g., arrows instead of WASD)
3. Check if keyboard is connected properly

#### Low Frame Rate
**Solution**:
1. Close other applications
2. Ensure your system meets minimum requirements
3. Run in a lower resolution by modifying `constants.py`

#### Player Falls Through Platforms
**Expected Behavior**: This happens when:
- Platform doesn't exist in your current timeline
- You're approaching from the side (horizontal collision)

**Solution**: Switch to the correct timeline for the platform

### Getting Help

If you encounter issues not covered here:

1. Check the project's GitHub Issues
2. Review the ARCHITECTURE.md for technical details
3. Ensure you're using Python 3.9+
4. Try reinstalling dependencies

### Debug Mode

For developers, you can enable debug features by:

1. Creating a `.env` file from `.env.example`
2. Setting `DEBUG=1`
3. Restart the game

Debug mode may show:
- Collision boxes
- Timeline state
- Performance metrics
