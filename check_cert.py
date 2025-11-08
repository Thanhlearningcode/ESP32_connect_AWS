from pathlib import Path
import re
import string

text = Path("src/main.cpp").read_text(encoding="utf-8")
blocks = re.findall(r'R"EOF\((-----BEGIN [^-]+-----.*?-----END [^-]+-----)\s*\)EOF"', text, re.S)
allowed = set(string.ascii_letters + string.digits + "+/=\n\r")
for idx, block in enumerate(blocks, 1):
    print(f"Block {idx}: {block.splitlines()[0]}")
    bad_found = False
    for line_no, line in enumerate(block.splitlines()[1:-1], 1):
        bad = [ch for ch in line if ch not in allowed]
        if bad:
            print(f"  Bad chars at line {line_no}: {bad} -> {line!r}")
            bad_found = True
    if not bad_found:
        print("  No bad characters detected")

files = [
    Path("AmazonRootCA1.pem"),
    Path("b1d00d0bf36a6c2f238ed9aa7f93e04328127734539b9f2f9909cf8c1761a931-certificate.pem.crt"),
    Path("b1d00d0bf36a6c2f238ed9aa7f93e04328127734539b9f2f9909cf8c1761a931-private.pem.key"),
]
for file_path, block in zip(files, blocks):
    file_text = file_path.read_text().strip()
    block_text = block.strip()
    print(f"Compare {file_path.name}: match -> {file_text == block_text}")
