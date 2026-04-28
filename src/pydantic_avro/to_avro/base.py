from typing import Literal, Optional

from pydantic import BaseModel

from pydantic_avro.to_avro.config import PYDANTIC_V2
from pydantic_avro.to_avro.types import AvroTypeConverter


class AvroBase(BaseModel):
    """This class provides functionality to convert a pydantic model to an Avro schema."""

    @classmethod
    def avro_schema(
        cls,
        by_alias: bool = True,
        namespace: Optional[str] = None,
        mode: Literal["validation", "serialization"] = "serialization",
    ) -> dict:
        """Returns the avro schema for the pydantic class

        :param by_alias: generate the schemas using the aliases defined, if any
        :param namespace: Provide an optional namespace string to use in schema generation
        :param mode: The mode for generating the schema. Use 'validation' for input validation
                     or 'serialization' for output serialization. Defaults to 'serialization'.
                     Only applicable for Pydantic v2.
        :return: dict with the Avro Schema for the model
        """
        pass

    @staticmethod
    def _avro_schema(schema: dict, namespace: str, avro_type_handler: AvroTypeConverter) -> dict:
        """Return the avro schema for the given pydantic schema"""
        pass
