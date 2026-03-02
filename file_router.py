"""
File routing module.

Maps file extensions to destination folders using EXTENSION_RULES.
Each extension appears in exactly one folder entry so that route_file()
always produces a deterministic result.

Folder semantics
----------------
Evidence/Receipts  – image-based receipts (.jpg, .jpeg, .png, .gif, .bmp)
Evidence/Letters   – formal document files (.pdf, .doc, .docx, .odt, .txt)
"""

# Each extension must appear in at most one entry so that route_file()
# never has to rely on list ordering for correctness.
EXTENSION_RULES = [
    ("Evidence/Receipts", {".jpg", ".jpeg", ".png", ".gif", ".bmp"}),
    ("Evidence/Letters", {".pdf", ".doc", ".docx", ".odt", ".txt"}),
]


def route_file(filename: str) -> str | None:
    """Return the destination folder for *filename*, or None if unknown.

    Iterates EXTENSION_RULES and returns the folder associated with the
    file's extension (case-insensitive).  Because each extension appears in
    at most one rule, the result is deterministic regardless of list order.
    """
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    for folder, extensions in EXTENSION_RULES:
        if ext in extensions:
            return folder
    return None
