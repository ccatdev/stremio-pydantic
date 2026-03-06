from pydantic import BaseModel

from .meta import Meta, MetaPreview
from .stream import Stream


class MetaResponse(BaseModel):
    meta: Meta


class CatalogResponse(BaseModel):
    metas: list[MetaPreview]


class StreamResponse(BaseModel):
    streams: list[Stream]
