from typing import Literal

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ExtraProperty(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    name: str
    is_required: bool | None = None
    options: list[str] | None = None
    options_limit: int | None = None


class CatalogEntry(BaseModel):
    type: str
    id: str
    name: str | None = None
    extra: list[ExtraProperty] | None = None


class AddonCatalogEntry(BaseModel):
    type: str
    id: str
    name: str


class ConfigEntry(BaseModel):
    key: str
    type: Literal["text", "number", "password", "checkbox", "select"]
    default: str | None = None
    title: str | None = None
    options: list[str] | None = None
    required: bool | None = None


class ResourceObject(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    name: str
    types: list[str]
    id_prefixes: list[str] | None = None


class BehaviorHints(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    adult: bool | None = None
    p2p: bool | None = None
    configurable: bool | None = None
    configuration_required: bool | None = None


class Manifest(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    id: str
    name: str
    description: str
    version: str
    resources: list[ResourceObject | str]
    types: list[str]
    catalogs: list[CatalogEntry]
    id_prefixes: list[str] | None = None
    addon_catalogs: list[AddonCatalogEntry] | None = None
    config: list[ConfigEntry] | None = None
    background: str | None = None
    logo: str | None = None
    contact_email: str | None = None
    behavior_hints: BehaviorHints | None = None
