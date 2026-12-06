# DocuForge

### Local-first document intelligence for AI assistants.

[![PyPI version](https://img.shields.io/pypi/v/docuforge-local)](https://pypi.org/project/docuforge-local/)
[![Python](https://img.shields.io/pypi/pyversions/docuforge-local)](https://pypi.org/project/docuforge-local/)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPLv3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![MCP](https://img.shields.io/badge/Protocol-MCP-green)](https://modelcontextprotocol.io/)

**DocuForge** is a local-first document processing tool that connects your PDF documents to AI assistants through the Model Context Protocol (MCP).

It enables AI coding assistants such as Claude Code and Cursor to inspect PDF files, extract their content into Markdown, optimize extracted text, and estimate token usage — without requiring you to upload your documents to an external document-processing service.

---

## Why DocuForge?

Working with large PDF documents through AI assistants can be inefficient.

- Large documents consume significant context-window space.
- Extracting structured content from PDFs can be difficult.
- Repeated headers, footers, and unnecessary whitespace add noise.
- Manually converting documents into Markdown takes time.
- AI assistants need controlled access to local documents.

DocuForge addresses these problems by providing a reusable document-processing layer that AI assistants can access through MCP.

## Features

- **PDF Inspection:** Extract document metadata, page count, file size, title, and author.
- **PDF-to-Markdown Conversion:** Convert PDF documents into Markdown using PyMuPDF4LLM.
- **Document Optimization:** Normalize whitespace and remove repeated headers and footers.
- **Token Analytics:** Estimate token counts before and after optimization using `tiktoken`.
- **MCP Integration:** Expose document-processing capabilities to AI assistants.
- **Local-First Processing:** Process documents on your own machine.
- **Directory Access Control:** Restrict document access to a configured directory.
- **CLI Installation:** Install and configure DocuForge without cloning the source repository.

## Architecture

```text
             AI Assistant
          Claude Code / Cursor
                   |
                   | MCP Protocol
                   |
                   v
          +-------------------+
          |    DocuForge      |
          |    MCP Server     |
          +-------------------+
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Inspect  Convert  Optimize
          |        |        |
          +--------+--------+
                   |
                   v
          +-------------------+
          | Document Processor|
          +-------------------+
                   |
          +--------+--------+
          |        |        |
          v        v        v
        PyMuPDF  Markdown  Token
        4LLM     Optimizer Analytics
                   |
                   v
          Local PDF Documents
```

## Installation

### Prerequisites

- macOS, Linux, or Windows
- Python 3.12–3.14
- pipx
- Claude Code or Cursor (for MCP integration)

### 1. Install pipx

**macOS:**

```bash
brew install pipx
pipx ensurepath
```

Restart your terminal after configuring PATH.

**Linux:**

```bash
python3 -m pip install --user pipx
python3 -m pipx ensurepath
```

**Windows:**

```powershell
py -m pip install --user pipx
py -m pipx ensurepath
```

### 2. Install DocuForge

Install directly from PyPI:

```bash
pipx install docuforge-local
```

No repository cloning or manual dependency installation is required.

### 3. Configure DocuForge

Run:

```bash
docuforge setup
```

DocuForge asks you to select a directory that it is allowed to access.

The default directory is:

```text
~/Documents/DocuForge
```

You can choose another absolute directory during setup.

Configuration is stored at:

```text
~/.docuforge/config.toml
```

Place your PDF documents inside the configured directory.

## MCP Integration

DocuForge exposes its document-processing functionality through an MCP server.

### Claude Code

Install the integration:

```bash
docuforge mcp install --client claude
```

Verify the connection:

```bash
claude mcp list
```

Restart Claude Code if it was already running.

### Cursor

Install the integration:

```bash
docuforge mcp install --client cursor
```

This generates the Cursor MCP configuration at:

```text
~/.cursor/mcp.json
```

Restart Cursor to load the MCP server.

## Available MCP Tools

DocuForge currently exposes three MCP tools.

| Tool | Description |
|---|---|
| `inspect_pdf` | Inspect PDF metadata and document properties |
| `convert_pdf` | Convert PDF content into Markdown |
| `optimize_pdf` | Optimize extracted Markdown and return token statistics |

### 1. Inspect PDF

Ask your AI assistant:

```text
Use DocuForge to inspect sample.pdf.

Tell me:
- Number of pages
- File size
- Document title
- Author
- Whether the PDF is encrypted
```

### 2. Convert PDF to Markdown

```text
Use DocuForge to convert sample.pdf into Markdown.

Preserve the document structure and display the extracted content.
```

### 3. Optimize PDF

```text
Use DocuForge to optimize sample.pdf.

Show me:
- Original token count
- Optimized token count
- Tokens reduced
- Percentage reduction
- Optimized Markdown
```

Token counts are estimates based on the `cl100k_base` tokenizer. They may differ from the actual token counts used by Claude, Gemini, or other models.

## Security and Document Access

DocuForge is designed around local document processing and controlled filesystem access.

- Documents are processed locally.
- The MCP server restricts PDF access to the configured directory.
- Paths outside the allowed directory are rejected.
- Only PDF files are accepted by the current MCP tools.
- PDF files larger than 100 MB are rejected.
- The MCP server uses standard input/output (STDIO) transport.

**Important:** Your AI assistant can receive extracted document content as part of its conversation. Local processing does not mean that the content is never transmitted to the AI provider. Follow your organization's data-handling policies.

## CLI Reference

| Command | Description |
|---|---|
| `docuforge --help` | Display CLI help |
| `docuforge setup` | Configure the document directory |
| `docuforge mcp install --client claude` | Configure Claude Code |
| `docuforge mcp install --client cursor` | Configure Cursor |

## Development Setup

Want to contribute or run DocuForge from source?

Clone the repository:

```bash
git clone https://github.com/KRI5HNA-04/DocuForge.git
cd DocuForge
```

Create a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install the project in editable mode:

```bash
python -m pip install -e ".[dev]"
```

Run the CLI:

```bash
docuforge --help
```

Run tests:

```bash
pytest
```

Note: The development dependency group should be added to `pyproject.toml` before using the optional `.[dev]` installation command.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| PDF Processing | PyMuPDF, PyMuPDF4LLM |
| Token Analytics | tiktoken |
| AI Integration | Model Context Protocol |
| MCP SDK | Python MCP SDK |
| CLI | argparse |
| Packaging | setuptools |
| Distribution | PyPI, pipx |
| CI/CD | GitHub Actions |

## Roadmap

DocuForge is under active development.

Planned improvements include:

- [ ] Document quality validation
- [ ] Better handling of complex PDF tables
- [ ] OCR support and scanned-document detection
- [ ] Page-level document extraction
- [ ] Intelligent document chunking
- [ ] Semantic document search
- [ ] Hybrid retrieval using keyword and vector search
- [ ] SQLite-based local document indexing
- [ ] Additional MCP tools for document search and retrieval
- [ ] Improved support for enterprise document workflows

## Contributing

Contributions, issues, and feature requests are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add or update tests.
5. Submit a pull request.

For bugs and feature requests, open an issue:

[GitHub Issues](https://github.com/KRI5HNA-04/DocuForge/issues)

## License

DocuForge is distributed under the **GNU Affero General Public License v3.0 (AGPL-3.0-only)**.

See the [LICENSE](LICENSE) file for details.

Third-party dependencies have their own licensing terms. In particular, review the PyMuPDF licensing requirements before redistributing or using DocuForge commercially.

---

**Built for developers who want their AI assistants to work with documents more intelligently.**

[GitHub Repository](https://github.com/KRI5HNA-04/DocuForge) · [PyPI Package](https://pypi.org/project/docuforge-local/)