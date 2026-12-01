from datetime import datetime
from enum import StrEnum, auto

from pydantic import BaseModel, HttpUrl

from .stream import Stream


class TrailerType(StrEnum):
    TRAILER = "Trailer"
    CLIP = "Clip"


class Trailer(BaseModel):
    source: str
    type: TrailerType


class MetaType(StrEnum):
    META = auto()
    SERIES = auto()
    CHANNEL = auto()
    TV = auto()


class MetaLink(BaseModel):
    name: str
    category: str
    url: str


class MetaPreview(BaseModel):
    id: str
    type: str | MetaType
    name: str

    poster: HttpUrl
    posterShape: str | None = None

    genres: list[str] | None = None
    imdbRating: str | None = None
    releaseInfo: str | None = None

    director: list[str] | None = None
    cast: list[str] | None = None

    links: list[MetaLink] | None = None
    description: str | None = None
    trailers: list[Trailer] | list[Stream] | None = None


class Video(BaseModel):
    id: str
    title: str
    released: datetime | None = None
    thumbnail: str | None = None
    streams: list[Stream] | None = None
    available: bool | None = None
    episode: int | None = None
    season: int | None = None
    trailers: list[Stream] | None = None
    overview: str | None = None


class BehaviorHints(BaseModel):
    defaultVideoId: str | None = None


class Meta(MetaPreview):
    poster: HttpUrl | None = None  # type: ignore[assignment]

    background: str | None = None
    logo: str | None = None

    released: datetime | None = None
    videos: list[Video] | None = None

    runtime: str | None = None
    language: str | None = None
    country: str | None = None
    awards: str | None = None
    website: HttpUrl | None = None

    behaviorHints: BehaviorHints | None = None
