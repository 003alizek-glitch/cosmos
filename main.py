"""Space Explorer - 3D Space Exploration Game
Entry point for the game.
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game.app import SpaceExplorerApp


def main():
    """Main entry point."""
    print("Starting Space Explorer...")
    print("Controls:")
    print("  W/S: Forward/Backward thrust")
    print("  A/D: Yaw left/right")
    print("  Q/E: Roll left/right")
    print("  Arrow Up/Down: Pitch up/down")
    print("  Space: Boost")
    print("  Shift: Brake")
    print("  H: Toggle help")
    print("  Esc: Quit")
    print()

    app = SpaceExplorerApp()
    app.run()


if __name__ == "__main__":
    main()
