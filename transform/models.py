"""Modelos simples utilizados por Transform."""
from dataclasses import dataclass
from typing import Callable

import pandas as pd


@dataclass(frozen=True)
class TransformationRule:
    rule_id: str
    name: str
    column: str
    apply: Callable[[pd.Series], pd.Series]
    description: str
    enabled: bool = True
