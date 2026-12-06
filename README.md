# 📄 DocuForge

**A local-first document processing toolkit.**

DocuForge is an open-source document utility designed to process files locally, without uploading sensitive documents to external servers.

The initial release focuses on converting PDF documents into clean, structured Markdown files using a simple drag-and-drop interface.

No cloud services. No external AI APIs. Just local document processing.

## ✨ Features

### Currently Available

- **PDF to Markdown:** Convert PDF documents into Markdown (`.md`).
- **Drag & Drop:** Upload PDF documents through a simple web interface.
- **Markdown Preview:** Preview extracted Markdown before downloading.
- **Download:** Save converted Markdown files locally.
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
├── setup.sh
├── run.sh
├── requirements.txt
├── .gitignore
│
├── docuforge/
│   ├── __init__.py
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

DocuForge is designed to be simple to install and run.

### Prerequisites

- Git
- Python 3.12
- macOS or Linux (Windows support can be added)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/docuforge.git

cd docuforge
```

### 2. Run the setup script

```bash
chmod +x setup.sh run.sh

./setup.sh
```

The setup script automatically:

- Creates a Python virtual environment.
- Installs the required dependencies.
- Prepares the local application environment.

### 3. Launch DocuForge

```bash
./run.sh
```

That's it!

Your browser will automatically open the DocuForge interface at:

**http://localhost:8501**

No manual dependency installation or virtual environment configuration required.

## 📖 Usage

1. Launch DocuForge using `./run.sh`.
2. Drag and drop a PDF document into the upload area.
3. Click **Convert to Markdown**.
4. Preview the generated Markdown.
5. Download the resulting `.md` file.

All document processing happens locally on your machine.

## 🔒 Privacy & Security

DocuForge follows a local-first processing approach.

- Documents are not intentionally transmitted to external processing services.
- No external AI APIs are required.
- No cloud storage is required.
- PDF processing happens on the local machine.
- Temporary files are handled locally.
- Streamlit usage statistics are disabled by default.

For enterprise deployments, users should still follow their organization's security policies and review dependencies before installation.

## 🗺️ Roadmap

| Version | Scope |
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

See the `LICENSE` file for licensing information.

---

**DocuForge — Your documents. Your machine. Your control.**