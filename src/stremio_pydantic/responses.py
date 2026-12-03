from stremio_pydantic.subtitle import Subtitle

from .base import StremioBaseModel
from .meta import Meta, MetaPreview
from .stream import Stream


class MetaResponse(StremioBaseModel):
    meta: Meta


class CatalogResponse(StremioBaseModel):
    metas: list[MetaPreview]


class StreamResponse(StremioBaseModel):
    streams: list[Stream]


class SubtitleResponse(StremioBaseModel):
    subtitles: list[Subtitle]
