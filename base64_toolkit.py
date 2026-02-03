#!/usr/bin/env python3
"""
Base64 Toolkit - Encode/decode Base64 with options.
"""

import base64
import argparse
import json
import sys


def encode_bytes(data: bytes) -> str:
    """Encode bytes to Base64."""
    return base64.b64encode(data).decode('ascii')


def decode_base64(data: str) -> bytes:
    """Decode Base64 to bytes."""
    return base64.b64decode(data)


def encode_file(input_path: str, output_path: str = None, url_safe: bool = False) -> str:
    """Encode file to Base64 string."""
    with open(input_path, 'rb') as f:
        data = f.read()
    
    if url_safe:
        result = base64.urlsafe_b64encode(data).decode('ascii')
    else:
        result = base64.b64encode(data).decode('ascii')
    
    if output_path:
        with open(output_path, 'w') as f:
            f.write(result)
    
    return result


def decode_to_file(base64_string: str, output_path: str) -> None:
    """Decode Base64 string to file."""
    data = decode_base64(base64_string)
    with open(output_path, 'wb') as f:
        f.write(data)


def encode_text(text: str) -> str:
    """Encode text to Base64."""
    return base64.b64encode(text.encode('utf-8')).decode('ascii')


def decode_text(data: str) -> str:
    """Decode Base64 to text."""
    return base64.b64decode(data.encode('ascii')).decode('utf-8')


def main():
    parser = argparse.ArgumentParser(
        description="Base64 encode and decode tool"
    )
    parser.add_argument('input', nargs='?', help='Input to encode/decode')
    parser.add_argument('-e', '--encode', action='store_true', help='Encode input')
    parser.add_argument('-d', '--decode', action='store_true', help='Decode input')
    parser.add_argument('-f', '--file', help='Encode/decode file')
    parser.add_argument('-o', '--output', help='Output file')
    parser.add_argument('-u', '--url-safe', action='store_true', help='Use URL-safe Base64')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    if args.file:
        if args.decode:
            with open(args.file, 'r') as f:
                data = f.read().strip()
            decode_to_file(data, args.output or 'output.bin')
            print(f"Decoded to {args.output or 'output.bin'}")
        else:
            result = encode_file(args.file, args.output, args.url_safe)
            print(f"Encoded to {args.output or 'output.txt'}")
        return
    
    if args.input:
        if args.decode:
            try:
                result = decode_text(args.input)
                output = json.dumps({'result': result}) if args.json else result
                print(output)
            except Exception as e:
                print(f"Error: {e}", file=sys.stderr)
        else:
            result = encode_text(args.input)
            output = json.dumps({'result': result}) if args.json else result
            print(output)
        return
    
    parser.print_help()


if __name__ == "__main__":
    main()
