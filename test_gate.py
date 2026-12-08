"""Self-test: the gate rejects empty, whitespace-only, overlong and multi-line."""

import main


def rejects(text: str) -> None:
    try:
        main.validate_entry(text)
    except AssertionError:
        return
    raise AssertionError(f"gate accepted invalid entry: {text!r}")


def test_gate() -> None:
    assert main.validate_entry(main.ENTRY) == main.ENTRY
    assert main.validate_entry("x" * 200) == "x" * 200

    rejects("")
    rejects(" \t\r\n ")
    rejects("x" * 201)
    rejects("one\ntwo")
    rejects("one\rtwo")


if __name__ == "__main__":
    test_gate()
    print("gate self-test: ok")
