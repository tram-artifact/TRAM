from __future__ import annotations

# Imports Begin
from abc import ABC
from src.main.org.apache.commons.fileupload.RequestContext import RequestContext

# Imports End


class UploadContext(RequestContext, ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def contentLength(self) -> int:
        pass

    # Class Methods End
