"""Rendering system for the game."""

import pygame
from typing import Optional, Tuple
from src.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    TIMELINE_A, TIMELINE_B,
    TIMELINE_A_COLOR, TIMELINE_B_COLOR,
    WHITE, BLACK, GRAY
)
from src.level import Level
from src.player import Player


class Renderer:
    """Handles all game rendering."""

    def __init__(self, screen: pygame.Surface):
        """
        Initialize the renderer.
        
        Args:
            screen: The main pygame display surface
        """
        self.screen = screen
        self.font: Optional[pygame.font.Font] = None
        self.small_font: Optional[pygame.font.Font] = None
        self._init_fonts()

    def _init_fonts(self) -> None:
        """Initialize fonts for rendering text.

        Initializes pygame font system and creates font objects for
        regular and small text rendering.
        """
        pygame.font.init()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def clear(self, color: Tuple[int, int, int] = (30, 30, 40)) -> None:
        """Clear the screen with a background color.

        Args:
            color: RGB tuple for the background color. Defaults to dark gray.
        """
        self.screen.fill(color)

    def render_background(self, timeline: str, camera_x: float = 0) -> None:
        """
        Render the background with timeline-specific tint.
        
        Args:
            timeline: Current active timeline
            camera_x: Camera x position for parallax
        """
        if timeline == TIMELINE_A:
            bg_color = (20, 30, 50)
        else:
            bg_color = (50, 20, 30)
        
        self.screen.fill(bg_color)
        
        # Simple parallax stars/dots
        for i in range(50):
            x = ((i * 73 + 100) % 2000 - camera_x * 0.2) % SCREEN_WIDTH
            y = (i * 37 + 50) % SCREEN_HEIGHT
            size = (i % 3) + 1
            alpha = 100 + (i % 156)
            pygame.draw.circle(self.screen, (alpha, alpha, alpha), (int(x), int(y)), size)

    def render_level(
        self,
        level: Level,
        active_timeline: str,
        camera_x: float = 0
    ) -> None:
        """
        Render the level with both timelines visible.
        
        Args:
            level: The level to render
            active_timeline: Currently active timeline
            camera_x: Camera x offset
        """
        # Render inactive timeline first (faded)
        if active_timeline == TIMELINE_A:
            level.timeline_b.render(self.screen, camera_x, is_active=False)
            level.timeline_a.render(self.screen, camera_x, is_active=True)
        else:
            level.timeline_a.render(self.screen, camera_x, is_active=False)
            level.timeline_b.render(self.screen, camera_x, is_active=True)
        
        # Render goal
        level.render_goal(self.screen, camera_x)

    def render_player(self, player: Player, camera_x: float = 0) -> None:
        """Render the player on screen.

        Args:
            player: The player object to render.
            camera_x: Camera x offset for scrolling. Defaults to 0.
        """
        player.render(self.screen, camera_x)

    def render_ui(
        self,
        player: Player,
        level_name: str = "",
        show_controls: bool = True
    ) -> None:
        """
        Render the user interface.
        
        Args:
            player: The player object
            level_name: Name of the current level
            show_controls: Whether to show control hints
        """
        # Timeline indicator
        timeline_text = f"Timeline: {player.current_timeline}"
        timeline_color = (100, 150, 255) if player.current_timeline == TIMELINE_A else (255, 100, 150)
        text_surface = self.font.render(timeline_text, True, timeline_color)
        
        # Background for UI
        ui_bg = pygame.Surface((200, 40), pygame.SRCALPHA)
        ui_bg.fill((0, 0, 0, 150))
        self.screen.blit(ui_bg, (10, 10))
        self.screen.blit(text_surface, (20, 15))

        # Level name
        if level_name:
            name_surface = self.small_font.render(level_name, True, WHITE)
            self.screen.blit(name_surface, (SCREEN_WIDTH - name_surface.get_width() - 20, 15))

        # Controls hint
        if show_controls:
            controls = [
                "A/D or ←/→: Move",
                "Space/W/↑: Jump",
                "Shift/Tab: Switch Timeline",
                "R: Restart",
            ]
            y = SCREEN_HEIGHT - 20 - len(controls) * 20
            for control in controls:
                control_surface = self.small_font.render(control, True, GRAY)
                self.screen.blit(control_surface, (10, y))
                y += 20

    def render_game_over(self) -> None:
        """Render the game over screen.

        Displays a semi-transparent overlay with "Game Over" text
        and instructions to restart.
        """
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        text = self.font.render("Game Over", True, (255, 50, 50))
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(text, text_rect)
        
        restart_text = self.small_font.render("Press R to Restart", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(restart_text, restart_rect)

    def render_victory(self) -> None:
        """Render the victory screen.

        Displays a semi-transparent overlay with "Level Complete!" text
        and instructions to play again.
        """
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        text = self.font.render("Level Complete!", True, (50, 255, 50))
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(text, text_rect)
        
        restart_text = self.small_font.render("Press R to Play Again", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(restart_text, restart_rect)

    def render_pause(self) -> None:
        """Render the pause screen.

        Displays a semi-transparent overlay with "PAUSED" text
        and instructions to resume.
        """
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        text = self.font.render("PAUSED", True, WHITE)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(text, text_rect)
        
        resume_text = self.small_font.render("Press ESC to Resume", True, GRAY)
        resume_rect = resume_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        self.screen.blit(resume_text, resume_rect)

    def render_title_screen(self) -> None:
        """Render the title screen.

        Displays the game title, subtitle with game description,
        and a prompt to start the game.
        """
        self.clear((20, 20, 30))
        
        # Title
        title_text = "TIME SPLIT JUMPER"
        title_surface = pygame.font.Font(None, 72).render(title_text, True, WHITE)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title_surface, title_rect)
        
        # Subtitle
        subtitle = "Navigate through two timelines to reach the goal!"
        subtitle_surface = self.small_font.render(subtitle, True, GRAY)
        subtitle_rect = subtitle_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 50))
        self.screen.blit(subtitle_surface, subtitle_rect)
        
        # Start prompt
        start_text = "Press SPACE to Start"
        start_surface = self.font.render(start_text, True, (100, 200, 100))
        start_rect = start_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(start_surface, start_rect)

    def flip(self) -> None:
        """Update the display.

        Flips the display buffer to show all rendered content.
        Should be called once per frame after all rendering is complete.
        """
        pygame.display.flip()
