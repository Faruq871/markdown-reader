
# Markdown Reader

Link Streamlit [in here](https://markdown-reader-try.streamlit.app/)  
A lightweight Markdown previewer built with Streamlit. Upload `.md` files and view their rendered contents in a clean, GitHub-inspired interface.

## Features

- Upload Markdown files (`.md`) manually.
- Render headings, paragraphs, lists, tables, and blockquotes.
- Display hyperlinks and images.
- Preview fenced code blocks.
- Switch between rendered preview and raw Markdown.
- Download the original Markdown file.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd markdown-reader
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
streamlit run app.py
```

Upload a `.md` file through the file uploader to preview its contents.

## Project Structure

```text
markdown-reader/
├── app.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9+
- Streamlit
- Python-Markdown
- Pygments

## License

This project is licensed under the MIT License.
