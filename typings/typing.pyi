from typing import Any, TypeAlias

class TypeAliasType:
    @classmethod
    def __class_getitem__(cls, item: Any) -> "TypeAliasType": ...