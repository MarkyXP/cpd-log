import json
from dataclasses import dataclass
from typing import List


@dataclass
class CPD_Category:
    id: int
    name: str
    min_hrs: int


@dataclass
class CPD_Activity_Type:
    id: int
    name: str
    limit_hrs: int | None = None


@dataclass
class Config:
    CPD_Categories: List[CPD_Category]
    CPD_Activity_Types: List[CPD_Activity_Type]


with open("app/core/config.json", "r") as f:
    _config_json = json.load(f)

CONFIG = Config(
    CPD_Categories=[CPD_Category(**item) for item in _config_json["CPD_Categories"]],
    CPD_Activity_Types=[
        CPD_Activity_Type(**item) for item in _config_json["CPD_Activity_Types"]
    ],
)
