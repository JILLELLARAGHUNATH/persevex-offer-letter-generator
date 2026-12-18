"""Regression tests for justified body paragraphs in the Without Hours PDF."""

import pymupdf

from app import TEMPLATE_DIR, edit_without_hours


def _generate_without_hours(stipend):
    data = {
        "student_name": "Alexandria Very Long Candidate Name",
        "domain": "Digital Marketing",
        "duration": "3 months",
        "stipend": stipend,
        "start_date": "18/12/2026",
        "end_date": "18/03/2027",
    }
    return edit_without_hours(data)


def _line_containing(page, phrase):
    for block in page.get_text("dict").get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            text = "".join(span.get("text", "") for span in line.get("spans", []))
            if phrase.casefold() in text.casefold():
                return line
    raise AssertionError(f"PDF line not found: {phrase}")


def _assert_first_line_is_justified(page, phrase):
    line = _line_containing(page, phrase)
    # Justified paragraph lines reach the right body margin. The last line
    # remains naturally left-aligned.
    assert line["bbox"][2] >= page.rect.width - 30


def test_without_hours_body_paragraphs_are_justified_with_stipend():
    doc = _generate_without_hours("15000")
    try:
        page = doc[0]
        extracted = page.get_text()

        assert "Alexandria Very Long Candidate Name" in extracted
        assert "Digital Marketing" in extracted
        assert "3 months" in extracted
        assert "18/12/2026" in extracted
        assert "18/03/2027" in extracted
        assert "15,000" in extracted
        # PyMuPDF text extraction maps the rupee glyph to '?'; the PDF renders
        # the actual glyph as a transparent embedded image.
        stipend_glyph_images = [
            rect
            for image in page.get_images(full=True)
            for rect in page.get_image_rects(image[0])
            if 475 <= rect.y0 <= 510
        ]
        assert stipend_glyph_images

        # The original stamp must remain visible and non-blank.
        stamp_area = pymupdf.Rect(225, 600, 365, 730)
        generated_stamp = page.get_pixmap(clip=stamp_area, alpha=False).samples
        assert any(channel < 245 for channel in generated_stamp)

        _assert_first_line_is_justified(page, "This letter is to confirm that")
        _assert_first_line_is_justified(page, "The total duration of the program")
        _assert_first_line_is_justified(page, "This internship includes meaningful tasks")
        _assert_first_line_is_justified(page, "The duration of the internship program")
    finally:
        doc.close()


def test_without_hours_body_paragraphs_are_justified_without_stipend():
    doc = _generate_without_hours("")
    try:
        page = doc[0]
        extracted = page.get_text()

        assert "Alexandria Very Long Candidate Name" in extracted
        assert "Digital Marketing" in extracted
        assert "18/12/2026" in extracted
        assert "18/03/2027" in extracted
        assert "stipend up to" not in extracted.casefold()

        _assert_first_line_is_justified(page, "This letter is to confirm that")
        _assert_first_line_is_justified(page, "The total duration of the program")
        _assert_first_line_is_justified(page, "This internship includes meaningful tasks")
        _assert_first_line_is_justified(page, "The duration of the internship program")
    finally:
        doc.close()
