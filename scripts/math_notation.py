"""Detect visibly untypeset mathematical notation in authored Quarto prose."""
import re

RAW = re.compile(r"[\w)\]]_[\w{(]|\^\{|[∫Σ∑∏]|\w\^\w")

def unwrapped_math(source):
    source = re.sub(r"\A---\n.*?\n---\n", "", source, flags=re.S)
    source = re.sub(r"(?ms)^\s*[`~]{3,}[^\n]*\n.*?^\s*[`~]{3,}[^\n]*", "", source)
    source = re.sub(r"`+[^`\n]+`+", "", source)
    source = re.sub(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]+?(?<!\\)\$", "", source, flags=re.S)
    source = re.sub(r"!??\[[^\]\n]*\]\([^\n)]*\)|\[@[^\]\n]+\]", "", source)
    return [(i, m.group()) for i, line in enumerate(source.splitlines(), 1)
            if not line.startswith(("#", ":::", "<", "Inicio", "Anterior", "Siguiente"))
            for m in RAW.finditer(line)]
