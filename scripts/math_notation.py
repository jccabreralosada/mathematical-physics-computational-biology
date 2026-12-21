"""Locate untypeset TeX in published Quarto prose (preserve source line numbers)."""
import re

RAW = re.compile(
    r"[\w)\]]_[\w{(]|\^\{|[∫Σ∑∏]|\w\^\w|"
    r"\\(?:frac|dfrac|tfrac|sqrt|sum|prod|int|lim|begin|end|alpha|beta|gamma|"
    r"theta|lambda|sigma|mu|partial|mathbb|mathbf|mathrm|operatorname|bar|hat)\b"
)
# Mask entire syntax regions, but retain link labels and heading text.
# URLs, attributes, source code, metadata and HTML tags are not mathematics.
PROTECTED = re.compile(
    r"\A---\n.*?\n---\n|"
    r"(?m:^[ \t]*[`~]{3,}[^\n]*\n.*?^[ \t]*[`~]{3,}[^\n]*(?:\n|$))|"
    r"<!--.*?-->|\$\$.*?\$\$|(?<!\\)\$[^$\n]+?(?<!\\)\$|"
    r"`+[^\n`]+`+|\]\([^\n)]*\)(?:\{[^}\n]*\})?|\[@[^\]\n]+\]|"
    r"\{(?:#|\.|fig-|width=|height=)[^}\n]*\}|</?[A-Za-z][^>\n]*>",
    re.S,
)

def unwrapped_math(source):
    masked = PROTECTED.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), source)
    return [(i, m.group()) for i, line in enumerate(masked.splitlines(), 1)
            for m in RAW.finditer(line)]
