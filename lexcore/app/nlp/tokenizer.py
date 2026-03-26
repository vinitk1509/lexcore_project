import re
from typing import Dict, List

TOKEN_RE = re.compile(r"[A-Za-z]+|[0-9]+(?:\.[0-9]+)?|[.,!?;:'\"()\-]")


def tokenize(text: str) -> List[Dict[str, int | str]]:
    tokens = []
    for match in TOKEN_RE.finditer(text):
        tokens.append({"text": match.group(0), "start": match.start(), "end": match.end()})
    return tokens
