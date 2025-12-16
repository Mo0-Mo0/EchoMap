from echomap.analysis.rules import rule_based_scores

while True:
    text = input("Comment> ")
    if not text:
        break
    scores = rule_based_scores(None, text)
    print(scores)


