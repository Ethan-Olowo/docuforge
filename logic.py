import os
import tempfile
from pypdf import PdfReader, PdfWriter
import ocrmypdf

def init_dependencies():
    """
    Configures the environment to use bundled Tesseract and Ghostscript.
    """
    base_path = os.path.dirname(os.path.abspath(__file__))
    tesseract_path = os.path.join(base_path, 'tesseract')
    gs_path = os.path.join(base_path, 'ghostscript', 'bin')
    tessdata_path = os.path.join(tesseract_path, 'tessdata')

    os.environ["PATH"] += os.pathsep + tesseract_path
    os.environ["PATH"] += os.pathsep + gs_path
    os.environ["TESSDATA_PREFIX"] = tessdata_path

def process_pdf(input_path, progress_callback=None, output_path=None):
    """
    Processes a PDF file to make it searchable using OCR.

    Args:
        input_path (str): Path to the input PDF file.
        progress_callback (callable): Optional callback to report progress.
        output_path (str): Path to save the output searchable PDF file.

    Returns:
        str: Path to the output searchable PDF file.
    """
    if not output_path:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_searchable{ext}"

    with tempfile.TemporaryDirectory() as temp_dir:
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        chunk_size = 50
        chunks = []

        for i in range(0, total_pages, chunk_size):
            writer = PdfWriter()
            end_page = min(i + chunk_size, total_pages)
            for p in range(i, end_page):
                writer.add_page(reader.pages[p])

            chunk_name = os.path.join(temp_dir, f"chunk_{i}.pdf")
            with open(chunk_name, "wb") as f:
                writer.write(f)
            chunks.append(chunk_name)

        processed_chunks = []
        num_chunks = len(chunks)

        for idx, chunk in enumerate(chunks):
            if progress_callback:
                progress_callback(f"OCR Chunk {idx + 1}/{num_chunks}...", (idx / num_chunks) * 100)

            output_chunk = chunk.replace(".pdf", "_ocr.pdf")

            ocrmypdf.ocr(
                chunk,
                output_chunk,
                deskew=True,
                optimize=1,
                skip_text=True,
                jobs=2,
                language='eng'
            )
            processed_chunks.append(output_chunk)

        writer = PdfWriter()
        for path in processed_chunks:
            reader = PdfReader(path)
            for page in reader.pages:
                writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

    return output_path