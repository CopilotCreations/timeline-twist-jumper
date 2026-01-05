"""Unit tests for platforms module."""

import pytest
import pygame
from src.platforms import Platform, MovingPlatform, DisappearingPlatform
from src.constants import TIMELINE_A, TIMELINE_B, TIMELINE_BOTH


class TestPlatform:
    """Test Platform class."""

    def test_initialization(self):
        """Test platform initializes correctly.

        Verifies that a Platform instance is created with the correct
        position, dimensions, and default timeline value.
        """
        platform = Platform(100, 200, 150, 20)
        assert platform.x == 100
        assert platform.y == 200
        assert platform.width == 150
        assert platform.height == 20
        assert platform.timeline == TIMELINE_BOTH

    def test_initialization_with_timeline(self):
        """Test platform initializes with specific timeline.

        Verifies that a Platform can be created with a specific timeline
        assignment instead of the default TIMELINE_BOTH.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_A)
        assert platform.timeline == TIMELINE_A

    def test_custom_color(self):
        """Test platform with custom color.

        Verifies that a Platform can be created with a custom RGB color
        tuple instead of using the default timeline-based color.
        """
        custom_color = (255, 0, 255)
        platform = Platform(0, 0, 100, 20, color=custom_color)
        assert platform.color == custom_color

    def test_color_timeline_a(self):
        """Test platform color for Timeline A.

        Verifies that a Platform assigned to Timeline A receives a valid
        RGB color tuple with three components.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_A)
        assert platform.color is not None
        assert len(platform.color) == 3

    def test_color_timeline_b(self):
        """Test platform color for Timeline B.

        Verifies that a Platform assigned to Timeline B receives a valid
        RGB color tuple with three components.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_B)
        assert platform.color is not None
        assert len(platform.color) == 3

    def test_color_both_timelines(self):
        """Test platform color for both timelines.

        Verifies that a Platform assigned to TIMELINE_BOTH receives
        a valid color value.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_BOTH)
        assert platform.color is not None

    def test_exists_in_timeline_both(self):
        """Test platform exists in both timelines.

        Verifies that a Platform with TIMELINE_BOTH is reported as
        existing in both Timeline A and Timeline B.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_BOTH)
        assert platform.exists_in_timeline(TIMELINE_A)
        assert platform.exists_in_timeline(TIMELINE_B)

    def test_exists_in_timeline_a_only(self):
        """Test platform exists only in Timeline A.

        Verifies that a Platform assigned to TIMELINE_A exists only
        in Timeline A and not in Timeline B.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_A)
        assert platform.exists_in_timeline(TIMELINE_A)
        assert not platform.exists_in_timeline(TIMELINE_B)

    def test_exists_in_timeline_b_only(self):
        """Test platform exists only in Timeline B.

        Verifies that a Platform assigned to TIMELINE_B exists only
        in Timeline B and not in Timeline A.
        """
        platform = Platform(0, 0, 100, 20, timeline=TIMELINE_B)
        assert not platform.exists_in_timeline(TIMELINE_A)
        assert platform.exists_in_timeline(TIMELINE_B)

    def test_get_rect(self):
        """Test get_rect returns correct rectangle.

        Verifies that get_rect returns a pygame.Rect with the correct
        position and dimensions matching the platform.
        """
        platform = Platform(50, 100, 200, 30)
        rect = platform.get_rect()
        assert rect.x == 50
        assert rect.y == 100
        assert rect.width == 200
        assert rect.height == 30

    def test_update(self):
        """Test update method (no-op for base platform).

        Verifies that calling update on a base Platform does not
        change its position, as static platforms do not move.
        """
        platform = Platform(0, 0, 100, 20)
        initial_x = platform.x
        initial_y = platform.y
        platform.update(1.0)
        assert platform.x == initial_x
        assert platform.y == initial_y

    def test_render(self, mock_surface):
        """Test render doesn't crash.

        Args:
            mock_surface: A mock pygame Surface for rendering tests.

        Verifies that the render method executes without errors when
        called with different camera_x offsets.
        """
        platform = Platform(50, 100, 100, 20)
        platform.render(mock_surface, camera_x=0)
        platform.render(mock_surface, camera_x=25)


