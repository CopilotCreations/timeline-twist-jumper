# Time Split Jumper - Architecture Documentation

## Overview

Time Split Jumper is a 2D side-scrolling platformer where the player exists in two parallel timelines simultaneously. The core gameplay mechanic involves switching between timelines to reveal hidden platforms, avoid hazards, and navigate to the level goal.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                           Game Loop                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │   Events    │→ │   Update    │→ │   Render    │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
└─────────────────────────────────────────────────────────────────┘
         │                 │                 │
         ▼                 ▼                 ▼
┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│InputHandler │   │   Player    │   │  Renderer   │
└─────────────┘   └─────────────┘   └─────────────┘
                         │
                         ▼
                  ┌─────────────┐
                  │   Level     │
                  │ ┌─────────┐ │
                  │ │TimelineA│ │
                  │ │TimelineB│ │
                  │ └─────────┘ │
                  └─────────────┘
                         │
            ┌────────────┼────────────┐
            ▼            ▼            ▼
     ┌──────────┐  ┌──────────┐  ┌──────────┐
     │Platforms │  │ Enemies  │  │ Hazards  │
     └──────────┘  └──────────┘  └──────────┘
```

## Module Descriptions

### Core Modules

#### `game.py`
The main game controller that manages:
- **Game Loop**: Handles the main update-render cycle at 60 FPS
- **State Machine**: Manages transitions between TITLE, PLAYING, PAUSED, GAME_OVER, and VICTORY states
- **Event Handling**: Processes pygame events and delegates to InputHandler
- **Game Logic Orchestration**: Coordinates updates between player, level, and timelines

Key Classes:
- `GameState`: Enum defining all possible game states
- `Game`: Main game class with run loop and state management

#### `player.py`
Manages the player character:
- **Movement**: Horizontal movement with configurable speed
- **Physics**: Gravity, jumping with cooldown, velocity management
- **Timeline State**: Tracks which timeline the player is currently in
- **Collision Detection**: Delegates to Timeline for collision checks
- **Platform Interaction**: Supports moving platforms

Key Methods:
- `move(direction)`: Set horizontal velocity
- `jump()`: Initiate jump if on ground
- `switch_timeline()`: Toggle between Timeline A and B
- `update(timeline, level_width)`: Main update with collision handling

#### `timeline.py`
Represents a single parallel dimension:
- **Object Storage**: Manages platforms and enemies for one timeline
- **Filtering**: Returns only objects that exist in this specific timeline
- **Collision Queries**: Provides collision checking for platforms and enemies
- **Rendering**: Renders all objects with proper transparency for active/inactive states

Key Methods:
- `get_active_platforms()`: Get platforms visible in this timeline
- `check_platform_collision(rect)`: Test collision with platforms
- `check_enemy_collision(rect)`: Test collision with enemies

#### `level.py`
Handles level structure and loading:
- **Dual Timelines**: Contains both Timeline A and Timeline B
- **Camera System**: Manages scrolling camera that follows player
- **Goal Tracking**: Defines win condition location
- **Level Loading**: Factory methods for creating predefined levels

Key Classes:
- `Level`: Container for timelines, spawn point, and goal
- `LevelLoader`: Static factory for creating levels

### Entity Modules

#### `platforms.py`
Platform types for level construction:

| Class | Description | Timeline Support |
|-------|-------------|------------------|
| `Platform` | Static platform | Single or Both |
| `MovingPlatform` | Oscillates between two points | Single or Both |
| `DisappearingPlatform` | Vanishes after being stood on | Single or Both |

Key Features:
- Timeline-aware existence checking
- Color coding based on timeline
- Moving platforms carry the player

#### `enemies.py`
Enemy and hazard types:

| Class | Behavior | Timeline Support |
|-------|----------|------------------|
| `Enemy` | Base class, stationary | Single or Both |
| `PatrolEnemy` | Moves horizontally between points | Single or Both |
| `JumpingEnemy` | Jumps up and down | Single or Both |
| `StationaryHazard` | Static spikes/hazard | Single or Both |

All enemies kill the player on contact.

### Support Modules

#### `input_handler.py`
Keyboard input abstraction:
- **Key Mapping**: Maps physical keys to logical actions
- **State Tracking**: Tracks held keys and just-pressed keys
- **Remapping Support**: Allows runtime key rebinding

Supported Actions:
- `move_left` / `move_right`: A/D or Arrow keys
- `jump`: Space, W, or Up arrow
- `switch_timeline`: Shift or Tab
- `pause`: Escape
- `restart`: R

#### `renderer.py`
Rendering system:
- **Background**: Parallax starfield with timeline-specific tint
- **Level Rendering**: Both timelines with active/inactive transparency
- **UI**: Timeline indicator, controls help, level name
- **Overlays**: Title screen, pause, game over, victory screens

#### `constants.py`
Game configuration:
- Screen dimensions (1280x720)
- Physics values (gravity, speeds)
- Color definitions
- Timeline identifiers

## Data Flow

### Update Cycle

```
1. Input Processing
   InputHandler.handle_event() → pressed_keys, just_pressed

