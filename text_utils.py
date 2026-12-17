"""
text_utils.py
-------------
Small helper functions to clean up text before sending it anywhere.

Phase 4 (Text Processing) from the project spec.
"""


def clean_text(text):
    """
    Strips extra whitespace and returns None if the text is empty.
    This stops us from wasting an API call on empty/silent input.
    """
    if text is None:
        return None
    text = text.strip()
    if text == "":
        return None
    return text


# Quick test
if __name__ == "__main__":
    print(clean_text("   hello there   "))   # -> "hello there"
    print(clean_text("   "))                 # -> None
    print(clean_text(""))                    # -> None
