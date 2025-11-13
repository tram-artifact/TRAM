from __future__ import annotations

# Imports Begin
import numpy as np

# Imports End


class ClusteredDataGenerator:

    # Class Fields Begin
    unidg: "UniformDataGenerator" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def fillUniform(
        self, array: list[int], offset: int, length: int, Min: int, Max: int
    ) -> None:
        pass

    def fillClustered(
        self, array: list[int], offset: int, length: int, Min: int, Max: int
    ) -> None:
        pass

    def generateClustered(self, N: int, Max: int) -> list[int]:
        pass

    @staticmethod
    def main(args: list[str]) -> None:
        pass

    # Class Methods End
