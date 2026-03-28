#!/usr/bin/env python3
"""Multi-base encoder/decoder (base16/32/64/85)."""
import sys, base64

ENCODERS = {
    'b16': (base64.b16encode, base64.b16decode),
    'b32': (base64.b32encode, base64.b32decode),
    'b64': (base64.b64encode, base64.b64decode),
    'b85': (base64.b85encode, base64.b85decode),
    'url64': (base64.urlsafe_b64encode, base64.urlsafe_b64decode),
}

def detect(text):
    """Try to detect encoding."""
    import re
    if re.match(r'^[A-F0-9]+$', text): return 'b16'
    if re.match(r'^[A-Z2-7=]+$', text): return 'b32'
    if re.match(r'^[A-Za-z0-9+/=]+$', text): return 'b64'
    return 'b64'

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: base_encode.py <encode|decode|detect> <text> [-f format]")
        print(f"Formats: {', '.join(ENCODERS.keys())}")
        sys.exit(1)
    cmd = sys.argv[1]
    text = ' '.join(sys.argv[2:]).replace('-f','').strip()
    fmt = sys.argv[sys.argv.index('-f')+1] if '-f' in sys.argv else 'b64'
    if '-f' in sys.argv:
        idx = text.find(fmt); text = (text[:idx]+text[idx+len(fmt):]).strip()
    if cmd == 'encode':
        enc, _ = ENCODERS[fmt]
        print(enc(text.encode()).decode())
    elif cmd == 'decode':
        _, dec = ENCODERS[fmt]
        print(dec(text.encode()).decode())
    elif cmd == 'detect':
        detected = detect(text)
        _, dec = ENCODERS[detected]
        try:
            decoded = dec(text.encode()).decode()
            print(f"Detected: {detected}\nDecoded: {decoded}")
        except: print(f"Detected: {detected} (decode failed)")
    elif cmd == 'all':
        for name, (enc, _) in ENCODERS.items():
            print(f"  {name:6s}: {enc(text.encode()).decode()}")
