"""Unit tests for timeline module."""

import pytest
import pygame
from src.timeline import Timeline
from src.platforms import Platform, MovingPlatform
from src.enemies import Enemy, PatrolEnemy
from src.constants import TIMELINE_A, TIMELINE_B, TIMELINE_BOTH


class TestTimeline:
    """Test Timeline class."""

    def test_initialization(self):
        """Test timeline initializes correctly."""
        timeline = Timeline(TIMELINE_A)
        assert timeline.name == TIMELINE_A
        assert len(timeline.platforms) == 0
        assert len(timeline.enemies) == 0

    def test_initialization_timeline_a_active(self):
        """Test Timeline A is active by default."""
        timeline = Timeline(TIMELINE_A)
        assert timeline.active

    def test_initialization_timeline_b_inactive(self):
        """Test Timeline B is inactive by default."""
        timeline = Timeline(TIMELINE_B)
        assert not timeline.active

    def test_tint_color_timeline_a(self):
        """Test tint color for Timeline A."""
        timeline = Timeline(TIMELINE_A)
        assert len(timeline.tint_color) == 4  # RGBA

    def test_tint_color_timeline_b(self):
        """Test tint color for Timeline B."""
        timeline = Timeline(TIMELINE_B)
        assert len(timeline.tint_color) == 4  # RGBA

    def test_add_platform(self):
        """Test adding a platform."""
        timeline = Timeline(TIMELINE_A)
        platform = Platform(0, 0, 100, 20)
        timeline.add_platform(platform)
        assert len(timeline.platforms) == 1
        assert platform in timeline.platforms

    def test_add_enemy(self):
        """Test adding an enemy."""
        timeline = Timeline(TIMELINE_A)
        enemy = Enemy(0, 0)
        timeline.add_enemy(enemy)
        assert len(timeline.enemies) == 1
        assert enemy in timeline.enemies

    def test_get_active_platforms_matching(self):
        """Test getting active platforms that match timeline."""
        timeline = Timeline(TIMELINE_A)
        platform_a = Platform(0, 0, 100, 20, timeline=TIMELINE_A)
        platform_b = Platform(100, 0, 100, 20, timeline=TIMELINE_B)
        platform_both = Platform(200, 0, 100, 20, timeline=TIMELINE_BOTH)
        
        timeline.add_platform(platform_a)
        timeline.add_platform(platform_b)
        timeline.add_platform(platform_both)
        
        active = timeline.get_active_platforms()
        assert platform_a in active
        assert platform_b not in active
        assert platform_both in active

    def test_get_active_enemies_matching(self):
        """Test getting active enemies that match timeline."""
        timeline = Timeline(TIMELINE_A)
        enemy_a = Enemy(0, 0, timeline=TIMELINE_A)
        enemy_b = Enemy(100, 0, timeline=TIMELINE_B)
        
        timeline.add_enemy(enemy_a)
        timeline.add_enemy(enemy_b)
        
        active = timeline.get_active_enemies()
        assert enemy_a in active
        assert enemy_b not in active

    def test_update(self):
        """Test update updates all objects."""
        timeline = Timeline(TIMELINE_A)
        moving = MovingPlatform(100, 100, 50, 20, move_range=(-50, 50), speed=10)
        patrol = PatrolEnemy(100, 100, patrol_range=(-50, 50), speed=5)
        
        timeline.add_platform(moving)
        timeline.add_enemy(patrol)
        
        initial_plat_offset = moving.offset
        initial_enemy_offset = patrol.offset
        
        timeline.update(1.0)
        
        assert moving.offset != initial_plat_offset
        assert patrol.offset != initial_enemy_offset

    def test_check_platform_collision(self):
        """Test platform collision detection."""
        timeline = Timeline(TIMELINE_A)
        platform = Platform(100, 100, 100, 20, timeline=TIMELINE_A)
        timeline.add_platform(platform)
        
        # Colliding rect
        colliding = pygame.Rect(120, 110, 20, 20)
        result = timeline.check_platform_collision(colliding)
        assert result == platform
        
        # Non-colliding rect
        not_colliding = pygame.Rect(300, 300, 20, 20)
        result = timeline.check_platform_collision(not_colliding)
        assert result is None

    def test_check_platform_collision_inactive_timeline(self):
        """Test collision ignores platforms from other timeline."""
        timeline = Timeline(TIMELINE_A)
        platform = Platform(100, 100, 100, 20, timeline=TIMELINE_B)
        timeline.add_platform(platform)
        
        colliding = pygame.Rect(120, 110, 20, 20)
        result = timeline.check_platform_collision(colliding)
        assert result is None

    def test_check_enemy_collision(self):
        """Test enemy collision detection."""
        timeline = Timeline(TIMELINE_A)
        enemy = Enemy(100, 100, timeline=TIMELINE_A)
        timeline.add_enemy(enemy)
        
        # Colliding rect
        colliding = pygame.Rect(110, 110, 20, 20)
        result = timeline.check_enemy_collision(colliding)
        assert result == enemy
        
        # Non-colliding rect
        not_colliding = pygame.Rect(300, 300, 20, 20)
        result = timeline.check_enemy_collision(not_colliding)
        assert result is None

    def test_get_platforms_at_y(self):
        """Test getting platforms at a specific Y position."""
        timeline = Timeline(TIMELINE_A)
        platform1 = Platform(0, 100, 100, 20, timeline=TIMELINE_A)
        platform2 = Platform(100, 100, 100, 20, timeline=TIMELINE_A)
        platform3 = Platform(200, 200, 100, 20, timeline=TIMELINE_A)
        
        timeline.add_platform(platform1)
        timeline.add_platform(platform2)
        timeline.add_platform(platform3)
        
        at_100 = timeline.get_platforms_at_y(100)
        assert len(at_100) == 2
        assert platform1 in at_100
        assert platform2 in at_100

    def test_render(self, mock_surface):
        """Test render doesn't crash."""
        timeline = Timeline(TIMELINE_A)
        platform = Platform(50, 100, 100, 20, timeline=TIMELINE_A)
        enemy = Enemy(150, 100, timeline=TIMELINE_A)
        
        timeline.add_platform(platform)
        timeline.add_enemy(enemy)
        
        timeline.render(mock_surface, camera_x=0, is_active=True)
        timeline.render(mock_surface, camera_x=0, is_active=False)

    def test_clear(self):
        """Test clear removes all objects."""
        timeline = Timeline(TIMELINE_A)
        timeline.add_platform(Platform(0, 0, 100, 20))
        timeline.add_enemy(Enemy(0, 0))
        
        assert len(timeline.platforms) == 1
        assert len(timeline.enemies) == 1
        
        timeline.clear()
        
        assert len(timeline.platforms) == 0
        assert len(timeline.enemies) == 0
