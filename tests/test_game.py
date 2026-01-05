"""Unit tests for game module."""

import pytest
import pygame
from unittest.mock import MagicMock, patch
from src.game import Game, GameState


class TestGameState:
    """Test GameState enumeration."""

    def test_game_states_exist(self):
        """Test all game states exist.

        Verifies that all expected game states (TITLE, PLAYING, PAUSED,
        GAME_OVER, VICTORY) are defined in the GameState enum.
        """
        assert GameState.TITLE is not None
        assert GameState.PLAYING is not None
        assert GameState.PAUSED is not None
        assert GameState.GAME_OVER is not None
        assert GameState.VICTORY is not None

    def test_game_states_are_unique(self):
        """Test game states are unique.

        Ensures each game state has a distinct value to prevent
        ambiguous state comparisons.
        """
        states = [
            GameState.TITLE,
            GameState.PLAYING,
            GameState.PAUSED,
            GameState.GAME_OVER,
            GameState.VICTORY
        ]
        assert len(states) == len(set(states))


class TestGame:
    """Test Game class."""

    @pytest.fixture
    def game(self):
        """Create a Game instance.

        Yields:
            Game: A fresh Game instance for testing.

        Note:
            Cleanup is handled automatically. Does not call quit() as it exits.
        """
        game = Game()
        yield game
        # Clean up (don't call quit as it exits)

    def test_initialization(self, game):
        """Test game initializes correctly.

        Args:
            game: The Game fixture instance.

        Verifies all core game components are initialized: screen, clock,
        running state, game state, renderer, input handler, level, and player.
        """
        assert game.screen is not None
        assert game.clock is not None
        assert game.running == True
        assert game.state == GameState.TITLE
        assert game.renderer is not None
        assert game.input_handler is not None
        assert game.level is not None
        assert game.player is not None

    def test_load_level(self, game):
        """Test level loading.

        Args:
            game: The Game fixture instance.

        Verifies that _load_level() properly initializes both the level
        and player objects.
        """
        game._load_level()
        assert game.level is not None
        assert game.player is not None

    def test_spawn_player(self, game):
        """Test player spawning.

        Args:
            game: The Game fixture instance.

        Verifies that _spawn_player() moves the player to the level's
        designated spawn point coordinates.
        """
        initial_x = game.player.x
        game.level.set_spawn_point(500, 400)
        game._spawn_player()
        assert game.player.x == 500
        assert game.player.y == 400

    def test_handle_quit_event(self, game):
        """Test handling quit event.

        Args:
            game: The Game fixture instance.

        Verifies that posting a QUIT event and calling handle_events()
        sets the game's running flag to False.
        """
        event = pygame.event.Event(pygame.QUIT)
        pygame.event.post(event)
        game.handle_events()
        assert game.running == False

    def test_update_title_to_playing(self, game):
        """Test transitioning from title to playing.

        Args:
            game: The Game fixture instance.

        Verifies that pressing jump while on the title screen transitions
        the game state from TITLE to PLAYING.
        """
        game.state = GameState.TITLE
        game.input_handler.just_pressed["jump"] = True
        game.update_title()
        assert game.state == GameState.PLAYING

    def test_update_playing_pause(self, game):
        """Test pausing during play.

        Args:
            game: The Game fixture instance.

        Verifies that pressing pause while playing transitions
        the game state from PLAYING to PAUSED.
        """
        game.state = GameState.PLAYING
        game.input_handler.just_pressed["pause"] = True
        game.update_playing()
        assert game.state == GameState.PAUSED

    def test_update_playing_restart(self, game):
        """Test restart during play.

        Args:
            game: The Game fixture instance.

        Verifies that pressing restart while playing respawns the player
        at the level's designated spawn point.
        """
        game.state = GameState.PLAYING
        game.player.x = 500  # Move player
        game.input_handler.just_pressed["restart"] = True
        game.update_playing()
        # Player should be respawned at spawn point
        assert game.player.x == game.level.spawn_point[0]

    def test_update_playing_movement(self, game):
        """Test player movement during play.

        Args:
            game: The Game fixture instance.

        Verifies that holding move_right while playing causes the player
        to have non-zero velocity or change position.
        """
        game.state = GameState.PLAYING
        game.input_handler.pressed_keys["move_right"] = True
        initial_x = game.player.x
        game.update_playing()
        # Player velocity should be set
        assert game.player.velocity_x != 0 or game.player.x != initial_x

    def test_update_playing_jump(self, game):
        """Test player jump during play.

        Args:
            game: The Game fixture instance.

        Verifies that pressing jump while on the ground causes the player
        to have negative vertical velocity or leave the ground.
        """
        game.state = GameState.PLAYING
        game.player.on_ground = True
        game.input_handler.just_pressed["jump"] = True
        game.update_playing()
        # Player should have jumped
        assert game.player.velocity_y < 0 or not game.player.on_ground

    def test_update_playing_timeline_switch(self, game):
        """Test timeline switching during play.

        Args:
            game: The Game fixture instance.

        Verifies that pressing switch_timeline while playing toggles
        the player's current timeline to a different value.
        """
        game.state = GameState.PLAYING
        from src.constants import TIMELINE_A, TIMELINE_B
        initial_timeline = game.player.current_timeline
        game.input_handler.just_pressed["switch_timeline"] = True
        game.update_playing()
        assert game.player.current_timeline != initial_timeline

    def test_update_playing_death(self, game):
        """Test game over on player death.

        Args:
            game: The Game fixture instance.

        Verifies that when the player dies during gameplay, the game
        state transitions to GAME_OVER.
        """
        game.state = GameState.PLAYING
        game.player.die()
        game.update_playing()
        assert game.state == GameState.GAME_OVER

    def test_update_paused_unpause(self, game):
        """Test unpausing.

        Args:
            game: The Game fixture instance.

        Verifies that pressing pause while paused transitions
        the game state from PAUSED back to PLAYING.
        """
        game.state = GameState.PAUSED
        game.input_handler.just_pressed["pause"] = True
        game.update_paused()
        assert game.state == GameState.PLAYING

    def test_update_game_over_restart(self, game):
        """Test restart from game over.

        Args:
            game: The Game fixture instance.

        Verifies that pressing restart from the game over screen
        transitions to PLAYING state and revives the player.
        """
        game.state = GameState.GAME_OVER
        game.input_handler.just_pressed["restart"] = True
        game.update_game_over()
        assert game.state == GameState.PLAYING
        assert game.player.alive

    def test_update_victory_restart(self, game):
        """Test restart from victory.

        Args:
            game: The Game fixture instance.

        Verifies that pressing restart from the victory screen
        transitions the game state back to PLAYING.
        """
        game.state = GameState.VICTORY
        game.input_handler.just_pressed["restart"] = True
        game.update_victory()
        assert game.state == GameState.PLAYING

    def test_update_dispatches_to_correct_state(self, game):
        """Test update dispatches to correct state handler.

        Args:
            game: The Game fixture instance.

        Verifies that calling update() for each game state does not
        raise any exceptions and properly dispatches to state handlers.
        """
        for state in GameState:
            game.state = state
            game.update()  # Should not crash

    def test_render_all_states(self, game):
        """Test rendering all states.

        Args:
            game: The Game fixture instance.

        Verifies that calling render() for each game state does not
        raise any exceptions.
        """
        for state in GameState:
            game.state = state
            game.render()  # Should not crash

    def test_update_playing_no_player(self, game):
        """Test update playing with no player.

        Args:
            game: The Game fixture instance.

        Verifies that update_playing() handles the case where
        the player object is None without raising exceptions.
        """
        game.state = GameState.PLAYING
        game.player = None
        game.update_playing()  # Should not crash

    def test_update_playing_no_level(self, game):
        """Test update playing with no level.

        Args:
            game: The Game fixture instance.

        Verifies that update_playing() handles the case where
        the level object is None without raising exceptions.
        """
        game.state = GameState.PLAYING
        game.level = None
        game.update_playing()  # Should not crash
