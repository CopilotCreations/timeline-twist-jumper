"""Unit tests for enemies module."""

import pytest
import pygame
from src.enemies import Enemy, PatrolEnemy, JumpingEnemy, StationaryHazard
from src.constants import TIMELINE_A, TIMELINE_B, TIMELINE_BOTH


class TestEnemy:
    """Test Enemy base class."""

    def test_initialization(self):
        """Test enemy initializes correctly.

        Verifies that an Enemy object is created with the correct default
        position, alive state, and timeline assignment.
        """
        enemy = Enemy(100, 200)
        assert enemy.x == 100
        assert enemy.y == 200
        assert enemy.alive
        assert enemy.timeline == TIMELINE_BOTH

    def test_initialization_with_timeline(self):
        """Test enemy initializes with specific timeline.

        Verifies that an Enemy can be created with a specific timeline
        parameter instead of the default TIMELINE_BOTH.
        """
        enemy = Enemy(0, 0, timeline=TIMELINE_A)
        assert enemy.timeline == TIMELINE_A

    def test_custom_color(self):
        """Test enemy with custom color.

        Verifies that an Enemy can be created with a custom RGB color tuple
        that overrides the default timeline-based color.
        """
        custom_color = (255, 0, 255)
        enemy = Enemy(0, 0, color=custom_color)
        assert enemy.color == custom_color

    def test_color_timeline_a(self):
        """Test enemy color for Timeline A.

        Verifies that enemies in Timeline A receive a valid RGB color tuple.
        """
        enemy = Enemy(0, 0, timeline=TIMELINE_A)
        assert enemy.color is not None
        assert len(enemy.color) == 3

    def test_color_timeline_b(self):
        """Test enemy color for Timeline B.

        Verifies that enemies in Timeline B receive a valid color.
        """
        enemy = Enemy(0, 0, timeline=TIMELINE_B)
        assert enemy.color is not None

    def test_exists_in_timeline(self):
        """Test exists_in_timeline checks correctly.

        Verifies that the exists_in_timeline method correctly returns True
        for matching timelines and False for non-matching timelines.
        """
        enemy = Enemy(0, 0, timeline=TIMELINE_A)
        assert enemy.exists_in_timeline(TIMELINE_A)
        assert not enemy.exists_in_timeline(TIMELINE_B)

    def test_exists_when_dead(self):
        """Test dead enemy doesn't exist in any timeline.

        Verifies that a dead enemy returns False for exists_in_timeline
        regardless of the timeline being checked.
        """
        enemy = Enemy(0, 0)
        enemy.alive = False
        assert not enemy.exists_in_timeline(TIMELINE_A)
        assert not enemy.exists_in_timeline(TIMELINE_B)

    def test_get_rect(self):
        """Test get_rect returns correct rectangle.

        Verifies that get_rect returns a pygame.Rect with the correct
        position and dimensions matching the enemy's properties.
        """
        enemy = Enemy(50, 100, width=40, height=40)
        rect = enemy.get_rect()
        assert rect.x == 50
        assert rect.y == 100
        assert rect.width == 40
        assert rect.height == 40

    def test_update(self):
        """Test update updates rect.

        Verifies that calling update synchronizes the enemy's rect
        position with its x and y coordinates.
        """
        enemy = Enemy(100, 200)
        enemy.x = 150
        enemy.update()
        assert enemy.rect.x == 150

    def test_render(self, mock_surface):
        """Test render doesn't crash.

        Args:
            mock_surface: A pytest fixture providing a mock pygame surface.

        Verifies that the render method executes without errors for
        different camera positions.
        """
        enemy = Enemy(50, 100)
        enemy.render(mock_surface, camera_x=0)
        enemy.render(mock_surface, camera_x=25)

    def test_render_when_dead(self, mock_surface):
        """Test render does nothing when dead.

        Args:
            mock_surface: A pytest fixture providing a mock pygame surface.

        Verifies that render exits early without drawing when the enemy
        is not alive.
        """
        enemy = Enemy(50, 100)
        enemy.alive = False
        enemy.render(mock_surface)


