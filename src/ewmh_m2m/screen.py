from typing import Set, Iterable, Dict, List, Optional

import xpybutil.xinerama

from ewmh_m2m.geometry import Geometry
from ewmh_m2m.ordinal import Ordinal


def get_screens() -> Set[Geometry]:
    """Get the list of active screens.
    Its geometry represents each screen."""
    return {Geometry(x=s[0], y=s[1], w=s[2], h=s[3]) for s in xpybutil.xinerama.get_monitors()}


def get_sibling_screens(current: Geometry, screens: Iterable[Geometry]) -> Dict[Ordinal, List[Geometry]]:
    """Given a screen and the list of active screens, return the sibling ones.

    Each list is ordered from the nearest screen to the furthest one.
    """
    horizontal_screens = [g for g in screens if current.horizontally_overlap(g)]
    vertical_screens = [g for g in screens if current.vertically_overlap(g)]
    return {
        Ordinal.SOUTH: sorted([g for g in vertical_screens if g.y > current.y], key=lambda g: g.y),
        Ordinal.NORTH: sorted([g for g in vertical_screens if g.y < current.y], key=lambda g: -1 * g.y),
        Ordinal.EAST: sorted([g for g in horizontal_screens if g.x > current.x], key=lambda g: g.x),
        Ordinal.WEST: sorted([g for g in horizontal_screens if g.x < current.x], key=lambda g: -1 * g.x)
    }


def get_sibling_screen(siblings: Dict[Ordinal, List[Geometry]], direction:
    Ordinal, no_wrap: bool) ->Optional[Geometry]:
    """TODO: Implement this function"""
    screens_in_direction = siblings.get(direction, [])
    
    if screens_in_direction:
        return screens_in_direction[0]  # Return the nearest screen in that direction
    
    if no_wrap:
        return None
    
    # Wrap around to the opposite direction
    opposite_direction_map = {
        Ordinal.NORTH: Ordinal.SOUTH,
        Ordinal.SOUTH: Ordinal.NORTH,
        Ordinal.EAST: Ordinal.WEST,
        Ordinal.WEST: Ordinal.EAST
    }
    
    opposite_direction = opposite_direction_map.get(direction)
    if opposite_direction:
        opposite_screens = siblings.get(opposite_direction, [])
        if opposite_screens:
            return opposite_screens[-1]  # Return the furthest screen in opposite direction
    
    return None

