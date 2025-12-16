from typing import Dict
from echomap.utils.text import tokenize, phrase_tokens_match
import yaml
from pathlib import Path


CONFIG_PATH = Path(__file__).resolve().parent[2] / "config" / "rules.yml"


def load_rules() -> dict:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


RULES = load_rules()


def rule_based_scores(article_text: str | None, comment_text: str) -> Dict[str, float]:
    return {
        "template_propaganda_score": 0.0,
        "fake_news_style_score": fake_news_style_score(comment_text, rules=RULES),
        "off_topic_politics_score": off_topic_politics_score(article_text, comment_text, rules=RULES),
    }


def token_overlap_ratio(a: list[str], b: list[str]) -> float:
    if not a or not b:
        return 0.0

    set_article = set(a)
    set_comment = set(b)

    return len(set_article & set_comment) / len(set_comment)


def fake_news_style_score(comment_text: str, rules: dict) -> float:
    return 0.0


def off_topic_politics_score(
    article_text: str | None,
    comment_text: str,
    rules: dict,
) -> float:
    if not article_text:
        return 0.0

    article_tokens = tokenize(article_text)
    comment_tokens = tokenize(comment_text)

    overlap = token_overlap_ratio(article_tokens, comment_tokens)

    # base score: low overlap => high off-topic
    score = 1.0 - overlap

    # boost if generic politics present
    for kw in rules.get("off_topic_keywords", []):
        if any(t.startswith(kw) for t in comment_tokens):
            score += 0.2
            break

    return min(score, 1.0)