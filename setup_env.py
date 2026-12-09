"""Crée un environnement virtuel (.venv) et installe les dépendances du projet.

Usage :
    python setup_env.py            # crée .venv et installe tout
    python setup_env.py --recreer  # supprime .venv puis recommence
"""
import argparse
import shutil
import subprocess
import sys
import venv
from pathlib import Path

RACINE = Path(__file__).parent
DOSSIER_VENV = RACINE / ".venv"
NOM_KERNEL = "retards-trains"

PAQUETS = [
    "pandas",
    "numpy",
    "matplotlib",
    "plotly",
    "ipython",
    "ipykernel",
    "jupyterlab",
]


def python_du_venv() -> Path:
    sous_dossier = "Scripts" if sys.platform == "win32" else "bin"
    exe = "python.exe" if sys.platform == "win32" else "python"
    return DOSSIER_VENV / sous_dossier / exe


def lancer(*args):
    print("->", " ".join(str(a) for a in args))
    subprocess.run([str(a) for a in args], check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--recreer", action="store_true",
                        help="supprime .venv avant de le recréer")
    options = parser.parse_args()

    if sys.version_info < (3, 9):
        sys.exit("Python 3.9 ou plus récent est nécessaire.")

    if options.recreer and DOSSIER_VENV.exists():
        print("Suppression de l'ancien environnement...")
        shutil.rmtree(DOSSIER_VENV)

    if not DOSSIER_VENV.exists():
        print("Création de l'environnement virtuel...")
        venv.create(DOSSIER_VENV, with_pip=True)
    else:
        print("Environnement existant, mise à jour des paquets.")

    py = python_du_venv()
    lancer(py, "-m", "pip", "install", "--upgrade", "pip")
    lancer(py, "-m", "pip", "install", *PAQUETS)

    # Rend l'environnement visible dans Jupyter / VS Code
    lancer(py, "-m", "ipykernel", "install", "--user",
           "--name", NOM_KERNEL, "--display-name", "Python (retards-trains)")

    # Sauvegarde les versions exactes pour reproduire l'environnement
    with open(RACINE / "requirements.txt", "w", encoding="utf-8") as f:
        subprocess.run([str(py), "-m", "pip", "freeze"], check=True, stdout=f)

    activer = (r".venv\Scripts\activate" if sys.platform == "win32"
               else "source .venv/bin/activate")
    print("\nTerminé.")
    print(f"Activer l'environnement : {activer}")
    print("Lancer le notebook      : jupyter lab")
    print("Lancer le script        : python prepare-data.py")


if __name__ == "__main__":
    main()