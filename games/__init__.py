"""Pieces for games: a deck of cards with the backs of the old Windows card games, and everything on a Minesweeper board.

DRAWN maps a name to a drawing, AREA the same name to the part of the canvas it fills: (half width, half height, corner radius), or None
for a loose piece with nothing around it. build_games.py cuts pictures to that size, so that cards and tiles have no margin.
"""
from icons.kit import *                                # noqa: F401,F403

DRAWN, AREA = {}, {}
CARD = (.71, .96, .085)                                # 71 x 96, as cards have been on Windows since 1990
TILE = (.96, .96, .0)


def piece(name, area=None):
    def deco(fn):
        DRAWN[name], AREA[name] = fn, area
        return fn
    return deco


def outline(area, inset=0.0):
    w, h, r = area
    return rbox(-w+inset, -h+inset, w-inset, h-inset, max(r-inset*.6, .012))


from . import backs, cards, mines                      # noqa: E402,F401
