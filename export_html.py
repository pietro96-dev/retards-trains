import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).parent
NOTEBOOK = RACINE / "retards_trains.ipynb"
SORTIE = RACINE / "docs"
SORTIE.mkdir(exist_ok=True)

subprocess.run([
    sys.executable, "-m", "jupyter", "nbconvert",
    "--to", "html",
    "--execute",
    "--no-input",                      # masque le code, garde textes et graphiques
    "--ExecutePreprocessor.kernel_name=python3",
    "--output-dir", str(SORTIE),
    "--output", "index",
    str(NOTEBOOK),
], check=True)

(SORTIE / ".nojekyll").touch()         # GitHub Pages sert le fichier tel quel
print("Page créée :", SORTIE / "index.html")