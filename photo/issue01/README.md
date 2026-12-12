# Issue 01 photo desk

- original/: untouched open-access originals (print source, full resolution)
- print/: grayscale print files, 300 dpi metadata, named NAME_print_gray.jpg
- ../../content/issues/01/img/: web versions (duotone black+orange for openers, grayscale for plates)
- rights.csv: rights ledger (also at /mnt/project-files/wobble/rights/issue01_rights.csv)
- placements/issue01_plates_and_openers.patch: article edits (front matter image fields, plate blocks). Not applied yet. Apply with `git apply` only for articles the edit desk has marked copyedited.
- Print: gray files are mirrored in content/print-originals/01/img/ under the same names as the web files, which print.py picks up. Plate markup: figure.plate with img, figcaption, p.src. Opener: front matter image, image_alt, image_credit_en/ko (build.py shows the credit).
