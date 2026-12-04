"""Pydantic models for every AgencyZoom request and response schema.

Attributes are snake_case; the camelCase API names work too::

    LeadSearchRequest(page_size=50) == LeadSearchRequest(pageSize=50)
"""

from ._base import AgencyZoomModel
from ._generated import *  # noqa: F403
from ._generated import __all__ as _generated_all
from ._legacy import *  # noqa: F403
from ._legacy import __all__ as _legacy_all

__all__ = ["AgencyZoomModel", *_generated_all, *_legacy_all]
