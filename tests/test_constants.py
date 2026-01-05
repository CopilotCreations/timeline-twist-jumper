"""Unit tests for constants module."""

import pytest
from src import constants


class TestConstants:
    """Test constants values."""

    def test_screen_dimensions(self):
        """Test screen dimension constants.

        Verifies that SCREEN_WIDTH, SCREEN_HEIGHT, and FPS are set to
        their expected default values.
        """
        assert constants.SCREEN_WIDTH == 1280
        assert constants.SCREEN_HEIGHT == 720
        assert constants.FPS == 60

    def test_physics_constants(self):
        """Test physics constants.

        Verifies that physics-related constants have valid values:
        GRAVITY, MAX_FALL_SPEED, and PLAYER_SPEED should be positive,
        while JUMP_STRENGTH should be negative (upward movement).
        """
        assert constants.GRAVITY > 0
        assert constants.MAX_FALL_SPEED > 0
        assert constants.PLAYER_SPEED > 0
        assert constants.JUMP_STRENGTH < 0  # Negative for upward movement

    def test_color_tuples(self):
        """Test color constants are valid RGB tuples.

        Verifies that all color constants are 3-element tuples with
        values in the valid RGB range (0-255).
        """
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
        """Test timeline color constants.

        Verifies that timeline overlay colors are RGBA (4 elements) and
        platform colors are RGB (3 elements).
        """
        assert len(constants.TIMELINE_A_COLOR) == 4  # RGBA
        assert len(constants.TIMELINE_B_COLOR) == 4  # RGBA
        assert len(constants.TIMELINE_A_PLATFORM) == 3  # RGB
        assert len(constants.TIMELINE_B_PLATFORM) == 3  # RGB

    def test_player_settings(self):
        """Test player setting constants.

        Verifies that player dimensions are positive and PLAYER_COLOR
        is a valid tuple.
        """
        assert constants.PLAYER_WIDTH > 0
        assert constants.PLAYER_HEIGHT > 0
        assert isinstance(constants.PLAYER_COLOR, tuple)

    def test_timeline_identifiers(self):
        """Test timeline identifier constants.

        Verifies that timeline identifiers have the expected string values
        for TIMELINE_A, TIMELINE_B, and TIMELINE_BOTH.
        """
        assert constants.TIMELINE_A == "A"
        assert constants.TIMELINE_B == "B"
        assert constants.TIMELINE_BOTH == "BOTH"

    def test_platform_settings(self):
        """Test platform setting constants.

        Verifies that PLATFORM_HEIGHT is a positive value.
        """
        assert constants.PLATFORM_HEIGHT > 0

    def test_enemy_settings(self):
        """Test enemy setting constants.

        Verifies that enemy dimensions and speed are positive values.
        """
        assert constants.ENEMY_WIDTH > 0
        assert constants.ENEMY_HEIGHT > 0
        assert constants.ENEMY_SPEED > 0
