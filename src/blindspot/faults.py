"""The fault generator.

Invents faults for a setup from a random seed. It must never see the mapper,
its prompt or its list. Kept in a separate module so that the separation is
visible in the code and not only in the write-up.
"""


def generate_faults(setup_description: str, seed: int) -> list[dict]:
    """Return seeded faults for a setup, with ground truth about detectability."""
    raise NotImplementedError
