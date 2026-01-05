"""Enemy classes for the game."""

import pygame
from typing import Optional, Tuple, List
from src.constants import (
    TIMELINE_A, TIMELINE_B, TIMELINE_BOTH,
    ENEMY_WIDTH, ENEMY_HEIGHT, ENEMY_SPEED,
    RED, PURPLE, ORANGE
)


class Enemy:
    """Base enemy class with timeline-specific behaviors."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float = ENEMY_WIDTH,
        height: float = ENEMY_HEIGHT,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None
    ):
        """
        Initialize an enemy.
        
        Args:
            x: X position
            y: Y position
            width: Enemy width
            height: Enemy height
            timeline: Which timeline(s) this enemy exists in
            color: Optional custom color
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.timeline = timeline
        self._custom_color = color
        self.rect = pygame.Rect(x, y, width, height)
        self.alive = True

    @property
    def color(self) -> Tuple[int, int, int]:
        """Get enemy color based on timeline.

        Returns:
            Tuple[int, int, int]: RGB color tuple. Returns custom color if set,
                otherwise PURPLE for Timeline A, ORANGE for Timeline B,
                or RED for both timelines.
        """
        if self._custom_color:
            return self._custom_color
        if self.timeline == TIMELINE_A:
            return PURPLE
        elif self.timeline == TIMELINE_B:
            return ORANGE
        return RED

    def update(self, dt: float = 1.0) -> None:
        """Update enemy state.

        Updates the collision rectangle to match current position.

        Args:
            dt: Delta time multiplier for frame-independent updates.
        """
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def exists_in_timeline(self, timeline: str) -> bool:
        """Check if enemy exists in the given timeline.

        Args:
            timeline: The timeline to check (TIMELINE_A, TIMELINE_B, or TIMELINE_BOTH).

        Returns:
            bool: True if the enemy is alive and exists in the specified timeline.
        """
        return self.alive and (self.timeline == TIMELINE_BOTH or self.timeline == timeline)

    def get_rect(self) -> pygame.Rect:
        """Get the collision rectangle.

        Returns:
            pygame.Rect: The enemy's collision rectangle.
        """
        return self.rect

    def render(self, surface: pygame.Surface, camera_x: float = 0) -> None:
        """Render the enemy.

        Draws the enemy rectangle with angry eyes on the given surface.

        Args:
            surface: The pygame surface to draw on.
            camera_x: Camera X offset for scrolling.
        """
        if not self.alive:
            return
        draw_rect = pygame.Rect(
            self.x - camera_x,
            self.y,
            self.width,
            self.height
        )
        pygame.draw.rect(surface, self.color, draw_rect)
        pygame.draw.rect(surface, (0, 0, 0), draw_rect, 2)
        
        # Draw angry eyes
        eye_y = self.y + self.height // 3
        left_eye_x = self.x - camera_x + self.width // 4
        right_eye_x = self.x - camera_x + 3 * self.width // 4
        eye_size = max(4, self.width // 8)
        pygame.draw.circle(surface, (255, 255, 255), (int(left_eye_x), int(eye_y)), eye_size)
        pygame.draw.circle(surface, (255, 255, 255), (int(right_eye_x), int(eye_y)), eye_size)
        pygame.draw.circle(surface, (0, 0, 0), (int(left_eye_x), int(eye_y)), eye_size // 2)
        pygame.draw.circle(surface, (0, 0, 0), (int(right_eye_x), int(eye_y)), eye_size // 2)


class PatrolEnemy(Enemy):
    """An enemy that patrols back and forth."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float = ENEMY_WIDTH,
        height: float = ENEMY_HEIGHT,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None,
        patrol_range: Tuple[float, float] = (-100, 100),
        speed: float = ENEMY_SPEED
    ):
        """
        Initialize a patrolling enemy.
        
        Args:
            x: Starting X position
            y: Y position
            width: Enemy width
            height: Enemy height
            timeline: Which timeline(s) this enemy exists in
            color: Optional custom color
            patrol_range: (min_offset, max_offset) from starting position
            speed: Movement speed
        """
        super().__init__(x, y, width, height, timeline, color)
        self.start_x = x
        self.patrol_range = patrol_range
        self.speed = speed
        self.direction = 1
        self.offset = 0

    def update(self, dt: float = 1.0) -> None:
        """Update enemy position.

        Moves the enemy back and forth within its patrol range.
        Reverses direction when reaching patrol boundaries.

        Args:
            dt: Delta time multiplier for frame-independent movement.
        """
        if not self.alive:
            return
            
        self.offset += self.speed * self.direction * dt
        
        if self.offset >= self.patrol_range[1]:
            self.offset = self.patrol_range[1]
            self.direction = -1
        elif self.offset <= self.patrol_range[0]:
            self.offset = self.patrol_range[0]
            self.direction = 1

        self.x = self.start_x + self.offset
        super().update(dt)


class JumpingEnemy(Enemy):
    """An enemy that jumps up and down."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float = ENEMY_WIDTH,
        height: float = ENEMY_HEIGHT,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None,
        jump_height: float = 100,
        jump_speed: float = 3
    ):
        """
        Initialize a jumping enemy.
        
        Args:
            x: X position
            y: Starting Y position (ground level)
            width: Enemy width
            height: Enemy height
            timeline: Which timeline(s) this enemy exists in
            color: Optional custom color
            jump_height: Maximum jump height
            jump_speed: Jump speed
        """
        super().__init__(x, y, width, height, timeline, color)
        self.start_y = y
        self.jump_height = jump_height
        self.jump_speed = jump_speed
        self.direction = -1  # Start going up
        self.offset = 0

    def update(self, dt: float = 1.0) -> None:
        """Update enemy position.

        Moves the enemy up and down in a jumping motion.
        Reverses direction when reaching jump height or ground level.

        Args:
            dt: Delta time multiplier for frame-independent movement.
        """
        if not self.alive:
            return
            
        self.offset += self.jump_speed * self.direction * dt
        
        if self.offset <= -self.jump_height:
            self.offset = -self.jump_height
            self.direction = 1
        elif self.offset >= 0:
            self.offset = 0
            self.direction = -1

        self.y = self.start_y + self.offset
        super().update(dt)


class StationaryHazard(Enemy):
    """A stationary hazard like spikes."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float = ENEMY_WIDTH,
        height: float = ENEMY_HEIGHT // 2,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None
    ):
        """Initialize a stationary hazard.

        Args:
            x: X position.
            y: Y position.
            width: Hazard width.
            height: Hazard height.
            timeline: Which timeline(s) this hazard exists in.
            color: Optional custom color. Defaults to gray.
        """
        super().__init__(x, y, width, height, timeline, color or (192, 192, 192))

    def render(self, surface: pygame.Surface, camera_x: float = 0) -> None:
        """Render spikes.

        Draws triangular spikes on the given surface.

        Args:
            surface: The pygame surface to draw on.
            camera_x: Camera X offset for scrolling.
        """
        if not self.alive:
            return
        
        num_spikes = int(self.width // 16)
        spike_width = self.width / num_spikes
        
        for i in range(num_spikes):
            points = [
                (self.x - camera_x + i * spike_width, self.y + self.height),
                (self.x - camera_x + (i + 0.5) * spike_width, self.y),
                (self.x - camera_x + (i + 1) * spike_width, self.y + self.height),
            ]
            pygame.draw.polygon(surface, self.color, points)
            pygame.draw.polygon(surface, (0, 0, 0), points, 2)
