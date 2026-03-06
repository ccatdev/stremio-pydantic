from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class SourceObject(BaseModel):
    url: str
    bytes: int | None = None


class ProxyHeaders(BaseModel):
    request: dict[str, str] | None = None
    response: dict[str, str] | None = None


class BehaviorHints(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    country_whitelist: list[str] | None = None
    not_web_ready: bool | None = None
    binge_group: str | None = None
    proxy_headers: ProxyHeaders | None = None
    video_hash: str | None = None
    video_size: int | None = None
    filename: str | None = None


class Subtitle(BaseModel):
    id: str
    url: str
    lang: str


class Stream(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    url: str | None = None
    yt_id: str | None = None
    info_hash: str | None = None
    file_idx: int | None = None
    file_must_include: str | None = None
    nzb_url: str | None = None
    servers: list[str] | None = None
    rar_urls: list[SourceObject] | None = None
    zip_urls: list[SourceObject] | None = None
    seven_zip_urls: list[SourceObject] | None = Field(default=None, alias="7zipUrls")
    tgz_urls: list[SourceObject] | None = None
    tar_urls: list[SourceObject] | None = None
    external_url: str | None = None

    name: str | None = None
    title: str | None = None
    description: str | None = None
    subtitles: list[Subtitle] | None = None
    sources: list[str] | None = None
    behavior_hints: BehaviorHints | None = None
