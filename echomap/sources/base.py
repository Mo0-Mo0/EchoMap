from typing import Protocol, Iterable
from echomap.models.comment import Comment


class CommentSource(Protocol):
    def iter_comment(self, limit: int | None = None) -> Iterable[Comment]:
        ...
