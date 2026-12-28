"""The mapper.

Reads a setup description and returns a frozen list of candidate blind spots.
It must never see the fault generator, its seeds or its output.
"""


def map_blind_spots(setup_description: str) -> list[dict]:
    """Return candidate blind spots for a setup.

    Each item is expected to carry what can go wrong, where, and why no
    existing signal would reflect it.
    """
    raise NotImplementedError
