"""Input handling for keyboard controls."""

import pygame
from typing import Dict, Callable, Any


class InputHandler:
    """Handles keyboard input mapping and processing."""

    def __init__(self):
        """Initialize input handler with default key mappings.

        Sets up the default keyboard mappings for game actions and initializes
        the state tracking dictionaries for pressed and just-pressed keys.
        """
        self.key_mappings: Dict[int, str] = {
            pygame.K_LEFT: "move_left",
            pygame.K_a: "move_left",
            pygame.K_RIGHT: "move_right",
            pygame.K_d: "move_right",
            pygame.K_SPACE: "jump",
            pygame.K_UP: "jump",
            pygame.K_w: "jump",
            pygame.K_LSHIFT: "switch_timeline",
            pygame.K_RSHIFT: "switch_timeline",
            pygame.K_TAB: "switch_timeline",
            pygame.K_ESCAPE: "pause",
            pygame.K_r: "restart",
        }
        
        self.pressed_keys: Dict[str, bool] = {
            "move_left": False,
            "move_right": False,
            "jump": False,
            "switch_timeline": False,
            "pause": False,
            "restart": False,
        }
        
        self.just_pressed: Dict[str, bool] = {key: False for key in self.pressed_keys}

    def handle_event(self, event: pygame.event.Event) -> None:
        """Process a single pygame event.

        Args:
            event: A pygame event to process. Only KEYDOWN and KEYUP events
                are handled; other event types are ignored.
        """
        if event.type == pygame.KEYDOWN:
            action = self.key_mappings.get(event.key)
            if action:
                self.pressed_keys[action] = True
                self.just_pressed[action] = True
        elif event.type == pygame.KEYUP:
            action = self.key_mappings.get(event.key)
            if action:
                self.pressed_keys[action] = False

    def update(self) -> None:
        """Reset just_pressed flags after processing.

        Should be called once per frame after all input handling is complete
        to clear the just_pressed states for the next frame.
        """
        for key in self.just_pressed:
            self.just_pressed[key] = False

    def is_pressed(self, action: str) -> bool:
        """Check if an action key is currently held down.

        Args:
            action: The action name to check (e.g., "move_left", "jump").

        Returns:
            True if the action key is currently being held down, False otherwise.
        """
        return self.pressed_keys.get(action, False)

    def is_just_pressed(self, action: str) -> bool:
        """Check if an action key was just pressed this frame.

        Args:
            action: The action name to check (e.g., "switch_timeline", "pause").

        Returns:
            True if the action key was pressed this frame, False otherwise.
        """
        return self.just_pressed.get(action, False)

    def get_horizontal_input(self) -> int:
        """Get horizontal movement direction.

        Returns:
            -1 if moving left, 1 if moving right, 0 if neither or both.
        """
        direction = 0
        if self.is_pressed("move_left"):
            direction -= 1
        if self.is_pressed("move_right"):
            direction += 1
        return direction

    def remap_key(self, key: int, action: str) -> None:
        """Remap a key to a different action.

        Args:
            key: The pygame key constant to remap (e.g., pygame.K_SPACE).
            action: The action name to map the key to. Must be a valid action
                that exists in pressed_keys.
        """
        if action in self.pressed_keys:
            self.key_mappings[key] = action

    def reset(self) -> None:
        """Reset all input states.

        Clears both pressed_keys and just_pressed dictionaries, setting all
        action states to False. Useful when changing game states.
        """
        for key in self.pressed_keys:
            self.pressed_keys[key] = False
            self.just_pressed[key] = False
