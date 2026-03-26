from typing import Dict

from app.data.constants import AUXILIARIES, IRREGULAR_NOUNS, IRREGULAR_VERBS


def pluralize(word: str) -> dict:
    if word in IRREGULAR_NOUNS:
        return {"result": IRREGULAR_NOUNS[word], "rule": "irregular"}
    if len(word) > 1 and word.endswith("y") and word[-2] not in "aeiou":
        return {"result": word[:-1] + "ies", "rule": "y → ies"}
    if any(word.endswith(s) for s in ("s", "x", "z", "ch", "sh")):
        return {"result": word + "es", "rule": "sibilant → +es"}
    if len(word) > 1 and word.endswith("o") and word[-2] not in "aeiou":
        return {"result": word + "es", "rule": "consonant+o → +es"}
    if word.endswith("fe"):
        return {"result": word[:-2] + "ves", "rule": "f/fe → ves"}
    if word.endswith("f"):
        return {"result": word[:-1] + "ves", "rule": "f/fe → ves"}
    return {"result": word + "s", "rule": "regular → +s"}


def singularize(word: str) -> dict:
    if word in IRREGULAR_NOUNS:
        return {"result": IRREGULAR_NOUNS[word], "rule": "irregular"}
    if word.endswith("ies"):
        return {"result": word[:-3] + "y", "rule": "ies → y"}
    if word.endswith("ves"):
        return {"result": word[:-3] + "f", "rule": "ves → f"}
    if any(word.endswith(s) for s in ("sses", "zes", "xes", "ches", "shes")):
        return {"result": word[:-2], "rule": "sibilant+es → base"}
    if word.endswith("oes"):
        return {"result": word[:-2], "rule": "oes → o"}
    if word.endswith("es") and len(word) > 3:
        return {"result": word[:-1], "rule": "+es → base"}
    if word.endswith("s") and not word.endswith("ss") and len(word) > 2:
        return {"result": word[:-1], "rule": "regular -s → base"}
    return {"result": word, "rule": "no change"}


def verb_past(word: str) -> dict:
    for form, base in IRREGULAR_VERBS.items():
        if base == word and form not in {"is", "are", "am", "has", "does", "was", "were", "been", "had", "did"}:
            return {"result": form, "rule": "irregular"}
    if len(word) > 1 and word.endswith("y") and word[-2] not in "aeiou":
        return {"result": word[:-1] + "ied", "rule": "y → ied"}
    if word.endswith("e"):
        return {"result": word + "d", "rule": "e → +d"}
    if len(word) < 8 and len(word) > 1 and word[-1] not in "aeiou" and word[-2] in "aeiou":
        return {"result": word + word[-1] + "ed", "rule": "double consonant + ed"}
    return {"result": word + "ed", "rule": "regular → +ed"}


def verb_past_participle(word: str) -> dict:
    pp = {"write":"written","know":"known","take":"taken","give":"given","see":"seen","speak":"spoken","break":"broken","drive":"driven","choose":"chosen","draw":"drawn","fall":"fallen","fly":"flown","grow":"grown","hide":"hidden","ride":"ridden","rise":"risen","steal":"stolen","throw":"thrown","wake":"woken","wear":"worn","beat":"beaten","bite":"bitten","blow":"blown","bear":"borne","eat":"eaten","go":"gone","do":"done","drink":"drunk","ring":"rung","sing":"sung","sink":"sunk","swim":"swum","run":"run","come":"come","become":"become","bring":"brought","buy":"bought","catch":"caught","fight":"fought","teach":"taught","think":"thought","find":"found","make":"made","say":"said","tell":"told","feel":"felt","leave":"left","keep":"kept","send":"sent","understand":"understood","lose":"lost","win":"won","meet":"met","pay":"paid","hold":"held","lead":"led","stand":"stood","hear":"heard","build":"built","spend":"spent","deal":"dealt","dig":"dug","feed":"fed","hang":"hung","hurt":"hurt","mean":"meant","sell":"sold","shoot":"shot","shut":"shut","spread":"spread","bleed":"bled","creep":"crept","bend":"bent","lend":"lent","sit":"sat","sleep":"slept","cry":"cried"}
    if word in pp:
        return {"result": pp[word], "rule": "irregular past participle"}
    return verb_past(word)


