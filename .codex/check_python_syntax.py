"""Comprueba sintaxis de archivos Python candidatos sin ejecutarlos."""

import json
import stat
import sys
import warnings
from pathlib import Path


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeError):
        return _report("invalid_input", 2)
    if not isinstance(event, dict):
        return _report("invalid_input", 2)
    if "paths" not in event:
        return _report("incomplete_input", 2)
    paths = event["paths"]
    if not isinstance(paths, list) or any(
        not isinstance(path, str) or not path or "\0" in path for path in paths
    ):
        return _report("invalid_input", 2)

    errors = []
    try:
        root = Path(__file__).resolve().parent.parent
    except (OSError, ValueError, RuntimeError):
        return _report(
            "errors", 1, detected=len(paths), errors=[{"kind": "inspection"}]
        )

    applicable = set()
    excluded = missing = duplicates = 0
    for raw_path in paths:
        path, outcome = _resolve_candidate(raw_path, root)
        if outcome == "excluded":
            excluded += 1
        elif outcome == "missing":
            missing += 1
        elif path is None:
            errors.append({"kind": "inspection"})
        elif path in applicable:
            duplicates += 1
        else:
            applicable.add(path)

    counts = {
        "detected": len(paths),
        "applicable": len(applicable),
        "excluded": excluded,
        "missing": missing,
        "duplicates": duplicates,
    }
    if not applicable and not errors:
        return _report("not_applicable", 0, **counts)

    compiled = 0
    for path in sorted(applicable):
        display_path = path.relative_to(root).as_posix()
        try:
            source = path.read_bytes()
        except OSError:
            errors.append({"kind": "read", "path": display_path})
            continue
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                compile(
                    source, "<archivo del proyecto>", "exec", dont_inherit=True
                )
        except SyntaxError as error:
            errors.append({
                "kind": "syntax",
                "path": display_path,
                "line": error.lineno,
                "column": error.offset,
            })
        else:
            compiled += 1
    return _report(
        "errors" if errors else "ok",
        1 if errors else 0,
        compiled=compiled,
        errors=errors,
        **counts,
    )


def _resolve_candidate(
    raw_path: str, root: Path
) -> tuple[Path | None, str]:
    candidate = root / raw_path
    if not _allowed(candidate, root):
        return None, "excluded"
    try:
        resolved = candidate.resolve(strict=True)
        if not _allowed(resolved, root):
            return None, "excluded"
        if not stat.S_ISREG(resolved.stat().st_mode):
            return None, "excluded"
    except (FileNotFoundError, NotADirectoryError):
        return None, "missing"
    except (OSError, ValueError, RuntimeError):
        return None, "inspection"
    return resolved, "applicable"


def _allowed(path: Path, root: Path) -> bool:
    if not path.is_relative_to(root) or path.suffix.lower() != ".py":
        return False
    parts = path.relative_to(root).parts
    return (
        len(parts) >= 2
        and parts[0] in {"framework", "tests"}
        and ".." not in parts
    )


def _report(
    status: str,
    code: int,
    *,
    detected: int = 0,
    applicable: int = 0,
    compiled: int = 0,
    excluded: int = 0,
    missing: int = 0,
    duplicates: int = 0,
    errors: list[dict[str, str | int | None]] | None = None,
) -> int:
    failures = errors or []
    print(json.dumps({
        "status": status,
        "detected": detected,
        "applicable": applicable,
        "compiled": compiled,
        "excluded": excluded,
        "missing": missing,
        "duplicates": duplicates,
        "failed": len(failures),
        "errors": failures,
    }))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
