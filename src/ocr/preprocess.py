from pdf2image import convert_from_path
import os

def pdf_to_images(pdf_path, out_dir, dpi=200):
    pages = convert_from_path(pdf_path, dpi=dpi)
    paths = []
    for i, page in enumerate(pages):
        p = os.path.join(out_dir, f"{os.path.splitext(os.path.basename(pdf_path))[0]}_page_{i+1}.png")
        page.save(p, 'PNG')
        paths.append(p)
    return paths