# Minimal fix to an existing figure

Use this when a figure already exists as a vector PDF (alone or inside a paper), the source file is not available, and only a few labels are wrong. The goal is the same figure with those labels corrected and nothing else touched.

If the source (.pptx, .drawio, a script) is available, fix the source instead.

## Steps (PyMuPDF)

1. **Find the figure.** Open the page, take the bounding box of the figure frame from `page.get_drawings()`.
2. **Find each wrong label.** Real text: `page.search_for("old text")` and the span's font, size, colour and baseline from `page.get_text("dict")`. Labels drawn as outlines (not searchable): render the band at high zoom and take the pixel bounding box.
3. **Remove only those labels.** `page.add_redact_annot(rect, fill=False)` then `page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED, text=...)`. Use `text=fitz.PDF_REDACT_TEXT_NONE` when removing outlined labels, so neighbouring real text that touches the rectangle survives.
4. **Write the new label** with `page.insert_text` at the old baseline, in the closest available font, the old size and the old colour. Calibrate the size by setting an unchanged neighbouring label in your font and matching its width.
5. **Cut the figure out**: redact everything outside the frame, then `new_page.show_pdf_page(new_page.rect, doc, page_number, clip=frame)`.
6. **Prove nothing else moved.** Render the original crop and the new file at the same zoom and compare. Allow a one-pixel shift from sub-pixel placement; report the regions that differ. They must be exactly the labels you changed.

## Say plainly

- This is an edit of the PDF, not of the source. The author should apply the same changes in the source.
- Which font replaced the original, if they are not the same.
- What was deliberately left alone (for example an image whose licence or origin is in question, or a label that conflicts with the text but cannot be fixed without redrawing).
