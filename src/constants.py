"""Game constants and configuration."""

# Screen settings
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
TITLE = "Time Split Jumper"

# Physics
GRAVITY = 0.8
MAX_FALL_SPEED = 15
PLAYER_SPEED = 5
JUMP_STRENGTH = -15

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# Timeline colors
TIMELINE_A_COLOR = (100, 150, 255, 180)  # Blue tint
TIMELINE_B_COLOR = (255, 100, 150, 180)  # Red tint
TIMELINE_A_PLATFORM = (70, 130, 180)  # Steel blue
TIMELINE_B_PLATFORM = (178, 34, 34)  # Firebrick red

# Player settings
PLAYER_WIDTH = 32
PLAYER_HEIGHT = 48
PLAYER_COLOR = (50, 205, 50)

# Platform settings
PLATFORM_HEIGHT = 20

# Enemy settings
ENEMY_WIDTH = 32
ENEMY_HEIGHT = 32
ENEMY_SPEED = 2

# Level settings
LEVEL_SCROLL_MARGIN = 400

# Timeline identifiers
TIMELINE_A = "A"
TIMELINE_B = "B"
TIMELINE_BOTH = "BOTH"
