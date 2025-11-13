from __future__ import annotations

# Imports Begin
import enum

# Imports End


class PooledObjectState(enum.Enum):

    # Class Fields Begin
    IDLE: object = None
    ALLOCATED: object = None
    EVICTION: object = None
    EVICTION_RETURN_TO_HEAD: object = None
    VALIDATION: object = None
    VALIDATION_PREALLOCATED: object = None
    VALIDATION_RETURN_TO_HEAD: object = None
    INVALID: object = None
    ABANDONED: object = None
    RETURNING: object = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End
