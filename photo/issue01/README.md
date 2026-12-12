# Issue 01 photo desk

- original/: untouched open-access originals (print source, full resolution)
- print/: grayscale print files, 300 dpi metadata, named NAME_print_gray.jpg
- ../../content/issues/01/img/: web versions (duotone black+orange for openers, grayscale for plates)
- rights.csv: rights ledger (also at /mnt/project-files/wobble/rights/issue01_rights.csv)
- placements/issue01_plates_and_openers.patch: article edits (front matter image fields, plate blocks). Not applied yet. Apply with `git apply` only for articles the edit desk has marked copyedited.
- Plate markup: figure.plate with data-print pointing at the print file; print.py swaps it in. Opener uses front matter image, image_alt, image_credit_en/ko.
