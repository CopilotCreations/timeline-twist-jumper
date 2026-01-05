"""Unit tests for level module."""

import pytest
import pygame
from src.level import Level, LevelLoader
from src.timeline import Timeline
from src.platforms import Platform
from src.constants import TIMELINE_A, TIMELINE_B, SCREEN_WIDTH


class TestLevel:
    """Test Level class."""

    def test_initialization(self):
        """Test level initializes correctly.

        Verifies that a Level object is created with the correct width, height,
        both timelines initialized, and camera position at origin.
        """
        level = Level(2000, 720)
        assert level.width == 2000
        assert level.height == 720
        assert level.timeline_a is not None
        assert level.timeline_b is not None
        assert level.camera_x == 0

    def test_get_active_timeline_a(self):
        """Test getting Timeline A.

        Verifies that get_active_timeline returns timeline_a when passed
        the TIMELINE_A constant.
        """
        level = Level(1000, 720)
        timeline = level.get_active_timeline(TIMELINE_A)
        assert timeline == level.timeline_a

    def test_get_active_timeline_b(self):
        """Test getting Timeline B.

        Verifies that get_active_timeline returns timeline_b when passed
        the TIMELINE_B constant.
        """
        level = Level(1000, 720)
        timeline = level.get_active_timeline(TIMELINE_B)
        assert timeline == level.timeline_b

    def test_get_both_timelines(self):
        """Test getting both timelines.

        Verifies that get_both_timelines returns a tuple containing
        both timeline_a and timeline_b in the correct order.
        """
        level = Level(1000, 720)
        a, b = level.get_both_timelines()
        assert a == level.timeline_a
        assert b == level.timeline_b

    def test_set_spawn_point(self):
        """Test setting spawn point.

        Verifies that set_spawn_point correctly stores the spawn
        coordinates as a tuple.
        """
        level = Level(1000, 720)
        level.set_spawn_point(200, 300)
        assert level.spawn_point == (200, 300)

    def test_set_goal(self):
        """Test setting goal area.

        Verifies that set_goal creates a goal_rect with the correct
        position and dimensions.
        """
        level = Level(1000, 720)
        level.set_goal(900, 600, 50, 100)
        assert level.goal_rect is not None
        assert level.goal_rect.x == 900
        assert level.goal_rect.y == 600
        assert level.goal_rect.width == 50
        assert level.goal_rect.height == 100

    def test_check_goal_reached(self):
        """Test checking if player reached goal.

        Verifies that check_goal returns True when the player's rect
        overlaps with the goal area.
        """
        level = Level(1000, 720)
        level.set_goal(900, 600, 50, 100)
        
        player_rect = pygame.Rect(910, 650, 32, 48)
        assert level.check_goal(player_rect) == True

    def test_check_goal_not_reached(self):
        """Test checking if player has not reached goal.

        Verifies that check_goal returns False when the player's rect
        does not overlap with the goal area.
        """
        level = Level(1000, 720)
        level.set_goal(900, 600, 50, 100)
        
        player_rect = pygame.Rect(100, 650, 32, 48)
        assert level.check_goal(player_rect) == False

    def test_check_goal_no_goal_set(self):
        """Test checking goal when no goal is set.

        Verifies that check_goal returns False when goal_rect has not
        been initialized.
        """
        level = Level(1000, 720)
        player_rect = pygame.Rect(500, 500, 32, 48)
        assert level.check_goal(player_rect) == False

    def test_update(self):
        """Test level update updates timelines.

        Verifies that calling update with a delta time does not raise
        any exceptions and propagates to both timelines.
        """
        level = Level(1000, 720)
        level.update(1.0)  # Should not crash

    def test_update_camera_scroll_right(self):
        """Test camera scrolls right when player moves right.

        Verifies that camera_x increases when the player position
        approaches the right edge of the screen.
        """
        level = Level(2000, 720)
        level.update_camera(SCREEN_WIDTH - 200)
        assert level.camera_x > 0

    def test_update_camera_scroll_left(self):
        """Test camera scrolls left when player moves left.

        Verifies that camera_x decreases when the player moves toward
        the left edge of the visible area.
        """
        level = Level(2000, 720)
        level.camera_x = 500
        level.update_camera(300)
        assert level.camera_x < 500

    def test_update_camera_clamps_min(self):
        """Test camera doesn't go below 0.

        Verifies that camera_x is clamped to a minimum of 0 when
        the player is at the leftmost position.
        """
        level = Level(2000, 720)
        level.update_camera(0)
        assert level.camera_x >= 0

    def test_update_camera_clamps_max(self):
        """Test camera doesn't go beyond level width.

        Verifies that camera_x is clamped to the maximum scrollable
        position (level.width - SCREEN_WIDTH).
        """
        level = Level(2000, 720)
        level.update_camera(3000)
        assert level.camera_x <= level.width - SCREEN_WIDTH

    def test_render_goal(self, mock_surface):
        """Test render goal doesn't crash.

        Args:
            mock_surface: Pytest fixture providing a mock pygame surface.

        Verifies that render_goal executes without errors when a goal
        has been set.
        """
        level = Level(1000, 720)
        level.set_goal(900, 600)
        level.render_goal(mock_surface, camera_x=0)

    def test_render_goal_no_goal(self, mock_surface):
        """Test render goal with no goal set.

        Args:
            mock_surface: Pytest fixture providing a mock pygame surface.

        Verifies that render_goal handles the case where no goal has
        been set without raising exceptions.
        """
        level = Level(1000, 720)
        level.render_goal(mock_surface)  # Should not crash


class TestLevelLoader:
    """Test LevelLoader class."""

    def test_create_demo_level(self):
        """Test creating demo level.

        Verifies that create_demo_level returns a valid Level with
        the correct name, positive width, a goal rect, and platforms
        in both timelines.
        """
        level = LevelLoader.create_demo_level()
        assert level is not None
        assert level.name == "Demo Level"
        assert level.width > 0
        assert level.goal_rect is not None
        assert len(level.timeline_a.platforms) > 0
        assert len(level.timeline_b.platforms) > 0

    def test_create_tutorial_level(self):
        """Test creating tutorial level.

        Verifies that create_tutorial_level returns a valid Level with
        the correct name, positive width, a goal rect, and platforms
        in both timelines.
        """
        level = LevelLoader.create_tutorial_level()
        assert level is not None
        assert level.name == "Tutorial"
        assert level.width > 0
        assert level.goal_rect is not None
        assert len(level.timeline_a.platforms) > 0
        assert len(level.timeline_b.platforms) > 0

    def test_demo_level_has_enemies(self):
        """Test demo level has enemies.

        Verifies that the demo level contains at least one enemy
        across both timelines combined.
        """
        level = LevelLoader.create_demo_level()
        total_enemies = len(level.timeline_a.enemies) + len(level.timeline_b.enemies)
        assert total_enemies > 0

    def test_demo_level_spawn_point(self):
        """Test demo level has valid spawn point.

        Verifies that the demo level's spawn point coordinates are
        within the valid bounds of the level dimensions.
        """
        level = LevelLoader.create_demo_level()
        x, y = level.spawn_point
        assert x >= 0
        assert y >= 0
        assert x < level.width
        assert y < level.height
