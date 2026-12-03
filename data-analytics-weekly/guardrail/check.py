#!/usr/bin/env python3
"""Guardrail de publicação da Data & Analytics Weekly.

Bloqueia a publicação se algum arquivo da pasta trouxer informação interna.
Duas camadas:

1. Termos privados (nomes de empresa, sistemas, esquemas, pessoas) guardados
   apenas como hash SHA-256 em `terms.sha256`. Assim a lista de bloqueio pode
   ficar num repositório público sem revelar o que ela bloqueia.
2. Padrões genéricos (links privados, e-mails, IPs internos, marcações de
   confidencialidade, nomes de esquema de data warehouse).

Uso:
    python check.py                      # verifica a pasta data-analytics-weekly
    python check.py caminho/arquivo.html # verifica arquivos específicos
    python check.py --add "termo"        # adiciona um termo à lista (só o hash é salvo)

Sai com código 1 se encontrar algo, para travar o commit ou o workflow.
"""
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TERMS_FILE = HERE / "terms.sha256"
SCAN_SUFFIXES = {".html", ".htm", ".md", ".txt", ".json", ".csv", ".js", ".css", ".svg", ".yml", ".yaml"}
SKIP = {TERMS_FILE.name, Path(__file__).name}

# Camada 2: padrões genéricos que não revelam nada sobre a empresa.
PATTERNS = {
    "link privado do Claude": r"claude\.ai/(artifact|code|chat|project)s?/",
    "link de SharePoint/OneDrive": r"[a-z0-9-]+\.sharepoint\.com|1drv\.ms|onedrive\.live\.com",
    "link do Teams": r"teams\.microsoft\.com/l/",
    "host interno": r"\b[a-z0-9-]+\.(local|corp|intranet|internal|lan)\b",
    "IP privado": r"\b(10\.\d{1,3}|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
    "e-mail": r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",
    "marcação de confidencialidade": r"\b(uso interno(?! (e|normalmente))|confidencial|restrito|internal use only|confidential)\b",
    "nome de esquema de data warehouse": r"\b(db|dw|dp|tb|stg|vw)_[a-z0-9]+_[a-z0-9_]+\b",
    "token ou chave": r"\b(dapi[0-9a-f]{20,}|ghp_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16})\b",
}


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return text.lower()


def digest(term: str) -> str:
    return hashlib.sha256(normalize(term).strip().encode()).hexdigest()


def load_hashes() -> set:
    if not TERMS_FILE.exists():
        return set()
    return {ln.split()[0] for ln in TERMS_FILE.read_text().splitlines() if ln.strip() and not ln.startswith("#")}


def tokens(text: str):
    """Palavras inteiras, partes separadas por _ . - e sequências de 2 e 3 palavras."""
    words = re.findall(r"[a-z0-9_.\-]+", text)
    for w in words:
        yield w
        for part in re.split(r"[_.\-]+", w):
            if part:
                yield part
    simple = re.findall(r"[a-z0-9]+", text)
    for n in (2, 3):
        for i in range(len(simple) - n + 1):
            yield " ".join(simple[i:i + n])


def scan(path: Path, hashes: set):
    raw = path.read_text(errors="ignore")
    raw = re.sub(r"base64,[A-Za-z0-9+/=]+", "base64,", raw)  # fontes embutidas
    found = []
    for lineno, line in enumerate(raw.splitlines(), 1):
        norm = normalize(line)
        for label, pat in PATTERNS.items():
            for m in re.finditer(pat, norm):
                found.append((lineno, label, m.group(0)))
        if hashes:
            hit = {t for t in tokens(norm) if digest(t) in hashes}
            for t in sorted(hit):
                found.append((lineno, "termo privado da lista", t))
    return found


def main(argv):
    if len(argv) >= 2 and argv[0] == "--add":
        term = " ".join(argv[1:])
        h = digest(term)
        current = load_hashes()
        if h in current:
            print("Termo já estava na lista.")
            return 0
        with TERMS_FILE.open("a") as f:
            f.write(h + "\n")
        print("Termo adicionado (só o hash foi salvo).")
        return 0

    targets = [Path(a) for a in argv] or [p for p in ROOT.rglob("*") if p.is_file()]
    targets = [p for p in targets if p.suffix.lower() in SCAN_SUFFIXES and p.name not in SKIP]
    hashes = load_hashes()
    problems = 0
    for p in sorted(targets):
        for lineno, label, txt in scan(p, hashes):
            problems += 1
            print(f"BLOQUEADO  {p}:{lineno}  [{label}]  {txt[:80]}")
    if problems:
        print(f"\n{problems} ocorrência(s). Remova antes de publicar.")
        return 1
    print(f"OK: {len(targets)} arquivo(s) verificados, nada interno encontrado.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
