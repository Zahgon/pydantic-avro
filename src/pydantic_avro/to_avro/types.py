from copy import deepcopy
from typing import Any, Dict, List, Optional, Set

from pydantic_avro.to_avro.config import DEFS_NAME

STRING_TYPE_MAPPING = {
    "date-time": {
        "type": "long",
        "logicalType": "timestamp-micros",
    },
    "date": {
        "type": "int",
        "logicalType": "date",
    },
    "time": {
        "type": "long",
        "logicalType": "time-micros",
    },
    "uuid": {
        "type": "string",
        "logicalType": "uuid",
    },
    "binary": "bytes",
}

AVRO_TYPE_MAPPING = {
    "timestamp-millis": {
        "type": "long",
        "logicalType": "timestamp-millis",
    },
    "timestamp-micros": {
        "type": "long",
        "logicalType": "timestamp-micros",
    },
    "time-millis": {
        "type": "int",
        "logicalType": "time-millis",
    },
    "time-micros": {
        "type": "long",
        "logicalType": "time-micros",
    },
    "decimal": {
        "type": "bytes",
        "logicalType": "decimal",
    },
    "uuid": {
        "type": "string",
        "logicalType": "uuid",
    },
    "int": "int",
    "long": "long",
    "float": "float",
    "double": "double",
    "boolean": "boolean",
    "bytes": "bytes",
    "string": "string",
    "null": "null",
    "date": {
        "type": "int",
        "logicalType": "date",
    },
}

PRIMITVE_TYPES = ["int", "long", "float", "double", "boolean", "null"]


def get_definition(ref: str, schema: dict):
    """Reading definition of base schema for nested structs"""
    pass


def set_nullability(avro_type_dict: dict) -> dict:
    """Set the nullability of the field"""
    pass


def null_to_first_element(avro_type_dict: dict) -> dict:
    """Set the null as the first element in the list as per avro schema requirements"""
    pass


class AvroTypeConverter:
    """Converts Pydantic schema to AVRO schema."""

    def __init__(self, schema: dict):
        self.root_schema = schema
        self.classes_seen: Set[str] = set()

    def fields_to_avro_dicts(self, parent_schema: dict) -> List[dict]:
        """Converts fields from the schema to AVRO and returns them as a list of dictionaries.

        :param parent_schema: The parent schema of the field (not the root schema for nested models)
        """
        pass

    def _get_avro_type_dict(self, field_props: dict) -> dict:
        """Returns a type of a single field"""
        pass

    def _get_avro_type(self, field_props: dict, avro_type_dict: dict) -> dict:
        """Returns AVRO type of a single field"""
        pass

    def _handle_references(self, r: str, avro_type_dict: dict) -> dict:
        """Finds the type of a reference field"""
        pass

    @staticmethod
    def _string_to_avro(f: Optional[str]):
        """Returns a type of a string field"""
        pass

    @staticmethod
    def _integer_to_avro(field_props: dict) -> str:
        """Returns a type of an integer field"""
        pass

    def _object_to_avro(self, field_props: dict) -> dict:
        """Returns a type of an object field"""
        pass

    def _should_propagate_avro_type(self, union_element: dict, parent_avro_type: str) -> bool:
        """Determine if parent avro_type should be propagated to this union element"""
        pass

    def _union_to_avro(self, field_props: list, avro_type_dict: dict, discriminator: Optional[dict] = None, parent_avro_type: Optional[str] = None) -> dict:
        """Returns a type of a union field, including discriminated unions"""
        pass

    def _tuple_to_avro(self, field_props: dict, avro_type_dict: dict) -> dict:
        """Returns a type of a tuple field"""
        pass

    def _array_to_avro(self, field_props: dict, avro_type_dict: dict) -> dict:
        """Returns a type of an array field"""
        pass

    def _discriminated_union_to_avro(self, variants: list, avro_type_dict: dict, discriminator: dict) -> dict:
        """Handles discriminated unions with a discriminator field"""
        pass
