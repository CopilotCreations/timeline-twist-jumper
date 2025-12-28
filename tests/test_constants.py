"""Unit tests for constants module."""

import pytest
from src import constants


class TestConstants:
    """Test constants values."""

    def test_screen_dimensions(self):
        """Test screen dimension constants."""
        assert constants.SCREEN_WIDTH == 1280
        assert constants.SCREEN_HEIGHT == 720
        assert constants.FPS == 60

    def test_physics_constants(self):
        """Test physics constants."""
        assert constants.GRAVITY > 0
        assert constants.MAX_FALL_SPEED > 0
        assert constants.PLAYER_SPEED > 0
        assert constants.JUMP_STRENGTH < 0  # Negative for upward movement

    def test_color_tuples(self):
        """Test color constants are valid RGB tuples."""
        colors = [
            constants.WHITE, constants.BLACK, constants.RED,
            constants.GREEN, constants.BLUE, constants.YELLOW,
            constants.PURPLE, constants.CYAN, constants.ORANGE,
            constants.GRAY, constants.DARK_GRAY
        ]
        for color in colors:
            assert isinstance(color, tuple)
            assert len(color) == 3
            assert all(0 <= c <= 255 for c in color)

    def test_timeline_colors(self):
        """Test timeline color constants."""
        assert len(constants.TIMELINE_A_COLOR) == 4  # RGBA
        assert len(constants.TIMELINE_B_COLOR) == 4  # RGBA
        assert len(constants.TIMELINE_A_PLATFORM) == 3  # RGB
        assert len(constants.TIMELINE_B_PLATFORM) == 3  # RGB

    def test_player_settings(self):
        """Test player setting constants."""
        assert constants.PLAYER_WIDTH > 0
        assert constants.PLAYER_HEIGHT > 0
        assert isinstance(constants.PLAYER_COLOR, tuple)

    def test_timeline_identifiers(self):
        """Test timeline identifier constants."""
        assert constants.TIMELINE_A == "A"
        assert constants.TIMELINE_B == "B"
        assert constants.TIMELINE_BOTH == "BOTH"

    def test_platform_settings(self):
        """Test platform setting constants."""
        assert constants.PLATFORM_HEIGHT > 0

    def test_enemy_settings(self):
        """Test enemy setting constants."""
        assert constants.ENEMY_WIDTH > 0
        assert constants.ENEMY_HEIGHT > 0
        assert constants.ENEMY_SPEED > 0
