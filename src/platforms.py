"""Platform classes for the game."""

import pygame
from typing import Optional, Tuple, List
from src.constants import (
    TIMELINE_A, TIMELINE_B, TIMELINE_BOTH,
    TIMELINE_A_PLATFORM, TIMELINE_B_PLATFORM, GRAY
)


class Platform:
    """A platform that can exist in one or both timelines."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None
    ):
        """
        Initialize a platform.
        
        Args:
            x: X position
            y: Y position
            width: Platform width
            height: Platform height
            timeline: Which timeline(s) this platform exists in
            color: Optional custom color
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.timeline = timeline
        self._custom_color = color
        self.rect = pygame.Rect(x, y, width, height)

    @property
    def color(self) -> Tuple[int, int, int]:
        """Get the platform color based on timeline.

        Returns:
            Tuple[int, int, int]: RGB color tuple for the platform.
        """
        if self._custom_color:
            return self._custom_color
        if self.timeline == TIMELINE_A:
            return TIMELINE_A_PLATFORM
        elif self.timeline == TIMELINE_B:
            return TIMELINE_B_PLATFORM
        return GRAY

    def update(self, dt: float = 1.0) -> None:
        """Update platform state (for subclasses).

        Args:
            dt: Delta time multiplier for frame-independent updates.
        """
        pass

    def exists_in_timeline(self, timeline: str) -> bool:
        """Check if platform exists in the given timeline.

        Args:
            timeline: The timeline to check (TIMELINE_A, TIMELINE_B, or TIMELINE_BOTH).

        Returns:
            bool: True if the platform exists in the specified timeline.
        """
        return self.timeline == TIMELINE_BOTH or self.timeline == timeline

    def get_rect(self) -> pygame.Rect:
        """Get the collision rectangle.

        Returns:
            pygame.Rect: The platform's collision rectangle.
        """
        return self.rect

    def render(self, surface: pygame.Surface, camera_x: float = 0) -> None:
        """Render the platform.

        Args:
            surface: The pygame surface to render on.
            camera_x: The camera's x offset for scrolling.
        """
        draw_rect = pygame.Rect(
            self.x - camera_x,
            self.y,
            self.width,
            self.height
        )
        pygame.draw.rect(surface, self.color, draw_rect)
        pygame.draw.rect(surface, (0, 0, 0), draw_rect, 2)


class MovingPlatform(Platform):
    """A platform that moves between two points."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None,
        move_range: Tuple[float, float] = (0, 0),
        speed: float = 2.0,
        vertical: bool = False
    ):
        """
        Initialize a moving platform.
        
        Args:
            x: Starting X position
            y: Starting Y position
            width: Platform width
            height: Platform height
            timeline: Which timeline(s) this platform exists in
            color: Optional custom color
            move_range: (min_offset, max_offset) from starting position
            speed: Movement speed
            vertical: If True, moves vertically; otherwise horizontally
        """
        super().__init__(x, y, width, height, timeline, color)
        self.start_x = x
        self.start_y = y
        self.move_range = move_range
        self.speed = speed
        self.vertical = vertical
        self.direction = 1
        self.offset = 0

    def update(self, dt: float = 1.0) -> None:
        """Update platform position.

        Moves the platform along its path and reverses direction at boundaries.

        Args:
            dt: Delta time multiplier for frame-independent updates.
        """
        self.offset += self.speed * self.direction * dt
        
        if self.offset >= self.move_range[1]:
            self.offset = self.move_range[1]
            self.direction = -1
        elif self.offset <= self.move_range[0]:
            self.offset = self.move_range[0]
            self.direction = 1

        if self.vertical:
            self.y = self.start_y + self.offset
        else:
            self.x = self.start_x + self.offset
        
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def get_velocity(self) -> Tuple[float, float]:
        """Get the current velocity of the platform.

        Returns:
            Tuple[float, float]: The (x, y) velocity of the platform.
        """
        if self.vertical:
            return (0, self.speed * self.direction)
        return (self.speed * self.direction, 0)


class DisappearingPlatform(Platform):
    """A platform that disappears after being stood on."""

    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        timeline: str = TIMELINE_BOTH,
        color: Optional[Tuple[int, int, int]] = None,
        disappear_time: float = 60,
        respawn_time: float = 120
    ):
        """
        Initialize a disappearing platform.
        
        Args:
            x: X position
            y: Y position
            width: Platform width
            height: Platform height
            timeline: Which timeline(s) this platform exists in
            color: Optional custom color
            disappear_time: Frames until disappearing after touch
            respawn_time: Frames until respawning
        """
        super().__init__(x, y, width, height, timeline, color)
        self.disappear_time = disappear_time
        self.respawn_time = respawn_time
        self.touched = False
        self.visible = True
        self.timer = 0

    def touch(self) -> None:
        """Called when player touches the platform.

        Triggers the disappearing countdown if the platform is visible
        and hasn't already been touched.
        """
        if not self.touched and self.visible:
            self.touched = True
            self.timer = 0

    def update(self, dt: float = 1.0) -> None:
        """Update platform state.

        Handles the disappearing and respawning timer logic.

        Args:
            dt: Delta time multiplier for frame-independent updates.
        """
        if self.touched and self.visible:
            self.timer += dt
            if self.timer >= self.disappear_time:
                self.visible = False
                self.timer = 0
        elif not self.visible:
            self.timer += dt
            if self.timer >= self.respawn_time:
                self.visible = True
                self.touched = False
                self.timer = 0

    def exists_in_timeline(self, timeline: str) -> bool:
        """Check if platform exists in the given timeline.

        Args:
            timeline: The timeline to check (TIMELINE_A, TIMELINE_B, or TIMELINE_BOTH).

        Returns:
            bool: True if the platform is visible and exists in the specified timeline.
        """
        if not self.visible:
            return False
        return super().exists_in_timeline(timeline)

    def render(self, surface: pygame.Surface, camera_x: float = 0) -> None:
        """Render the platform with transparency when disappearing.

        Args:
            surface: The pygame surface to render on.
            camera_x: The camera's x offset for scrolling.
        """
        if not self.visible:
            return
        
        alpha = 255
        if self.touched:
            progress = self.timer / self.disappear_time
            alpha = int(255 * (1 - progress * 0.5))
        
        draw_rect = pygame.Rect(
            self.x - camera_x,
            self.y,
            self.width,
            self.height
        )
        
        temp_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        color_with_alpha = (*self.color, alpha)
        pygame.draw.rect(temp_surface, color_with_alpha, (0, 0, self.width, self.height))
        pygame.draw.rect(temp_surface, (0, 0, 0, alpha), (0, 0, self.width, self.height), 2)
        surface.blit(temp_surface, (draw_rect.x, draw_rect.y))