class TestMovingPlatform:
    """Test MovingPlatform class."""

    def test_initialization(self):
        """Test moving platform initializes correctly.

        Verifies that a MovingPlatform is created with the correct
        position, starting position, movement range, speed, and direction.
        """
        platform = MovingPlatform(100, 200, 150, 20, move_range=(-50, 50), speed=3.0)
        assert platform.x == 100
        assert platform.y == 200
        assert platform.start_x == 100
        assert platform.start_y == 200
        assert platform.move_range == (-50, 50)
        assert platform.speed == 3.0
        assert platform.direction == 1

    def test_horizontal_movement(self):
        """Test horizontal movement.

        Verifies that a MovingPlatform with vertical=False moves
        along the x-axis when updated.
        """
        platform = MovingPlatform(100, 200, 50, 20, move_range=(0, 50), speed=10, vertical=False)
        initial_x = platform.x
        platform.update(1.0)
        assert platform.x > initial_x

    def test_vertical_movement(self):
        """Test vertical movement.

        Verifies that a MovingPlatform with vertical=True moves
        along the y-axis when updated.
        """
        platform = MovingPlatform(100, 200, 50, 20, move_range=(0, 50), speed=10, vertical=True)
        initial_y = platform.y
        platform.update(1.0)
        assert platform.y > initial_y

    def test_direction_change_at_max(self):
        """Test direction changes at max range.

        Verifies that a MovingPlatform reverses direction when it
        reaches the maximum value of its movement range.
        """
        platform = MovingPlatform(100, 200, 50, 20, move_range=(0, 20), speed=25, vertical=False)
        platform.update(1.0)
        assert platform.direction == -1  # Should have hit max and reversed

    def test_direction_change_at_min(self):
        """Test direction changes at min range.

        Verifies that a MovingPlatform reverses direction when it
        reaches the minimum value of its movement range.
        """
        platform = MovingPlatform(100, 200, 50, 20, move_range=(-20, 0), speed=25, vertical=False)
        platform.direction = -1
        platform.offset = -15
        platform.update(1.0)
        assert platform.direction == 1

    def test_get_velocity_horizontal(self):
        """Test get_velocity for horizontal movement.

        Verifies that get_velocity returns the correct velocity tuple
        for a horizontally moving platform (x velocity, zero y velocity).
        """
        platform = MovingPlatform(100, 200, 50, 20, speed=5, vertical=False)
        vel = platform.get_velocity()
        assert vel[0] == 5
        assert vel[1] == 0

    def test_get_velocity_vertical(self):
        """Test get_velocity for vertical movement.

        Verifies that get_velocity returns the correct velocity tuple
        for a vertically moving platform (zero x velocity, y velocity).
        """
        platform = MovingPlatform(100, 200, 50, 20, speed=5, vertical=True)
        vel = platform.get_velocity()
        assert vel[0] == 0
        assert vel[1] == 5

    def test_rect_updates_on_move(self):
        """Test rect updates when platform moves.

        Verifies that get_rect returns an updated rectangle after
        the platform has moved during an update cycle.
        """
        platform = MovingPlatform(100, 200, 50, 20, move_range=(0, 50), speed=10)
        initial_rect = platform.get_rect().copy()
        platform.update(1.0)
        new_rect = platform.get_rect()
        assert new_rect.x != initial_rect.x


class TestDisappearingPlatform:
    """Test DisappearingPlatform class."""

    def test_initialization(self):
        """Test disappearing platform initializes correctly.

        Verifies that a DisappearingPlatform is created with the correct
        position, timing values, and initial visibility/touch state.
        """
        platform = DisappearingPlatform(100, 200, 150, 20, disappear_time=30, respawn_time=60)
        assert platform.x == 100
        assert platform.y == 200
        assert platform.disappear_time == 30
        assert platform.respawn_time == 60
        assert platform.visible
        assert not platform.touched

    def test_touch(self):
        """Test touch starts disappear timer.

        Verifies that calling touch() on a DisappearingPlatform sets
        the touched flag to True, initiating the disappear countdown.
        """
        platform = DisappearingPlatform(0, 0, 100, 20)
        assert not platform.touched
        platform.touch()
        assert platform.touched

    def test_touch_when_invisible(self):
        """Test touch when invisible does nothing.

        Verifies that calling touch() on an invisible platform has
        no effect and does not set the touched flag.
        """
        platform = DisappearingPlatform(0, 0, 100, 20)
        platform.visible = False
        platform.touch()
        assert not platform.touched

    def test_disappear_after_time(self):
        """Test platform disappears after disappear_time.

        Verifies that a DisappearingPlatform becomes invisible after
        the disappear_time has elapsed following a touch event.
        """
        platform = DisappearingPlatform(0, 0, 100, 20, disappear_time=10, respawn_time=20)
        platform.touch()
        
        for _ in range(15):
            platform.update(1.0)
        
        assert not platform.visible

    def test_respawn_after_time(self):
        """Test platform respawns after respawn_time.

        Verifies that a DisappearingPlatform becomes visible again
        after the respawn_time has elapsed and resets its touched state.
        """
        platform = DisappearingPlatform(0, 0, 100, 20, disappear_time=5, respawn_time=10)
        platform.touch()
        
        # Wait for disappear
        for _ in range(10):
            platform.update(1.0)
        assert not platform.visible
        
        # Wait for respawn
        for _ in range(15):
            platform.update(1.0)
        assert platform.visible
        assert not platform.touched

    def test_exists_in_timeline_when_invisible(self):
        """Test platform doesn't exist when invisible.

        Verifies that exists_in_timeline returns False for a
        DisappearingPlatform when it is in the invisible state.
        """
        platform = DisappearingPlatform(0, 0, 100, 20, timeline=TIMELINE_A)
        assert platform.exists_in_timeline(TIMELINE_A)
        
        platform.visible = False
        assert not platform.exists_in_timeline(TIMELINE_A)

    def test_render_when_invisible(self, mock_surface):
        """Test render does nothing when invisible.

        Args:
            mock_surface: A mock pygame Surface for rendering tests.

        Verifies that render executes without error when the platform
        is invisible and does not draw anything.
        """
        platform = DisappearingPlatform(0, 0, 100, 20)
        platform.visible = False
        platform.render(mock_surface)

    def test_render_when_touched(self, mock_surface):
        """Test render with transparency when touched.

        Args:
            mock_surface: A mock pygame Surface for rendering tests.

        Verifies that render executes without error when the platform
        has been touched and is in the process of fading out.
        """
        platform = DisappearingPlatform(0, 0, 100, 20)
        platform.touch()
        platform.timer = platform.disappear_time / 2
        platform.render(mock_surface)
