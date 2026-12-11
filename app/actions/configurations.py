import pydantic

from app.actions.core import AuthActionConfiguration, PullActionConfiguration, ExecutableActionMixin
from app.services.utils import FieldWithUIOptions, GlobalUISchemaOptions


class SpidertracksAuthConfig(AuthActionConfiguration, ExecutableActionMixin):
    """Credentials for your Spidertracks Account"""

    username: str
    password: pydantic.SecretStr

    ui_global_options = GlobalUISchemaOptions(
        order=["username", "password"],
    )


# The subject type Spidertracks positions have always carried.
DEFAULT_SUBJECT_TYPE = "aircraft"


class PullObservationsConfig(PullActionConfiguration):
    """Configuration for reading a Spidertracks feed."""

    default_lookback_days: int = FieldWithUIOptions(
        14,
        ge=1,
        le=30,
        title="Default lookback days",
        description="Days to look back on first fetch",
    )
    subject_type: str = FieldWithUIOptions(
        DEFAULT_SUBJECT_TYPE,
        title="Subject type",
        description=(
            "The EarthRanger subject type given to aircraft seen for the first time, for example plane "
            "or helicopter. Defaults to aircraft. Aircraft already in EarthRanger keep their type."
        ),
    )

    ui_global_options = GlobalUISchemaOptions(
        order=["default_lookback_days", "subject_type",],
    )

    @pydantic.validator("subject_type", pre=True)
    def _blank_subject_type_is_the_default(cls, value):
        if isinstance(value, str):
            value = value.strip()
        return value or DEFAULT_SUBJECT_TYPE
