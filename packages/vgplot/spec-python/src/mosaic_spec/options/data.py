from __future__ import annotations

from mosaic_spec._gen import data as _data


class Data(_data._DataBaseOptions, closed=True):
    """Options common to all external data sources."""
