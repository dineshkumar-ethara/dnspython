import enum
from typing import Type, TypeVar, Union
TIntEnum = TypeVar('TIntEnum', bound='IntEnum')

class IntEnum(enum.IntEnum):

    @classmethod
    def _missing_(cls, value):
        pass

    @classmethod
    def _check_value(cls, value):
        pass

    @classmethod
    def from_text(cls: Type[TIntEnum], text: str) -> TIntEnum:
        pass

    @classmethod
    def to_text(cls: Type[TIntEnum], value: int) -> str:
        pass

    @classmethod
    def make(cls: Type[TIntEnum], value: Union[int, str]) -> TIntEnum:
        """Convert text or a value into an enumerated type, if possible.

        *value*, the ``int`` or ``str`` to convert.

        Raises a class-specific exception if a ``str`` is provided that
        cannot be converted.

        Raises ``ValueError`` if the value is out of range.

        Returns an enumeration from the calling class corresponding to the
        value, if one is defined, or an ``int`` otherwise.
        """
        pass

    @classmethod
    def _maximum(cls):
        pass

    @classmethod
    def _short_name(cls):
        pass

    @classmethod
    def _prefix(cls):
        pass

    @classmethod
    def _extra_from_text(cls, text):
        pass

    @classmethod
    def _extra_to_text(cls, value, current_text):
        pass

    @classmethod
    def _unknown_exception_class(cls):
        pass