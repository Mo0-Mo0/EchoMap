import pytest                                                                                                                                                                                                                                                                                                                                                   pytest
from echomap.models.comment import Comment


def test_comment_creation():
    c = Comment(
        source="test",
        article_url="http://example.com",
        article_title=None,
        article_text=None,
        comment_id="1",
        parent_id=None,
        author_id_hash=None,
        timestamp=None,
        text="Hello world",
    )

    assert c.text=="Hello world"

