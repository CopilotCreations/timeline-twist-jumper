"""Timeline class representing a distinct version of the level."""

import pygame
from typing import List, Optional, Tuple
from src.constants import (
    TIMELINE_A, TIMELINE_B, TIMELINE_BOTH,
    TIMELINE_A_COLOR, TIMELINE_B_COLOR
)
from src.platforms import Platform, MovingPlatform, DisappearingPlatform
from src.enemies import Enemy


class Timeline:
    """Represents a distinct version of the level with its own platforms and hazards."""

    def __init__(self, name: str):
        """
        Initialize a timeline.
        
        Args:
            name: Timeline identifier (TIMELINE_A or TIMELINE_B)
        """
        self.name = name
        self.platforms: List[Platform] = []
        self.enemies: List[Enemy] = []
        self.active = name == TIMELINE_A

    @property
    def tint_color(self) -> Tuple[int, int, int, int]:
        """Get the tint color for this timeline.

        Returns:
            Tuple[int, int, int, int]: RGBA color tuple for the timeline tint.
        """
        if self.name == TIMELINE_A:
            return TIMELINE_A_COLOR
        return TIMELINE_B_COLOR

    def add_platform(self, platform: Platform) -> None:
        """Add a platform to this timeline.

        Args:
            platform: The platform to add to this timeline.
        """
        self.platforms.append(platform)

    def add_enemy(self, enemy: Enemy) -> None:
        """Add an enemy to this timeline.

        Args:
            enemy: The enemy to add to this timeline.
        """
        self.enemies.append(enemy)

    def get_active_platforms(self) -> List[Platform]:
        """Get all platforms that exist in this timeline.

        Returns:
            List[Platform]: List of platforms that exist in this timeline.
        """
        return [p for p in self.platforms if p.exists_in_timeline(self.name)]

    def get_active_enemies(self) -> List[Enemy]:
        """Get all enemies that exist in this timeline.

        Returns:
            List[Enemy]: List of enemies that exist in this timeline.
        """
        return [e for e in self.enemies if e.exists_in_timeline(self.name)]

    def update(self, dt: float = 1.0) -> None:
        """Update all objects in the timeline.

        Args:
            dt: Delta time multiplier for frame-independent updates.
                Defaults to 1.0.
        """
        for platform in self.platforms:
            platform.update(dt)
        for enemy in self.enemies:
            enemy.update(dt)

    def check_platform_collision(
        self,
        rect: pygame.Rect
    ) -> Optional[Platform]:
        """
        Check if a rect collides with any platform in this timeline.
        
        Args:
            rect: The rectangle to check collision for
            
        Returns:
            The colliding platform or None
        """
        for platform in self.get_active_platforms():
            if rect.colliderect(platform.get_rect()):
                return platform
        return None

    def check_enemy_collision(
        self,
        rect: pygame.Rect
    ) -> Optional[Enemy]:
        """
        Check if a rect collides with any enemy in this timeline.
        
        Args:
            rect: The rectangle to check collision for
            
        Returns:
            The colliding enemy or None
        """
        for enemy in self.get_active_enemies():
            if rect.colliderect(enemy.get_rect()):
                return enemy
        return None

    def get_platforms_at_y(
        self,
        y: float,
        margin: float = 5
    ) -> List[Platform]:
        """Get platforms at approximately the given y position.

        Args:
            y: The y position to search for platforms.
            margin: The tolerance for matching y positions. Defaults to 5.

        Returns:
            List[Platform]: List of platforms within the margin of the y position.
        """
        return [
            p for p in self.get_active_platforms()
            if abs(p.y - y) < margin
        ]

    def render(
        self,
        surface: pygame.Surface,
        camera_x: float = 0,
        is_active: bool = True
    ) -> None:
        """
        Render all objects in this timeline.
        
        Args:
            surface: The surface to render to
            camera_x: Camera x offset for scrolling
            is_active: Whether this is the active timeline
        """
        alpha = 255 if is_active else 100
        
        for platform in self.platforms:
            if platform.exists_in_timeline(self.name) or platform.timeline == TIMELINE_BOTH:
                self._render_with_alpha(platform, surface, camera_x, alpha)
        
        for enemy in self.enemies:
            if enemy.exists_in_timeline(self.name) or enemy.timeline == TIMELINE_BOTH:
                self._render_with_alpha(enemy, surface, camera_x, alpha)

    def _render_with_alpha(
        self,
        obj,
        surface: pygame.Surface,
        camera_x: float,
        alpha: int
    ) -> None:
        """Render an object with transparency.

        Args:
            obj: The object to render (must have a render method).
            surface: The pygame surface to render to.
            camera_x: Camera x offset for scrolling.
            alpha: Transparency level (0-255).
        """
        if alpha >= 255:
            obj.render(surface, camera_x)
        else:
            temp_surface = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
            obj.render(temp_surface, camera_x)
            temp_surface.set_alpha(alpha)
            surface.blit(temp_surface, (0, 0))

    def clear(self) -> None:
        """Remove all objects from this timeline.

        Clears both the platforms and enemies lists.
        """
        self.platforms.clear()
        self.enemies.clear()
