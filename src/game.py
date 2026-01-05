"""Main game class with game loop and state management."""

import pygame
import sys
from typing import Optional
from enum import Enum, auto

from src.constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE, TIMELINE_A
from src.player import Player
from src.level import Level, LevelLoader
from src.renderer import Renderer
from src.input_handler import InputHandler


class GameState(Enum):
    """Enumeration of game states."""
    TITLE = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    VICTORY = auto()


class Game:
    """Main game class managing the game loop and state."""

    def __init__(self):
        """Initialize the game.

        Sets up pygame, creates the display window, and initializes all game
        components including renderer, input handler, and loads the initial level.
        """
        pygame.init()
        pygame.display.set_caption(TITLE)
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameState.TITLE
        
        self.renderer = Renderer(self.screen)
        self.input_handler = InputHandler()
        
        self.level: Optional[Level] = None
        self.player: Optional[Player] = None
        
        self._load_level()

    def _load_level(self) -> None:
        """Load the game level.

        Creates a new demo level and spawns the player at the level's spawn point.
        """
        self.level = LevelLoader.create_demo_level()
        self._spawn_player()

    def _spawn_player(self) -> None:
        """Spawn or respawn the player.

        Creates a new player instance at the current level's spawn point.
        Does nothing if no level is loaded.
        """
        if self.level:
            spawn_x, spawn_y = self.level.spawn_point
            self.player = Player(spawn_x, spawn_y)

    def handle_events(self) -> None:
        """Handle pygame events.

        Processes all pending pygame events, handles quit events directly,
        and delegates other events to the input handler.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            else:
                self.input_handler.handle_event(event)

    def update_title(self) -> None:
        """Update title screen state.

        Waits for jump input to transition from title screen to playing state.
        """
        if self.input_handler.is_just_pressed("jump"):
            self.state = GameState.PLAYING
            self._load_level()

    def update_playing(self) -> None:
        """Update game playing state.

        Handles player input for movement, jumping, timeline switching, and
        pausing. Updates the level and player, checks for win/lose conditions,
        and transitions to appropriate states.
        """
        if not self.player or not self.level:
            return

        # Pause
        if self.input_handler.is_just_pressed("pause"):
            self.state = GameState.PAUSED
            return

        # Restart
        if self.input_handler.is_just_pressed("restart"):
            self._spawn_player()
            return

        # Player movement
        direction = self.input_handler.get_horizontal_input()
        self.player.move(direction)

        # Jump
        if self.input_handler.is_just_pressed("jump"):
            self.player.jump()

        # Timeline switch
        if self.input_handler.is_just_pressed("switch_timeline"):
            self.player.switch_timeline()

        # Get active timeline
        active_timeline = self.level.get_active_timeline(self.player.current_timeline)

        # Update level
        self.level.update()

        # Update player
        self.player.update(active_timeline, self.level.width)

        # Update camera
        self.level.update_camera(self.player.x)

        # Check win condition
        if self.level.check_goal(self.player.rect):
            self.state = GameState.VICTORY

        # Check death
        if not self.player.alive:
            self.state = GameState.GAME_OVER

    def update_paused(self) -> None:
        """Update paused state.

        Waits for pause input to resume gameplay.
        """
        if self.input_handler.is_just_pressed("pause"):
            self.state = GameState.PLAYING

    def update_game_over(self) -> None:
        """Update game over state.

        Waits for restart input to respawn the player and resume gameplay.
        """
        if self.input_handler.is_just_pressed("restart"):
            self._spawn_player()
            self.state = GameState.PLAYING

    def update_victory(self) -> None:
        """Update victory state.

        Waits for restart input to reload the level and start a new game.
        """
        if self.input_handler.is_just_pressed("restart"):
            self._load_level()
            self.state = GameState.PLAYING

    def update(self) -> None:
        """Update game state based on current state.

        Delegates to the appropriate state-specific update method and
        updates the input handler at the end of each frame.
        """
        if self.state == GameState.TITLE:
            self.update_title()
        elif self.state == GameState.PLAYING:
            self.update_playing()
        elif self.state == GameState.PAUSED:
            self.update_paused()
        elif self.state == GameState.GAME_OVER:
            self.update_game_over()
        elif self.state == GameState.VICTORY:
            self.update_victory()
        
        self.input_handler.update()

    def render(self) -> None:
        """Render the current game state.

        Draws the appropriate screen based on game state including background,
        level, player, UI elements, and any state-specific overlays.
        """
        if self.state == GameState.TITLE:
            self.renderer.render_title_screen()
        else:
            if self.player and self.level:
                # Render background
                self.renderer.render_background(
                    self.player.current_timeline,
                    self.level.camera_x
                )
                
                # Render level
                self.renderer.render_level(
                    self.level,
                    self.player.current_timeline,
                    self.level.camera_x
                )
                
                # Render player
                self.renderer.render_player(self.player, self.level.camera_x)
                
                # Render UI
                self.renderer.render_ui(
                    self.player,
                    self.level.name,
                    show_controls=self.state == GameState.PLAYING
                )
            
            # Render state overlays
            if self.state == GameState.PAUSED:
                self.renderer.render_pause()
            elif self.state == GameState.GAME_OVER:
                self.renderer.render_game_over()
            elif self.state == GameState.VICTORY:
                self.renderer.render_victory()
        
        self.renderer.flip()

    def run(self) -> None:
        """Run the main game loop.

        Continuously processes events, updates game state, renders the frame,
        and maintains the target framerate until the game is quit.
        """
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)
        
        self.quit()

    def quit(self) -> None:
        """Clean up and quit the game.

        Uninitializes pygame and exits the program.
        """
        pygame.quit()
        sys.exit()


def main() -> None:
    """Entry point for the game.

    Creates a Game instance and starts the main game loop.
    """
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
