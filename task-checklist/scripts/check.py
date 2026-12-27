"""Verify a task ledger against local evidence and the reviewed revision."""
import json
import re
from localcheck import digest, fields, items, label, local, require, run, string


def has_content(raw):
    """Treat Unicode whitespace, BOMs and invisible formatting as blank text."""
    if not raw.strip():
        return False
    if raw.startswith((b"\xff\xfe\0\0", b"\0\0\xfe\xff")):
        enc = "utf-32"
    elif raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        enc = "utf-16"
    else:
        enc = "utf-8-sig"
    try:
        return bool(label(raw.decode(enc).replace("\0", "")))
    except UnicodeDecodeError:
        # Non-text artifacts are checked by byte length and digest only.
        return True


def check(root, doc):
    fields(doc, "author require_independent tasks review")
    author = label(string(doc["author"]))
    require(type(doc["require_independent"]) is bool, "require_independent must be boolean")
    errors, checks, seen = [], [], set()
    artifacts = set()
    for row in items(doc["tasks"]):
        fields(row, "id criterion status evidence")
        key = string(row["id"]).strip()
        require(label(key) not in seen, "duplicate task id")
        seen.add(label(key))
        string(row["criterion"])
        require(row["status"] in ("open", "blocked", "done"), "unknown status")
        if row["status"] != "done":
            errors.append(key + ": unfinished")
        require(isinstance(row["evidence"], list), "evidence must be a list")
        if not row["evidence"]:
            errors.append(key + ": no evidence")
        for n, ev in enumerate(row["evidence"], 1):
            fields(ev, "file sha256 observation command exit")
            string(ev["observation"])
            require(re.fullmatch("[0-9a-f]{64}", string(ev["sha256"])), "invalid SHA-256")
            if ev["command"] is None:
                require(ev["exit"] is None, "file evidence needs null exit")
            else:
                string(ev["command"])
                require(type(ev["exit"]) is int, "integer exit required")
                if ev["exit"] != 0:
                    errors.append(key + ": recorded command failed")
            raw = local(root, ev["file"]).read_bytes()
            actual = digest(raw)
            artifacts.add(actual)
            checks.append(dict(task=key, evidence=n, actual_sha256=actual))
            if not has_content(raw) or actual != ev["sha256"]:
                errors.append(f"{key} evidence {n}: empty or changed")
    body = {k: v for k, v in doc.items() if k != "review"}
    frozen = digest(json.dumps(body, sort_keys=True, separators=(",", ":")).encode())
    checks.append(dict(revision=frozen))
    review = doc["review"]
    if review is None:
        if doc["require_independent"]:
            errors.append("independent review missing")
        checks.append(dict(review="none"))
    else:
        fields(review, "kind reviewer revision verdict file sha256")
        kind = review["kind"]
        require(kind in ("independent", "self"), "unknown review kind")
        other = label(string(review["reviewer"]))
        if kind == "independent" and other == author:
            errors.append("same reviewer")
        if doc["require_independent"] and kind != "independent":
            errors.append("independent review required")
        if review["revision"] != frozen or review["verdict"] != "pass":
            errors.append("review stale or not passed")
        raw = local(root, review["file"]).read_bytes()
        review_hash = digest(raw)
        if kind == "independent" and review_hash in artifacts:
            errors.append("independent review duplicates task evidence")
        if not has_content(raw) or review_hash != review["sha256"]:
            errors.append("review record changed or empty")
        checks.append(dict(review=kind, identity_verified=False))
    return errors, checks


if __name__ == "__main__":
    raise SystemExit(run(check))
