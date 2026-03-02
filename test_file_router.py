"""Tests for file_router.py"""

import pytest
from file_router import EXTENSION_RULES, route_file


class TestExtensionRulesNonOverlapping:
    """EXTENSION_RULES must not assign any extension to more than one folder."""

    def test_no_duplicate_extensions(self):
        seen = {}
        for folder, extensions in EXTENSION_RULES:
            for ext in extensions:
                assert ext not in seen, (
                    f"Extension '{ext}' appears in both '{seen[ext]}' and '{folder}'"
                )
                seen[ext] = folder

    def test_pdf_appears_exactly_once(self):
        folders_with_pdf = [
            folder for folder, exts in EXTENSION_RULES if ".pdf" in exts
        ]
        assert len(folders_with_pdf) == 1, (
            f".pdf must appear in exactly one folder, found: {folders_with_pdf}"
        )


class TestRouteFile:
    def test_pdf_routes_to_letters(self):
        assert route_file("contract.pdf") == "Evidence/Letters"

    def test_jpg_routes_to_receipts(self):
        assert route_file("receipt.jpg") == "Evidence/Receipts"

    def test_jpeg_routes_to_receipts(self):
        assert route_file("receipt.jpeg") == "Evidence/Receipts"

    def test_png_routes_to_receipts(self):
        assert route_file("scan.png") == "Evidence/Receipts"

    def test_docx_routes_to_letters(self):
        assert route_file("letter.docx") == "Evidence/Letters"

    def test_unknown_extension_returns_none(self):
        assert route_file("archive.zip") is None

    def test_no_extension_returns_none(self):
        assert route_file("README") is None

    def test_case_insensitive_extension(self):
        assert route_file("LETTER.PDF") == "Evidence/Letters"
        assert route_file("PHOTO.JPG") == "Evidence/Receipts"

    def test_pdf_not_routed_to_receipts(self):
        assert route_file("receipt.pdf") != "Evidence/Receipts"