def verb_gerund(word: str) -> dict:
    if word.endswith("ie"):
        return {"result": word[:-2] + "ying", "rule": "ie → ying"}
    if word.endswith("e") and not word.endswith(("ee", "oe")):
        return {"result": word[:-1] + "ing", "rule": "drop e + ing"}
    if len(word) < 8 and len(word) > 1 and word[-1] not in "aeiou" and word[-2] in "aeiou":
        return {"result": word + word[-1] + "ing", "rule": "double consonant + ing"}
    return {"result": word + "ing", "rule": "regular → +ing"}


def verb_3sg(word: str) -> dict:
    if len(word) > 1 and word.endswith("y") and word[-2] not in "aeiou":
        return {"result": word[:-1] + "ies", "rule": "y → ies"}
    if any(word.endswith(s) for s in ("s", "x", "z", "ch", "sh", "o")):
        return {"result": word + "es", "rule": "sibilant/o → +es"}
    return {"result": word + "s", "rule": "regular → +s"}


def comparative(word: str) -> dict:
    if len(word) > 1 and word.endswith("y") and word[-2] not in "aeiou":
        return {"result": word[:-1] + "ier", "rule": "y → ier"}
    if word.endswith("e"):
        return {"result": word + "r", "rule": "e → +r"}
    if len(word) <= 5 and len(word) > 1 and word[-1] not in "aeiou" and word[-2] in "aeiou":
        return {"result": word + word[-1] + "er", "rule": "double + er"}
    return {"result": word + "er", "rule": "→ +er"}


def superlative(word: str) -> dict:
    if len(word) > 1 and word.endswith("y") and word[-2] not in "aeiou":
        return {"result": word[:-1] + "iest", "rule": "y → iest"}
    if word.endswith("e"):
        return {"result": word + "st", "rule": "e → +st"}
    if len(word) <= 5 and len(word) > 1 and word[-1] not in "aeiou" and word[-2] in "aeiou":
        return {"result": word + word[-1] + "est", "rule": "double + est"}
    return {"result": word + "est", "rule": "→ +est"}


def neg_aux(word: str) -> dict:
    if word in AUXILIARIES:
        return {"result": AUXILIARIES[word]["negative"], "rule": "auxiliary negation"}
    return {"result": "not " + word, "rule": "prepend not"}


def contra_aux(word: str) -> dict:
    if word in AUXILIARIES:
        return {"result": AUXILIARIES[word]["contraction"], "rule": "contraction form"}
    return {"result": word + "n't", "rule": "append n't"}


def get_morph_forms(word: str) -> Dict[str, dict]:
    forms = {
        "plural": pluralize(word),
        "singular": singularize(word),
        "past tense": verb_past(word),
        "past participle": verb_past_participle(word),
        "gerund (-ing)": verb_gerund(word),
        "3rd person sg": verb_3sg(word),
        "comparative": comparative(word),
        "superlative": superlative(word),
    }
    if word in AUXILIARIES:
        forms["negative"] = neg_aux(word)
        forms["contraction"] = contra_aux(word)
    return forms


def morph_transform_token(token: dict) -> dict:
    lemma = token["lemma"]
    forms = {}
    if token["pos"] in {"NOUN", "PRON"}:
        forms["plural"] = pluralize(lemma)["result"]
        forms["singular"] = lemma
    if token["pos"] in {"VERB", "AUX"}:
        forms["base"] = lemma
        forms["past"] = verb_past(lemma)["result"]
        forms["past participle"] = verb_past_participle(lemma)["result"]
        forms["gerund"] = verb_gerund(lemma)["result"]
        forms["3sg"] = verb_3sg(lemma)["result"]
    if token["pos"] == "ADJ":
        forms["base"] = lemma
        forms["comparative"] = comparative(lemma)["result"]
        forms["superlative"] = superlative(lemma)["result"]
    if token["pos"] == "ADV":
        forms["adverb"] = token["text"].lower()
    return {**token, "forms": forms}
