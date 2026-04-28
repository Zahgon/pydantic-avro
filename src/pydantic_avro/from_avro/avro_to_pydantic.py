import json
from typing import Optional

from pydantic_avro.from_avro.class_registery import ClassRegistry
from pydantic_avro.from_avro.types import get_pydantic_type


def validate_schema(schema: dict) -> None:
    pass


def avsc_to_pydantic(schema: dict) -> str:
    """Generate python code of pydantic of given Avro Schema"""
    pass


def convert_file(avsc_path: str, output_path: Optional[str] = None):
    pass
