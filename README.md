# 📄 DocuForge

**A local-first document processing toolkit.**

DocuForge is an open-source document utility designed to process files locally, without uploading sensitive documents to external servers.

The initial release focuses on converting PDF documents into clean, structured Markdown files using a simple drag-and-drop interface.

No cloud services. No external AI APIs. Just local document processing.

## ✨ Features

### Currently Available

- **PDF to Markdown:** Convert PDF documents into Markdown (`.md`).
- **Drag & Drop:** Upload PDF documents through a simple web interface.
- **Markdown Preview:** Preview the extracted Markdown before downloading.
- **Download:** Save the converted Markdown file locally.
- **Local Processing:** Documents are processed on your machine without external document uploads.

### Planned Features

- [ ] Merge multiple PDF documents
- [ ] Split PDF documents
- [ ] Rotate PDF pages
- [ ] Compress PDF files
- [ ] Extract text and images
- [ ] OCR support for scanned PDFs
- [ ] Improved table and layout extraction
- [ ] Batch PDF processing
- [ ] Additional document format conversions
- [ ] Desktop application

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Streamlit | User interface |
| PyMuPDF4LLM | PDF-to-Markdown conversion |

## 📁 Project Structure

```text
docuforge/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── docuforge/
│   ├── __init__.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   └── file_handler.py
│   │
│   └── converters/
│       ├── __init__.py
│       └── pdf_to_md.py
│
└── .streamlit/
    └── config.toml
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/docuforge.git

cd docuforge
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Start DocuForge

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 📖 Usage

1. Start DocuForge using the command above.
2. Open the application in your browser.
3. Drag and drop a PDF document into the upload area.
4. Click **Convert to Markdown**.
5. Preview the generated Markdown.
6. Download the resulting `.md` file.

Your document is processed locally, and the generated Markdown can be saved directly to your computer.

## 🔒 Privacy & Security

DocuForge is designed with a local-first approach.

- Documents are not intentionally transmitted to external processing services.
- No external AI APIs are required.
- No cloud storage is required.
- PDF processing takes place on the local machine.
- Uploaded files are handled using temporary local storage.

For enterprise deployments, users should still follow their organization's security policies and review dependencies before installation.

## 🗺️ Roadmap

| Version | Planned Scope |
|---|---|
| v0.1 | PDF to Markdown conversion |
| v0.2 | Advanced PDF operations |
| v0.3 | OCR and batch processing |
| v0.4 | Additional document utilities |
| v0.5 | Desktop application |
| v1.0 | Enterprise-ready document toolkit |

## 🤝 Contributing

Contributions, suggestions and bug reports are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add appropriate tests.
5. Submit a pull request.

## 📜 License

This project is intended to be open source. The license will be specified in the repository's `LICENSE` file.

---

**DocuForge — Your documents. Your machine. Your control.**