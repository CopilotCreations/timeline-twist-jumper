"""Unit tests for input handler module."""

import pytest
import pygame
from src.input_handler import InputHandler


class TestInputHandler:
    """Test InputHandler class."""

    @pytest.fixture
    def handler(self):
        """Create an InputHandler instance."""
        return InputHandler()

    def test_initialization(self, handler):
        """Test handler initializes with correct defaults."""
        assert not handler.is_pressed("move_left")
        assert not handler.is_pressed("move_right")
        assert not handler.is_pressed("jump")
        assert not handler.is_pressed("switch_timeline")

    def test_handle_keydown_event(self, handler):
        """Test handling keydown events."""
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_LEFT})
        handler.handle_event(event)
        assert handler.is_pressed("move_left")
        assert handler.is_just_pressed("move_left")

    def test_handle_keyup_event(self, handler):
        """Test handling keyup events."""
        # Press key first
        down_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_RIGHT})
        handler.handle_event(down_event)
        assert handler.is_pressed("move_right")
        
        # Release key
        up_event = pygame.event.Event(pygame.KEYUP, {"key": pygame.K_RIGHT})
        handler.handle_event(up_event)
        assert not handler.is_pressed("move_right")

    def test_update_clears_just_pressed(self, handler):
        """Test update clears just_pressed flags."""
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
        handler.handle_event(event)
        assert handler.is_just_pressed("jump")
        
        handler.update()
        assert not handler.is_just_pressed("jump")
        assert handler.is_pressed("jump")  # Still held

    def test_horizontal_input_left(self, handler):
        """Test horizontal input returns -1 for left."""
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_LEFT})
        handler.handle_event(event)
        assert handler.get_horizontal_input() == -1

    def test_horizontal_input_right(self, handler):
        """Test horizontal input returns 1 for right."""
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_RIGHT})
        handler.handle_event(event)
        assert handler.get_horizontal_input() == 1

    def test_horizontal_input_both(self, handler):
        """Test horizontal input returns 0 when both pressed."""
        left_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_LEFT})
        right_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_RIGHT})
        handler.handle_event(left_event)
        handler.handle_event(right_event)
        assert handler.get_horizontal_input() == 0

    def test_horizontal_input_none(self, handler):
        """Test horizontal input returns 0 when none pressed."""
        assert handler.get_horizontal_input() == 0

    def test_alternative_key_mappings(self, handler):
        """Test alternative key mappings work."""
        # A key for left
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_a})
        handler.handle_event(event)
        assert handler.is_pressed("move_left")
        
        handler.reset()
        
        # D key for right
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_d})
        handler.handle_event(event)
        assert handler.is_pressed("move_right")
        
        handler.reset()
        
        # W key for jump
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_w})
        handler.handle_event(event)
        assert handler.is_pressed("jump")

    def test_timeline_switch_keys(self, handler):
        """Test timeline switch key mappings."""
        # Left shift
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_LSHIFT})
        handler.handle_event(event)
        assert handler.is_pressed("switch_timeline")
        
        handler.reset()
        
        # Tab
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_TAB})
        handler.handle_event(event)
        assert handler.is_pressed("switch_timeline")

    def test_remap_key(self, handler):
        """Test key remapping."""
        handler.remap_key(pygame.K_q, "jump")
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_q})
        handler.handle_event(event)
        assert handler.is_pressed("jump")

    def test_remap_invalid_action(self, handler):
        """Test remapping to invalid action does nothing."""
        handler.remap_key(pygame.K_q, "invalid_action")
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_q})
        handler.handle_event(event)
        # Should not cause any errors

    def test_reset(self, handler):
        """Test reset clears all states."""
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
        handler.handle_event(event)
        assert handler.is_pressed("jump")
        
        handler.reset()
        assert not handler.is_pressed("jump")
        assert not handler.is_just_pressed("jump")

    def test_unknown_key_ignored(self, handler):
        """Test unknown keys are ignored."""
        event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_F12})
        handler.handle_event(event)
        # Should not raise an error

    def test_is_pressed_unknown_action(self, handler):
        """Test is_pressed returns False for unknown action."""
        assert not handler.is_pressed("unknown_action")

    def test_is_just_pressed_unknown_action(self, handler):
        """Test is_just_pressed returns False for unknown action."""
        assert not handler.is_just_pressed("unknown_action")
