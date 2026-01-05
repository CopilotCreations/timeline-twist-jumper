"""Player class with movement, jumping, and timeline switching."""

import pygame
from typing import Optional, Tuple, List
from src.constants import (
    PLAYER_WIDTH, PLAYER_HEIGHT, PLAYER_COLOR,
    PLAYER_SPEED, JUMP_STRENGTH, GRAVITY, MAX_FALL_SPEED,
    TIMELINE_A, TIMELINE_B, SCREEN_HEIGHT
)
from src.timeline import Timeline
from src.platforms import Platform, MovingPlatform


class Player:
    """Player class with position, velocity, and timeline state."""

    def __init__(self, x: float, y: float):
        """
        Initialize the player.
        
        Args:
            x: Starting x position
            y: Starting y position
        """
        self.x = x
        self.y = y
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.on_ground = False
        self.current_timeline = TIMELINE_A
        self.facing_right = True
        self.alive = True
        self.color = PLAYER_COLOR
        self.jump_cooldown = 0
        self.standing_platform: Optional[Platform] = None

    @property
    def rect(self) -> pygame.Rect:
        """Get the player's collision rectangle.

        Returns:
            pygame.Rect: A rectangle representing the player's collision bounds.
        """
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self, direction: int) -> None:
        """
        Move the player horizontally.
        
        Args:
            direction: -1 for left, 0 for none, 1 for right
        """
        self.velocity_x = direction * PLAYER_SPEED
        if direction != 0:
            self.facing_right = direction > 0

    def jump(self) -> bool:
        """
        Make the player jump if on ground.
        
        Returns:
            True if jump was successful
        """
        if self.on_ground and self.jump_cooldown <= 0:
            self.velocity_y = JUMP_STRENGTH
            self.on_ground = False
            self.jump_cooldown = 10
            self.standing_platform = None
            return True
        return False

    def switch_timeline(self) -> str:
        """
        Switch to the other timeline.
        
        Returns:
            The new timeline identifier
        """
        if self.current_timeline == TIMELINE_A:
            self.current_timeline = TIMELINE_B
        else:
            self.current_timeline = TIMELINE_A
        return self.current_timeline

    def apply_gravity(self, dt: float = 1.0) -> None:
        """Apply gravity to the player.

        Args:
            dt: Delta time multiplier for frame-independent physics.
        """
        if not self.on_ground:
            self.velocity_y += GRAVITY * dt
            if self.velocity_y > MAX_FALL_SPEED:
                self.velocity_y = MAX_FALL_SPEED

    def update(
        self,
        timeline: Timeline,
        level_width: float,
        dt: float = 1.0
    ) -> None:
        """
        Update player position and handle collisions.
        
        Args:
            timeline: The active timeline for collision detection
            level_width: Maximum x position (level boundary)
            dt: Delta time multiplier
        """
        if not self.alive:
            return

        if self.jump_cooldown > 0:
            self.jump_cooldown -= dt

        # Apply platform velocity if standing on a moving platform
        if self.standing_platform and isinstance(self.standing_platform, MovingPlatform):
            plat_vel = self.standing_platform.get_velocity()
            self.x += plat_vel[0] * dt

        # Apply gravity
        self.apply_gravity(dt)

        # Horizontal movement
        new_x = self.x + self.velocity_x * dt
        new_x = max(0, min(new_x, level_width - self.width))
        
        # Check horizontal collision
        test_rect = pygame.Rect(new_x, self.y, self.width, self.height)
        h_collision = timeline.check_platform_collision(test_rect)
        
        if h_collision:
            if self.velocity_x > 0:
                new_x = h_collision.x - self.width
            elif self.velocity_x < 0:
                new_x = h_collision.x + h_collision.width
        
        self.x = new_x

        # Vertical movement
        new_y = self.y + self.velocity_y * dt
        
        # Check vertical collision
        test_rect = pygame.Rect(self.x, new_y, self.width, self.height)
        v_collision = timeline.check_platform_collision(test_rect)
        
        self.on_ground = False
        self.standing_platform = None
        
        if v_collision:
            if self.velocity_y > 0:
                new_y = v_collision.y - self.height
                self.on_ground = True
                self.standing_platform = v_collision
                self.velocity_y = 0
            elif self.velocity_y < 0:
                new_y = v_collision.y + v_collision.height
                self.velocity_y = 0
        
        self.y = new_y

        # Check for falling off screen
        if self.y > SCREEN_HEIGHT + 100:
            self.die()

        # Check enemy collision
        enemy = timeline.check_enemy_collision(self.rect)
        if enemy:
            self.die()

    def die(self) -> None:
        """Kill the player.

        Sets the player's alive status to False, preventing further updates
        and rendering until respawn is called.
        """
        self.alive = False

    def respawn(self, x: float, y: float) -> None:
        """
        Respawn the player at a position.
        
        Args:
            x: New x position
            y: New y position
        """
        self.x = x
        self.y = y
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        self.alive = True
        self.current_timeline = TIMELINE_A

    def render(self, surface: pygame.Surface, camera_x: float = 0) -> None:
        """
        Render the player.
        
        Args:
            surface: The surface to render to
            camera_x: Camera x offset for scrolling
        """
        if not self.alive:
            return

        draw_x = self.x - camera_x
        draw_y = self.y

        # Body
        body_rect = pygame.Rect(draw_x, draw_y, self.width, self.height)
        pygame.draw.rect(surface, self.color, body_rect)
        pygame.draw.rect(surface, (0, 0, 0), body_rect, 2)

        # Eyes
        eye_y = draw_y + self.height // 4
        if self.facing_right:
            eye_x = draw_x + self.width * 0.6
        else:
            eye_x = draw_x + self.width * 0.2
        
        pygame.draw.circle(surface, (255, 255, 255), (int(eye_x), int(eye_y)), 6)
        pygame.draw.circle(surface, (0, 0, 0), (int(eye_x + (2 if self.facing_right else -2)), int(eye_y)), 3)

        # Timeline indicator
        indicator_color = (100, 150, 255) if self.current_timeline == TIMELINE_A else (255, 100, 150)
        indicator_rect = pygame.Rect(draw_x + 4, draw_y + 4, 8, 8)
        pygame.draw.rect(surface, indicator_color, indicator_rect)
