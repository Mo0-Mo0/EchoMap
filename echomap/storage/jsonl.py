import json
from dataclasses import asdict
from typing import Iterable
from echomap.models.comment import Comment


def save_comment_json(path: str, comments: Iterable[Comment]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for comment in comments:
            f.write(json.dumps(asdict(comment), ensure_ascii=False) + "\n")
