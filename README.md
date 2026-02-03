# Base64 Toolkit

Encode and decode Base64 with a simple CLI tool.

## Features

- Text encode/decode
- File encode/decode
- URL-safe Base64 option
- JSON output for automation
- Zero dependencies

## Usage

### Encode text
```bash
python base64_toolkit.py "Hello World"
# Output: SGVsbG8gV29ybGQ=
```

### Decode text
```bash
python base64_toolkit.py "SGVsbG8gV29ybGQ=" -d
# Output: Hello World
```

### Encode file
```bash
python base64_toolkit.py -f image.png -o image.txt
```

### Decode to file
```bash
python base64_toolkit.py -f image.txt -o image.png -d
```

### URL-safe Base64
```bash
python base64_toolkit.py "Hello+" -u
# Output: SGVsbCsr
```

## Use Cases

- API authentication (Bearer tokens)
- Data URL generation
- Configuration encoding
- Binary file embedding

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
