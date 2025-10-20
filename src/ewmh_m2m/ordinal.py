from enum import Enum


class Ordinal(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3

    @classmethod
    def get(cls, v: str):
        if v.upper()[0] == 'E':
            return Ordinal.EAST
        if v.upper()[0] == 'W':
            return Ordinal.WEST
        if v.upper()[0] == 'N':
            return Ordinal.NORTH
        if v.upper()[0] == 'S':
            return Ordinal.SOUTH
        raise TypeError("No direction match with '{}'".format(v))

    def __str__(self):
        return self.name

    @property
    @property
    def opposite(self):
        """TODO: Implement this function"""
        opposite_value = (self.value + 2) % 4
        return Ordinal(opposite_value)