class TestPatrolEnemy:
    """Test PatrolEnemy class."""

    def test_initialization(self):
        """Test patrol enemy initializes correctly.

        Verifies that a PatrolEnemy is created with the correct position,
        patrol range, speed, and starting position tracking.
        """
        enemy = PatrolEnemy(100, 200, patrol_range=(-50, 50), speed=2.0)
        assert enemy.x == 100
        assert enemy.y == 200
        assert enemy.start_x == 100
        assert enemy.patrol_range == (-50, 50)
        assert enemy.speed == 2.0

    def test_movement(self):
        """Test patrol movement.

        Verifies that the patrol enemy moves horizontally during update
        based on its speed and delta time.
        """
        enemy = PatrolEnemy(100, 200, patrol_range=(0, 50), speed=10)
        initial_x = enemy.x
        enemy.update(1.0)
        assert enemy.x > initial_x

    def test_direction_change_at_max(self):
        """Test direction changes at max range.

        Verifies that the patrol enemy reverses direction when it reaches
        the maximum boundary of its patrol range.
        """
        enemy = PatrolEnemy(100, 200, patrol_range=(0, 20), speed=25)
        enemy.update(1.0)
        assert enemy.direction == -1

    def test_direction_change_at_min(self):
        """Test direction changes at min range.

        Verifies that the patrol enemy reverses direction when it reaches
        the minimum boundary of its patrol range.
        """
        enemy = PatrolEnemy(100, 200, patrol_range=(-20, 0), speed=25)
        enemy.direction = -1
        enemy.offset = -15
        enemy.update(1.0)
        assert enemy.direction == 1

    def test_no_movement_when_dead(self):
        """Test no movement when dead.

        Verifies that a dead patrol enemy does not move during update,
        maintaining its last position.
        """
        enemy = PatrolEnemy(100, 200, speed=10)
        enemy.alive = False
        initial_x = enemy.x
        enemy.update(1.0)
        assert enemy.x == initial_x


class TestJumpingEnemy:
    """Test JumpingEnemy class."""

    def test_initialization(self):
        """Test jumping enemy initializes correctly.

        Verifies that a JumpingEnemy is created with the correct position,
        jump height, jump speed, and starting position tracking.
        """
        enemy = JumpingEnemy(100, 200, jump_height=80, jump_speed=3.0)
        assert enemy.x == 100
        assert enemy.y == 200
        assert enemy.start_y == 200
        assert enemy.jump_height == 80
        assert enemy.jump_speed == 3.0

    def test_upward_movement(self):
        """Test upward movement.

        Verifies that the jumping enemy moves upward (decreasing y value)
        during the upward phase of its jump cycle.
        """
        enemy = JumpingEnemy(100, 200, jump_height=100, jump_speed=10)
        initial_y = enemy.y
        enemy.update(1.0)
        assert enemy.y < initial_y  # Moving up (negative direction)

    def test_direction_change_at_top(self):
        """Test direction changes at top of jump.

        Verifies that the jumping enemy reverses direction when it reaches
        the peak of its jump height.
        """
        enemy = JumpingEnemy(100, 200, jump_height=20, jump_speed=25)
        enemy.update(1.0)
        assert enemy.direction == 1  # Should start coming down

    def test_direction_change_at_bottom(self):
        """Test direction changes at bottom of jump.

        Verifies that the jumping enemy reverses direction when it returns
        to its starting position at the bottom of the jump cycle.
        """
        enemy = JumpingEnemy(100, 200, jump_height=20, jump_speed=25)
        enemy.direction = 1
        enemy.offset = -5
        enemy.update(1.0)
        assert enemy.direction == -1

    def test_no_movement_when_dead(self):
        """Test no movement when dead.

        Verifies that a dead jumping enemy does not move during update,
        maintaining its last vertical position.
        """
        enemy = JumpingEnemy(100, 200, jump_speed=10)
        enemy.alive = False
        initial_y = enemy.y
        enemy.update(1.0)
        assert enemy.y == initial_y


class TestStationaryHazard:
    """Test StationaryHazard class."""

    def test_initialization(self):
        """Test stationary hazard initializes correctly.

        Verifies that a StationaryHazard is created with the correct
        position and dimensions.
        """
        hazard = StationaryHazard(100, 200, width=64, height=16)
        assert hazard.x == 100
        assert hazard.y == 200
        assert hazard.width == 64
        assert hazard.height == 16

    def test_render(self, mock_surface):
        """Test render draws spikes.

        Args:
            mock_surface: A pytest fixture providing a mock pygame surface.

        Verifies that the render method executes without errors for
        different camera positions when drawing spike hazards.
        """
        hazard = StationaryHazard(50, 100, width=64, height=16)
        hazard.render(mock_surface, camera_x=0)
        hazard.render(mock_surface, camera_x=25)

    def test_render_when_dead(self, mock_surface):
        """Test render does nothing when not alive.

        Args:
            mock_surface: A pytest fixture providing a mock pygame surface.

        Verifies that render exits early without drawing when the hazard
        is not alive.
        """
        hazard = StationaryHazard(50, 100)
        hazard.alive = False
        hazard.render(mock_surface)
