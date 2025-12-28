"""Pytest configuration and fixtures."""

import pytest
import os
import sys
from unittest.mock import MagicMock, patch

# Set up dummy drivers for headless testing BEFORE any pygame imports
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# Pre-initialize pygame module mocks if needed
_pygame_initialized = False


def _safe_pygame_init():
    """Safely initialize pygame, handling headless environments."""
    global _pygame_initialized
    if _pygame_initialized:
        return
    
    import pygame
    pygame.init()
    
    try:
        pygame.display.set_mode((100, 100), pygame.HIDDEN if hasattr(pygame, 'HIDDEN') else 0)
    except (pygame.error, Exception):
        # Create mock display for headless
        pass
    
    _pygame_initialized = True


@pytest.fixture(scope="session", autouse=True)
def init_pygame():
    """Initialize pygame once for all tests."""
    _safe_pygame_init()
    yield


@pytest.fixture
def mock_surface():
    """Create a mock pygame surface for testing."""
    import pygame
    _safe_pygame_init()
    return pygame.Surface((800, 600))
