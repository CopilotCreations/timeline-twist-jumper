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
        """Test level initializes correctly."""
        level = Level(2000, 720)
        assert level.width == 2000
        assert level.height == 720
        assert level.timeline_a is not None
        assert level.timeline_b is not None
        assert level.camera_x == 0

    def test_get_active_timeline_a(self):
        """Test getting Timeline A."""
        level = Level(1000, 720)
        timeline = level.get_active_timeline(TIMELINE_A)
        assert timeline == level.timeline_a

    def test_get_active_timeline_b(self):
        """Test getting Timeline B."""
        level = Level(1000, 720)
        timeline = level.get_active_timeline(TIMELINE_B)
        assert timeline == level.timeline_b

    def test_get_both_timelines(self):
        """Test getting both timelines."""
        level = Level(1000, 720)
        a, b = level.get_both_timelines()
        assert a == level.timeline_a
        assert b == level.timeline_b

    def test_set_spawn_point(self):
        """Test setting spawn point."""
        level = Level(1000, 720)
        level.set_spawn_point(200, 300)
        assert level.spawn_point == (200, 300)

    def test_set_goal(self):
        """Test setting goal area."""
        level = Level(1000, 720)
        level.set_goal(900, 600, 50, 100)
        assert level.goal_rect is not None
        assert level.goal_rect.x == 900
        assert level.goal_rect.y == 600
        assert level.goal_rect.width == 50
        assert level.goal_rect.height == 100

    def test_check_goal_reached(self):
        """Test checking if player reached goal."""
        level = Level(1000, 720)
        level.set_goal(900, 600, 50, 100)
        
        player_rect = pygame.Rect(910, 650, 32, 48)
        assert level.check_goal(player_rect) == True

    def test_check_goal_not_reached(self):
        """Test checking if player has not reached goal."""
        level = Level(1000, 720)
        level.set_goal(900, 600, 50, 100)
        
        player_rect = pygame.Rect(100, 650, 32, 48)
        assert level.check_goal(player_rect) == False

    def test_check_goal_no_goal_set(self):
        """Test checking goal when no goal is set."""
        level = Level(1000, 720)
        player_rect = pygame.Rect(500, 500, 32, 48)
        assert level.check_goal(player_rect) == False

    def test_update(self):
        """Test level update updates timelines."""
        level = Level(1000, 720)
        level.update(1.0)  # Should not crash

    def test_update_camera_scroll_right(self):
        """Test camera scrolls right when player moves right."""
        level = Level(2000, 720)
        level.update_camera(SCREEN_WIDTH - 200)
        assert level.camera_x > 0

    def test_update_camera_scroll_left(self):
        """Test camera scrolls left when player moves left."""
        level = Level(2000, 720)
        level.camera_x = 500
        level.update_camera(300)
        assert level.camera_x < 500

    def test_update_camera_clamps_min(self):
        """Test camera doesn't go below 0."""
        level = Level(2000, 720)
        level.update_camera(0)
        assert level.camera_x >= 0

    def test_update_camera_clamps_max(self):
        """Test camera doesn't go beyond level width."""
        level = Level(2000, 720)
        level.update_camera(3000)
        assert level.camera_x <= level.width - SCREEN_WIDTH

    def test_render_goal(self, mock_surface):
        """Test render goal doesn't crash."""
        level = Level(1000, 720)
        level.set_goal(900, 600)
        level.render_goal(mock_surface, camera_x=0)

    def test_render_goal_no_goal(self, mock_surface):
        """Test render goal with no goal set."""
        level = Level(1000, 720)
        level.render_goal(mock_surface)  # Should not crash


class TestLevelLoader:
    """Test LevelLoader class."""

    def test_create_demo_level(self):
        """Test creating demo level."""
        level = LevelLoader.create_demo_level()
        assert level is not None
        assert level.name == "Demo Level"
        assert level.width > 0
        assert level.goal_rect is not None
        assert len(level.timeline_a.platforms) > 0
        assert len(level.timeline_b.platforms) > 0

    def test_create_tutorial_level(self):
        """Test creating tutorial level."""
        level = LevelLoader.create_tutorial_level()
        assert level is not None
        assert level.name == "Tutorial"
        assert level.width > 0
        assert level.goal_rect is not None
        assert len(level.timeline_a.platforms) > 0
        assert len(level.timeline_b.platforms) > 0

    def test_demo_level_has_enemies(self):
        """Test demo level has enemies."""
        level = LevelLoader.create_demo_level()
        total_enemies = len(level.timeline_a.enemies) + len(level.timeline_b.enemies)
        assert total_enemies > 0

    def test_demo_level_spawn_point(self):
        """Test demo level has valid spawn point."""
        level = LevelLoader.create_demo_level()
        x, y = level.spawn_point
        assert x >= 0
        assert y >= 0
        assert x < level.width
        assert y < level.height
