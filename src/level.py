"""Level management and loading."""

import pygame
from typing import Tuple, Optional, List, Dict, Any
from src.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    TIMELINE_A, TIMELINE_B, TIMELINE_BOTH,
    PLATFORM_HEIGHT, GREEN, YELLOW
)
from src.timeline import Timeline
from src.platforms import Platform, MovingPlatform, DisappearingPlatform
from src.enemies import Enemy, PatrolEnemy, JumpingEnemy, StationaryHazard


class Level:
    """Handles loading and linking timelines for a level."""

    def __init__(self, width: float, height: float):
        """
        Initialize a level.
        
        Args:
            width: Level width in pixels
            height: Level height in pixels
        """
        self.width = width
        self.height = height
        self.timeline_a = Timeline(TIMELINE_A)
        self.timeline_b = Timeline(TIMELINE_B)
        self.spawn_point = (100, 500)
        self.goal_rect: Optional[pygame.Rect] = None
        self.camera_x = 0
        self.name = "Untitled Level"

    def get_active_timeline(self, timeline_name: str) -> Timeline:
        """Get the timeline object by name.

        Args:
            timeline_name: The name identifier of the timeline to retrieve.

        Returns:
            The Timeline object matching the given name. Returns timeline_b
            if the name doesn't match TIMELINE_A.
        """
        if timeline_name == TIMELINE_A:
            return self.timeline_a
        return self.timeline_b

    def get_both_timelines(self) -> Tuple[Timeline, Timeline]:
        """Get both timelines.

        Returns:
            A tuple containing (timeline_a, timeline_b).
        """
        return self.timeline_a, self.timeline_b

    def set_spawn_point(self, x: float, y: float) -> None:
        """Set the player spawn point.

        Args:
            x: The x-coordinate of the spawn point.
            y: The y-coordinate of the spawn point.
        """
        self.spawn_point = (x, y)

    def set_goal(self, x: float, y: float, width: float = 50, height: float = 100) -> None:
        """Set the level goal area.

        Args:
            x: The x-coordinate of the goal area.
            y: The y-coordinate of the goal area.
            width: The width of the goal area in pixels. Defaults to 50.
            height: The height of the goal area in pixels. Defaults to 100.
        """
        self.goal_rect = pygame.Rect(x, y, width, height)

    def check_goal(self, player_rect: pygame.Rect) -> bool:
        """Check if player has reached the goal.

        Args:
            player_rect: The player's collision rectangle.

        Returns:
            True if the player is colliding with the goal area, False otherwise.
        """
        if self.goal_rect:
            return player_rect.colliderect(self.goal_rect)
        return False

    def update(self, dt: float = 1.0) -> None:
        """Update all level objects.

        Args:
            dt: Delta time multiplier for frame-independent updates.
                Defaults to 1.0.
        """
        self.timeline_a.update(dt)
        self.timeline_b.update(dt)

    def update_camera(self, player_x: float, margin: float = 400) -> None:
        """
        Update camera position to follow player.
        
        Args:
            player_x: Player's x position
            margin: Distance from screen edge before scrolling
        """
        screen_x = player_x - self.camera_x
        
        if screen_x > SCREEN_WIDTH - margin:
            self.camera_x = player_x - (SCREEN_WIDTH - margin)
        elif screen_x < margin:
            self.camera_x = player_x - margin
        
        self.camera_x = max(0, min(self.camera_x, self.width - SCREEN_WIDTH))

    def render_goal(self, surface: pygame.Surface, camera_x: float = 0) -> None:
        """Render the goal area.

        Draws a flag pole with a yellow flag to indicate the goal position.

        Args:
            surface: The pygame surface to render onto.
            camera_x: The camera's x offset for scrolling. Defaults to 0.
        """
        if not self.goal_rect:
            return
        
        draw_rect = pygame.Rect(
            self.goal_rect.x - camera_x,
            self.goal_rect.y,
            self.goal_rect.width,
            self.goal_rect.height
        )
        
        # Draw flag pole
        pole_rect = pygame.Rect(draw_rect.x + draw_rect.width // 2 - 3, draw_rect.y, 6, draw_rect.height)
        pygame.draw.rect(surface, (139, 69, 19), pole_rect)
        
        # Draw flag
        flag_points = [
            (draw_rect.x + draw_rect.width // 2, draw_rect.y),
            (draw_rect.x + draw_rect.width // 2 + 40, draw_rect.y + 20),
            (draw_rect.x + draw_rect.width // 2, draw_rect.y + 40),
        ]
        pygame.draw.polygon(surface, YELLOW, flag_points)
        pygame.draw.polygon(surface, (0, 0, 0), flag_points, 2)


class LevelLoader:
    """Factory for creating predefined levels."""

    @staticmethod
    def create_demo_level() -> Level:
        """Create a demonstration level with timeline mechanics.

        Creates a level featuring ground platforms, timeline-specific platforms,
        moving platforms, disappearing platforms, and various enemy types to
        showcase the game's mechanics.

        Returns:
            A fully configured Level instance with demo content.
        """
        level = Level(3000, SCREEN_HEIGHT)
        level.name = "Demo Level"
        level.set_spawn_point(100, 400)
        level.set_goal(2800, SCREEN_HEIGHT - 150)

        # Ground platforms (exist in both timelines)
        ground_sections = [
            (0, SCREEN_HEIGHT - 50, 500, 50),
            (600, SCREEN_HEIGHT - 50, 400, 50),
            (1100, SCREEN_HEIGHT - 50, 400, 50),
            (1600, SCREEN_HEIGHT - 50, 300, 50),
            (2000, SCREEN_HEIGHT - 50, 400, 50),
            (2500, SCREEN_HEIGHT - 50, 500, 50),
        ]
        
        for x, y, w, h in ground_sections:
            platform = Platform(x, y, w, h, TIMELINE_BOTH)
            level.timeline_a.add_platform(platform)
            level.timeline_b.add_platform(platform)

        # Timeline A only platforms (blue)
        timeline_a_platforms = [
            (500, SCREEN_HEIGHT - 150, 150, PLATFORM_HEIGHT),
            (800, SCREEN_HEIGHT - 250, 150, PLATFORM_HEIGHT),
            (1500, SCREEN_HEIGHT - 200, 150, PLATFORM_HEIGHT),
            (2400, SCREEN_HEIGHT - 150, 100, PLATFORM_HEIGHT),
        ]
        
        for x, y, w, h in timeline_a_platforms:
            level.timeline_a.add_platform(Platform(x, y, w, h, TIMELINE_A))

        # Timeline B only platforms (red)
        timeline_b_platforms = [
            (550, SCREEN_HEIGHT - 200, 150, PLATFORM_HEIGHT),
            (1000, SCREEN_HEIGHT - 180, 150, PLATFORM_HEIGHT),
            (1850, SCREEN_HEIGHT - 200, 150, PLATFORM_HEIGHT),
            (2300, SCREEN_HEIGHT - 250, 200, PLATFORM_HEIGHT),
        ]
        
        for x, y, w, h in timeline_b_platforms:
            level.timeline_b.add_platform(Platform(x, y, w, h, TIMELINE_B))

        # Moving platform (both timelines)
        moving = MovingPlatform(
            1200, SCREEN_HEIGHT - 300, 100, PLATFORM_HEIGHT,
            TIMELINE_BOTH, None, (-50, 150), 2.0, False
        )
        level.timeline_a.add_platform(moving)
        level.timeline_b.add_platform(moving)

        # Disappearing platform (Timeline A only)
        disappearing = DisappearingPlatform(
            700, SCREEN_HEIGHT - 350, 100, PLATFORM_HEIGHT,
            TIMELINE_A, None, 45, 120
        )
        level.timeline_a.add_platform(disappearing)

        # Enemies
        patrol_enemy = PatrolEnemy(
            300, SCREEN_HEIGHT - 82, 32, 32,
            TIMELINE_BOTH, None, (-50, 100), 1.5
        )
        level.timeline_a.add_enemy(patrol_enemy)
        level.timeline_b.add_enemy(patrol_enemy)

        # Timeline-specific enemies
        level.timeline_a.add_enemy(PatrolEnemy(
            1150, SCREEN_HEIGHT - 82, 32, 32,
            TIMELINE_A, None, (-30, 80), 2.0
        ))
        
        level.timeline_b.add_enemy(JumpingEnemy(
            900, SCREEN_HEIGHT - 82, 32, 32,
            TIMELINE_B, None, 80, 2.5
        ))

        # Hazards
        level.timeline_a.add_enemy(StationaryHazard(
            1700, SCREEN_HEIGHT - 66, 64, 16, TIMELINE_A
        ))
        
        level.timeline_b.add_enemy(StationaryHazard(
            2100, SCREEN_HEIGHT - 66, 64, 16, TIMELINE_B
        ))

        return level

    @staticmethod
    def create_tutorial_level() -> Level:
        """Create a simple tutorial level.

        Creates a beginner-friendly level with full ground coverage and a
        simple platform progression to teach timeline switching mechanics.

        Returns:
            A fully configured Level instance with tutorial content.
        """
        level = Level(1500, SCREEN_HEIGHT)
        level.name = "Tutorial"
        level.set_spawn_point(100, 400)
        level.set_goal(1350, SCREEN_HEIGHT - 150)

        # Full ground
        ground = Platform(0, SCREEN_HEIGHT - 50, 1500, 50, TIMELINE_BOTH)
        level.timeline_a.add_platform(ground)
        level.timeline_b.add_platform(ground)

        # Simple platform progression
        level.timeline_a.add_platform(Platform(300, SCREEN_HEIGHT - 150, 100, PLATFORM_HEIGHT, TIMELINE_A))
        level.timeline_b.add_platform(Platform(500, SCREEN_HEIGHT - 200, 100, PLATFORM_HEIGHT, TIMELINE_B))
        level.timeline_a.add_platform(Platform(700, SCREEN_HEIGHT - 150, 100, PLATFORM_HEIGHT, TIMELINE_A))
        level.timeline_b.add_platform(Platform(900, SCREEN_HEIGHT - 200, 100, PLATFORM_HEIGHT, TIMELINE_B))
        level.timeline_a.add_platform(Platform(1100, SCREEN_HEIGHT - 150, 100, PLATFORM_HEIGHT, TIMELINE_BOTH))
        level.timeline_b.add_platform(Platform(1100, SCREEN_HEIGHT - 150, 100, PLATFORM_HEIGHT, TIMELINE_BOTH))

        return level
