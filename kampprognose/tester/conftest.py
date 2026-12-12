"""Kampprognosens mappe på sys.path, så testene importerer modulene som skriptene gjør."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
