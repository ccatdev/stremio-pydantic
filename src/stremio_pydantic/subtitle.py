from pydantic.networks import HttpUrl

from stremio_pydantic.base import StremioBaseModel


class Subtitle(StremioBaseModel):
    id: str
    url: HttpUrl
    lang: str  # TODO: should be ISO 639-2
    label: str
