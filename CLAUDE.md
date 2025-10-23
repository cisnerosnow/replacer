# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple Python GUI application for bulk text replacement across files in a directory tree. The entire application is contained in a single file: `replacer_gui.py`.

## Running the Application

```bash
python replacer_gui.py
```

The application requires Python 3 with tkinter (included in standard Python installations).

## Architecture

**Single-class monolithic design**: The entire application is built around one class `TextReplacerGUI` that handles:
- GUI creation and layout (tkinter/ttk)
- File system traversal (recursive directory walking)
- Text search and replacement operations
- Logging and status reporting

**Key workflow**:
1. User selects directory via `browse_directory()` → stores path in `self.directory_path`
2. User configures search/replace text and optional file extension filters
3. `preview_changes()` scans files without modifying (uses `get_files_to_process()` + read-only analysis)
4. `replace_text_action()` performs actual replacements with confirmation dialog

**File processing logic** (`get_files_to_process()`):
- Supports extension filtering via comma-separated list (e.g., `*.php, *.txt`)
- Wildcard `*` processes all files
- Uses `os.walk()` for recursive directory traversal

**Text replacement** supports:
- Case-sensitive mode: direct `str.replace()`
- Case-insensitive mode: regex-based replacement with `re.IGNORECASE`

## Important Implementation Notes

- All file operations use UTF-8 encoding with `errors='ignore'` to handle binary/malformed files gracefully
- No undo functionality - the application warns users that replacements are permanent
- The log window (`scrolledtext.ScrolledText`) provides detailed operation feedback
- Status updates use `root.update_idletasks()` to keep UI responsive during long operations
