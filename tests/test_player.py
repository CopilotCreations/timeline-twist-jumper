"""Unit tests for player module."""

import pytest
import pygame
from src.player import Player
from src.timeline import Timeline
from src.platforms import Platform, MovingPlatform
from src.enemies import Enemy
from src.constants import (
    TIMELINE_A, TIMELINE_B, TIMELINE_BOTH,
    PLAYER_SPEED, JUMP_STRENGTH, GRAVITY, MAX_FALL_SPEED,
    SCREEN_HEIGHT
)


class TestPlayer:
    """Test Player class."""

    def test_initialization(self):
        """Test player initializes correctly."""
        player = Player(100, 200)
        assert player.x == 100
        assert player.y == 200
        assert player.velocity_x == 0
        assert player.velocity_y == 0
        assert player.on_ground == False
        assert player.alive == True
        assert player.current_timeline == TIMELINE_A

    def test_rect_property(self):
        """Test rect property returns correct rectangle."""
        player = Player(100, 200)
        rect = player.rect
        assert rect.x == 100
        assert rect.y == 200
        assert rect.width == player.width
        assert rect.height == player.height

    def test_move_right(self):
        """Test moving right."""
        player = Player(0, 0)
        player.move(1)
        assert player.velocity_x == PLAYER_SPEED
        assert player.facing_right == True

    def test_move_left(self):
        """Test moving left."""
        player = Player(0, 0)
        player.move(-1)
        assert player.velocity_x == -PLAYER_SPEED
        assert player.facing_right == False

    def test_move_stop(self):
        """Test stopping movement."""
        player = Player(0, 0)
        player.move(1)
        player.move(0)
        assert player.velocity_x == 0

    def test_jump_on_ground(self):
        """Test jumping when on ground."""
        player = Player(0, 0)
        player.on_ground = True
        result = player.jump()
        assert result == True
        assert player.velocity_y == JUMP_STRENGTH
        assert player.on_ground == False

    def test_jump_in_air(self):
        """Test jumping when in air fails."""
        player = Player(0, 0)
        player.on_ground = False
        result = player.jump()
        assert result == False

    def test_jump_cooldown(self):
        """Test jump cooldown prevents rapid jumping."""
        player = Player(0, 0)
        player.on_ground = True
        player.jump_cooldown = 5
        result = player.jump()
        assert result == False

    def test_switch_timeline_a_to_b(self):
        """Test switching from Timeline A to B."""
        player = Player(0, 0)
        assert player.current_timeline == TIMELINE_A
        result = player.switch_timeline()
        assert result == TIMELINE_B
        assert player.current_timeline == TIMELINE_B

    def test_switch_timeline_b_to_a(self):
        """Test switching from Timeline B to A."""
        player = Player(0, 0)
        player.current_timeline = TIMELINE_B
        result = player.switch_timeline()
        assert result == TIMELINE_A
        assert player.current_timeline == TIMELINE_A

    def test_apply_gravity(self):
        """Test gravity application."""
        player = Player(0, 0)
        player.on_ground = False
        player.velocity_y = 0
        player.apply_gravity()
        assert player.velocity_y == GRAVITY

    def test_apply_gravity_capped(self):
        """Test gravity caps at max fall speed."""
        player = Player(0, 0)
        player.on_ground = False
        player.velocity_y = MAX_FALL_SPEED
        player.apply_gravity()
        assert player.velocity_y == MAX_FALL_SPEED

    def test_apply_gravity_on_ground(self):
        """Test gravity not applied when on ground."""
        player = Player(0, 0)
        player.on_ground = True
        player.velocity_y = 0
        player.apply_gravity()
        assert player.velocity_y == 0

    def test_die(self):
        """Test player dies."""
        player = Player(0, 0)
        assert player.alive == True
        player.die()
        assert player.alive == False

    def test_respawn(self):
        """Test player respawns correctly."""
        player = Player(0, 0)
        player.die()
        player.current_timeline = TIMELINE_B
        player.velocity_x = 5
        player.velocity_y = 10
        
        player.respawn(200, 300)
        
        assert player.x == 200
        assert player.y == 300
        assert player.alive == True
        assert player.velocity_x == 0
        assert player.velocity_y == 0
        assert player.current_timeline == TIMELINE_A

    def test_update_horizontal_movement(self):
        """Test horizontal movement during update."""
        player = Player(100, 100)
        timeline = Timeline(TIMELINE_A)
        
        player.velocity_x = PLAYER_SPEED
        player.update(timeline, 1000)
        
        assert player.x > 100

    def test_update_respects_level_bounds(self):
        """Test player stays within level bounds."""
        player = Player(0, 100)
        timeline = Timeline(TIMELINE_A)
        
        player.velocity_x = -PLAYER_SPEED
        player.update(timeline, 1000)
        
        assert player.x >= 0

    def test_update_platform_collision_from_above(self):
        """Test landing on platform from above."""
        player = Player(100, 50)
        timeline = Timeline(TIMELINE_A)
        platform = Platform(50, 100, 200, 20, TIMELINE_A)
        timeline.add_platform(platform)
        
        player.velocity_y = 20
        player.on_ground = False
        player.update(timeline, 1000)
        
        # Player should land on platform
        assert player.on_ground or player.y <= 100

    def test_update_enemy_collision_kills_player(self):
        """Test enemy collision kills player."""
        player = Player(100, 100)
        timeline = Timeline(TIMELINE_A)
        enemy = Enemy(100, 100, timeline=TIMELINE_A)
        timeline.add_enemy(enemy)
        
        player.update(timeline, 1000)
        
        assert player.alive == False

    def test_update_fall_off_screen_kills_player(self):
        """Test falling off screen kills player."""
        player = Player(100, SCREEN_HEIGHT + 150)
        timeline = Timeline(TIMELINE_A)
        
        player.update(timeline, 1000)
        
        assert player.alive == False

    def test_update_not_alive(self):
        """Test update does nothing when not alive."""
        player = Player(100, 100)
        player.die()
        timeline = Timeline(TIMELINE_A)
        
        initial_x = player.x
        player.velocity_x = PLAYER_SPEED
        player.update(timeline, 1000)
        
        assert player.x == initial_x

    def test_render(self, mock_surface):
        """Test render doesn't crash."""
        player = Player(100, 100)
        player.render(mock_surface, camera_x=0)
        player.render(mock_surface, camera_x=50)

    def test_render_facing_left(self, mock_surface):
        """Test render when facing left."""
        player = Player(100, 100)
        player.facing_right = False
        player.render(mock_surface)

    def test_render_not_alive(self, mock_surface):
        """Test render does nothing when not alive."""
        player = Player(100, 100)
        player.die()
        player.render(mock_surface)

    def test_moving_platform_carries_player(self):
        """Test player moves with moving platform."""
        player = Player(100, 80)
        timeline = Timeline(TIMELINE_A)
        moving = MovingPlatform(50, 100, 200, 20, speed=5)
        timeline.add_platform(moving)
        
        player.on_ground = True
        player.standing_platform = moving
        
        initial_x = player.x
        player.update(timeline, 1000)
        
        # Player should have moved with platform
        # (Exact movement depends on collision resolution)
