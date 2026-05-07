# Dark File Browser

A desktop file browser that displays your files as dark colour-coded tiles — each file type gets its own unique dark colour.

## Features
- Dark themed tiles for every file type
- Click any file to open it with the default app
- Click folders to navigate inside them
- Back button to go up a level
- Hover effect on tiles
- Scroll support

## File type colours
| Type | Colour |
|------|--------|
| Folders | Dark navy |
| Python `.py` | Dark blue |
| Documents `.doc/.docx` | Dark slate |
| PDFs | Dark red |
| Spreadsheets `.xlsx` | Dark green |
| Images | Dark amber |
| Videos | Dark crimson |
| Music | Dark purple |
| Archives | Dark charcoal |

## How to run

Make sure Python is installed, then:

```
py file_colors.py
```

The app window will open showing your Desktop files.

## Customise the folder

Open `file_colors.py` and change line 7:

```python
ROOT_DIR = r"C:\Users\YourName\OneDrive\Desktop"
```
