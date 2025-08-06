# Organizer

A Python script that organizes image files from multiple chapter folders into a single sequential folder with renamed files.

## Description

This tool is designed to organize manga or comic book chapters by:
- Finding all chapter folders (ch1, ch2, etc.) in a directory
- Renaming images sequentially across all chapters (1.jpg, 2.jpg, 3.jpg, etc.)
- Moving all renamed images to a single "pages" folder
- Cleaning up by deleting the original chapter folders
- Validating the presence of a cover image before processing

## Requirements

- Python 3.6 or higher
- Standard library modules only (no external dependencies)

## Installation

1. Clone or download this repository
2. Ensure Python 3.6+ is installed on your system

## Usage

```bash
python organize.py <path_to_folder>
```

### Example

```bash
python organize.py /path/to/manga/series
```

## File Structure

### Before Processing
```
manga-series/
├── cover.jpg
├── ch1/
│   ├── 001.jpg
│   ├── 002.jpg
│   └── 003.jpg
├── ch2/
│   ├── 001.jpg
│   ├── 002.jpg
│   ├── 003.jpg
│   └── 004.jpg
└── ch3/
    ├── 001.jpg
    └── 002.jpg
```

### After Processing
```
manga-series/
├── cover.jpg
└── pages/
    ├── 1.jpg    (was ch1/001.jpg)
    ├── 2.jpg    (was ch1/002.jpg)
    ├── 3.jpg    (was ch1/003.jpg)
    ├── 4.jpg    (was ch2/001.jpg)
    ├── 5.jpg    (was ch2/002.jpg)
    ├── 6.jpg    (was ch2/003.jpg)
    ├── 7.jpg    (was ch2/004.jpg)
    ├── 8.jpg    (was ch3/001.jpg)
    └── 9.jpg    (was ch3/002.jpg)
```

## License

This project is open source. See the LICENSE file for details.