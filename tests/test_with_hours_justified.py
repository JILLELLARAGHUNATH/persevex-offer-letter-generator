"""Regression tests for justified body paragraphs in the With Hours PDF."""

import pymupdf

from app import edit_with_hours


def _generate_with_hours(stipend):
    data = {
        "student_name": "Alexandria Very Long Candidate Name",
        "domain": "Data Analytics",
        "duration": "2 months",
        "weeks": "8",
        "hours_per_week": "15",
        "total_hours": "120",
        "stipend": stipend,
        "start_date": "19/12/2026",
        "end_date": "19/02/2027",
    }
    return edit_with_hours(data)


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
    # The first line of a justified paragraph reaches the right body margin.
    assert line["bbox"][2] >= page.rect.width - 30


def _assert_stamp_remains_visible(page):
    stamp_area = pymupdf.Rect(225, 600, 365, 730)
    stamp_pixels = page.get_pixmap(clip=stamp_area, alpha=False).samples
    assert any(channel < 245 for channel in stamp_pixels)


def test_with_hours_body_paragraphs_are_justified_with_stipend():
    doc = _generate_with_hours("18000")
    try:
        page = doc[0]
        extracted = page.get_text()

        assert "Alexandria Very Long Candidate Name" in extracted
        assert "Data Analytics" in extracted
        assert "Persevex LLP" in extracted
        assert "students internship experience" in extracted
        assert "student?s internship experience" not in extracted
        assert "8 weeks" in extracted
        assert "15 hours per week" in extracted
        assert "120 hours" in extracted
        assert "19/12/2026" in extracted
        assert "19/02/2027" in extracted
        assert "18,000" in extracted

        # The original template encodes ₹ as an image in the stipend sentence.
        stipend_glyph_images = [
            rect
            for image in page.get_images(full=True)
            for rect in page.get_image_rects(image[0])
            if 450 <= rect.y0 <= 535
        ]
        assert stipend_glyph_images

        _assert_first_line_is_justified(page, "Has been offered an internship")
        _assert_first_line_is_justified(page, "In order to receive credit")
        _assert_first_line_is_justified(page, "This internship includes meaningful tasks")
        _assert_first_line_is_justified(page, "The duration of the internship program")
        _assert_stamp_remains_visible(page)
    finally:
        doc.close()


def test_with_hours_body_paragraphs_are_justified_without_stipend():
    doc = _generate_with_hours("")
    try:
        page = doc[0]
        extracted = page.get_text()

        assert "Alexandria Very Long Candidate Name" in extracted
        assert "Data Analytics" in extracted
        assert "Persevex LLP" in extracted
        assert "students internship experience" in extracted
        assert "student?s internship experience" not in extracted
        assert "19/12/2026" in extracted
        assert "19/02/2027" in extracted
        assert "stipend up to" not in extracted.casefold()

        _assert_first_line_is_justified(page, "Has been offered an internship")
        _assert_first_line_is_justified(page, "In order to receive credit")
        _assert_first_line_is_justified(page, "This internship includes meaningful tasks")
        _assert_first_line_is_justified(page, "The duration of the internship program")
        _assert_stamp_remains_visible(page)
    finally:
        doc.close()
