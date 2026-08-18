from collections import defaultdict


def group_by_hash(results: list[dict]) -> dict:
    groups = defaultdict(list)
    for result in results:
        if result.get("mmh3"):
            groups[result["mmh3"]].append(result["url"])
    return dict(groups)
