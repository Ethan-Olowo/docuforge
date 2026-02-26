# DocuForge

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)

**DocuForge** is a high-performance, local document management suite designed to unlock "dark data" from static files. Currently focused on industrial-grade OCR, DocuForge is evolving into a comprehensive local-first document processing engine.



## 🚀 Key Features
* **Intelligent OCR:** Convert scanned, non-selectable PDFs into high-fidelity, searchable documents.
* **Chunked Processing:** Efficiently handles large documents by splitting files into manageable segments to optimize memory and CPU usage.
* **Local-First Privacy:** All processing happens on your machine. No cloud uploads, ensuring maximum data privacy.
* **Tesseract & Ghostscript Integration:** Leverages industry-standard engines for high accuracy and robust file handling.

## 🛠️ Installation

### Prerequisites
Ensure you have the following installed on your system:
* **Python 3.8+**
* **Tesseract OCR** (Included in the `/tesseract` directory for Windows)
* **Ghostscript** (Included in the `/ghostscript` directory for Windows)

### Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/docuforge.git](https://github.com/your-username/docuforge.git)
   cd docuforge

```

2. **Create and activate a virtual environment:**
```bash
python -m venv .venv
# Windows:
.\.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

```


3. **Install dependencies:**
```bash
pip install -r requirements.txt

```



## 📖 Usage

DocuForge features a simple GUI for easy interaction.

1. Launch the application:
```bash
python ui.py

```


2. **Upload:** Select your scanned PDF.
3. **Process:** The system will automatically chunk, OCR, and re-merge the document.
4. **Export:** Save your new, searchable PDF.

## 📂 Project Structure

```text
docuforge/
├── logic.py          # OCR engine and PDF manipulation logic
├── ui.py             # GUI implementation
├── requirements.txt  # Python package dependencies
├── ghostscript/      # Bundled Ghostscript binaries
├── tesseract/        # Bundled Tesseract OCR binaries & lang data
└── build/            # Distribution artifacts

```

## 🗺️ Roadmap

* [ ] **v0.2:** PDF-to-Word (DOCX) conversion.
* [ ] **v0.3:** Multi-language OCR support via expanded Tesseract data.
* [ ] **v0.4:** Batch processing for entire folders.
* [ ] **v0.5:** Built-in document viewer and text editor.

## 🤝 Contributing

Contributions drive the evolution of DocuForge.

1. Fork the Project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.