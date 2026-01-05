"""Unit tests for renderer module."""

import pytest
import pygame
from src.renderer import Renderer
from src.player import Player
from src.level import Level, LevelLoader
from src.constants import TIMELINE_A, TIMELINE_B, SCREEN_WIDTH, SCREEN_HEIGHT


class TestRenderer:
    """Test Renderer class."""

    @pytest.fixture
    def renderer(self, mock_surface):
        """Create a Renderer instance for testing.

        Args:
            mock_surface: A mock pygame surface fixture.

        Returns:
            Renderer: A configured Renderer instance.
        """
        return Renderer(mock_surface)

    def test_initialization(self, renderer):
        """Test renderer initializes correctly.

        Args:
            renderer: The Renderer fixture instance.
        """
        assert renderer.screen is not None
        assert renderer.font is not None
        assert renderer.small_font is not None

    def test_clear(self, renderer):
        """Test clear fills screen with color.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.clear((50, 50, 50))
        # Should not crash

    def test_clear_default_color(self, renderer):
        """Test clear with default color.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.clear()
        # Should not crash

    def test_render_background_timeline_a(self, renderer):
        """Test rendering background for Timeline A.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.render_background(TIMELINE_A, camera_x=0)
        # Should not crash

    def test_render_background_timeline_b(self, renderer):
        """Test rendering background for Timeline B.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.render_background(TIMELINE_B, camera_x=100)
        # Should not crash

    def test_render_level(self, renderer):
        """Test rendering a level.

        Args:
            renderer: The Renderer fixture instance.
        """
        level = LevelLoader.create_tutorial_level()
        renderer.render_level(level, TIMELINE_A, camera_x=0)
        renderer.render_level(level, TIMELINE_B, camera_x=0)
        # Should not crash

    def test_render_player(self, renderer):
        """Test rendering a player.

        Args:
            renderer: The Renderer fixture instance.
        """
        player = Player(100, 100)
        renderer.render_player(player, camera_x=0)
        renderer.render_player(player, camera_x=50)
        # Should not crash

    def test_render_ui(self, renderer):
        """Test rendering UI.

        Args:
            renderer: The Renderer fixture instance.
        """
        player = Player(100, 100)
        renderer.render_ui(player, level_name="Test Level", show_controls=True)
        renderer.render_ui(player, level_name="", show_controls=False)
        # Should not crash

    def test_render_ui_timeline_b(self, renderer):
        """Test rendering UI with Timeline B.

        Args:
            renderer: The Renderer fixture instance.
        """
        player = Player(100, 100)
        player.current_timeline = TIMELINE_B
        renderer.render_ui(player)
        # Should not crash

    def test_render_game_over(self, renderer):
        """Test rendering game over screen.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.render_game_over()
        # Should not crash

    def test_render_victory(self, renderer):
        """Test rendering victory screen.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.render_victory()
        # Should not crash

    def test_render_pause(self, renderer):
        """Test rendering pause screen.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.render_pause()
        # Should not crash

    def test_render_title_screen(self, renderer):
        """Test rendering title screen.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.render_title_screen()
        # Should not crash

    def test_flip(self, renderer):
        """Test display flip.

        Args:
            renderer: The Renderer fixture instance.
        """
        renderer.flip()
        # Should not crash