2. Player Input
   Player.move(direction)
   Player.jump()
   Player.switch_timeline()

3. Physics & Collision
   Player.apply_gravity()
   Timeline.check_platform_collision()
   Timeline.check_enemy_collision()

4. Level Updates
   Level.update() → updates all platforms/enemies
   Level.update_camera() → scrolls view

5. State Checks
   Level.check_goal() → victory condition
   Player.alive → death condition
```

### Timeline Switching

```
Player.switch_timeline()
    │
    ├── Toggle current_timeline (A ↔ B)
    │
    └── Next update cycle:
        │
        ├── Player collision checks against new timeline
        │   - May fall through platforms that don't exist
        │   - May land on new platforms
        │
        └── Renderer shows new timeline as active
            - Other timeline rendered with transparency
```

## Class Relationships

```
Game ──────────┬──── Renderer
               │
               ├──── InputHandler
               │
               ├──── Player ────── Timeline (reference)
               │
               └──── Level
                      │
                      ├──── Timeline A
                      │       ├── Platform[]
                      │       └── Enemy[]
                      │
                      └──── Timeline B
                              ├── Platform[]
                              └── Enemy[]
```

## Extension Points

### Adding New Enemies
1. Create a subclass of `Enemy` in `enemies.py`
2. Override `update()` for custom behavior
3. Override `render()` for custom appearance
4. Add to levels via `Timeline.add_enemy()`

### Adding New Platforms
1. Create a subclass of `Platform` in `platforms.py`
2. Override `update()` for dynamic behavior
3. Override `exists_in_timeline()` for custom visibility logic
4. Add to levels via `Timeline.add_platform()`

### Adding New Levels
1. Create a static method in `LevelLoader`
2. Create `Level` instance with dimensions
3. Add platforms and enemies to timelines
4. Set spawn point and goal
5. Reference in `Game._load_level()`

## Performance Considerations

- **Collision Detection**: O(n) linear search through active objects
- **Rendering**: Both timelines rendered each frame (inactive with transparency)
- **Object Updates**: All objects updated regardless of visibility
- **Camera**: Simple clamp-based scrolling

For larger levels, consider:
- Spatial partitioning for collision (quadtree)
- Culling off-screen objects
- Object pooling for frequently spawned entities

## Threading Model

Single-threaded synchronous game loop:
```
while running:
    handle_events()   # Synchronous
    update()          # Synchronous
    render()          # Synchronous
    clock.tick(FPS)   # Block to maintain framerate
```

## Memory Management

- Objects are created once per level load
- Player is recreated on respawn/restart
- Level objects persist until level change
- No explicit cleanup needed (Python GC handles)
