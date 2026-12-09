from pathlib import Path
import pandas as pd

dossier = Path("Data")
dossier.mkdir(exist_ok=True)

cols = ["BETRIEBSTAG", "PRODUKT_ID", "BETREIBER_ABK", "LINIEN_TEXT",
        "VERKEHRSMITTEL_TEXT", "HALTESTELLEN_NAME", "ANKUNFTSZEIT",
        "AN_PROGNOSE", "AN_PROGNOSE_STATUS", "FAELLT_AUS_TF", "DURCHFAHRT_TF"]

MESURES = dict(arrets=("retard_min", "size"),
               retards_3min=("retard_3", "sum"),
               retards_5min=("retard_5", "sum"),
               somme_retard_min=("retard_min", "sum"))


def traiter(fichier):
    df = pd.read_csv(fichier, sep=";", usecols=cols,
                     encoding="utf-8", low_memory=False)

    df = df[(df["PRODUKT_ID"] == "Zug")
            & (df["AN_PROGNOSE_STATUS"] == "REAL")
            & (df["FAELLT_AUS_TF"].astype(str).str.lower() != "true")
            & (df["DURCHFAHRT_TF"].astype(str).str.lower() != "true")].copy()

    for c in ["ANKUNFTSZEIT", "AN_PROGNOSE"]:
        df[c] = pd.to_datetime(df[c], dayfirst=True, format="mixed", errors="coerce")
    df = df.dropna(subset=["ANKUNFTSZEIT", "AN_PROGNOSE"])

    brut = (df["AN_PROGNOSE"] - df["ANKUNFTSZEIT"]).dt.total_seconds() / 60
    df["retard_min"] = (brut + 720) % 1440 - 720
    nb_corriges = int((brut.abs() > 720).sum())

    avant = len(df)
    df = df[df["retard_min"].between(-30, 180)].copy()
    nb_ecartes = avant - len(df)

    df["BETRIEBSTAG"] = pd.to_datetime(df["BETRIEBSTAG"], dayfirst=True,
                                       format="mixed", errors="coerce")
    df["heure"] = df["ANKUNFTSZEIT"].dt.hour
    df["retard_3"] = df["retard_min"] >= 3
    df["retard_5"] = df["retard_min"] >= 5

    df = df.rename(columns={"BETREIBER_ABK": "COMPAGNIE", "LINIEN_TEXT": "LIGNE",
                            "VERKEHRSMITTEL_TEXT": "CATEGORIE",
                            "HALTESTELLEN_NAME": "GARE"})
    for c in ["COMPAGNIE", "LIGNE", "CATEGORIE", "GARE"]:
        df[c] = df[c].fillna("?").astype(str).str.strip()

    lignes = (df.groupby(["BETRIEBSTAG", "COMPAGNIE", "LIGNE", "CATEGORIE", "heure"],
                         as_index=False).agg(**MESURES))
    gares = (df.groupby(["BETRIEBSTAG", "GARE", "COMPAGNIE", "CATEGORIE", "heure"],
                        as_index=False).agg(**MESURES))
    croise = (df.groupby(["BETRIEBSTAG", "COMPAGNIE", "LIGNE", "CATEGORIE", "GARE"],
                         as_index=False).agg(**MESURES))
    return lignes, gares, croise, nb_corriges, nb_ecartes


def finaliser(morceaux, cles):
    t = pd.concat(morceaux, ignore_index=True)
    t = t.groupby(cles, as_index=False).sum()
    for c in cles:
        if c not in ("BETRIEBSTAG", "heure"):
            t[c] = t[c].astype("category")
    return t


fichiers = sorted(f for f in dossier.glob("2026-10-*.csv")
                  if f.name.lower().endswith("_istdaten.csv"))
print(len(fichiers), "fichiers trouvés")
if not fichiers:
    raise SystemExit(f"Aucun fichier dans {dossier.resolve()}")

L, G, X = [], [], []
for f in fichiers:
    l, g, x, corr, ecart = traiter(f)
    L.append(l); G.append(g); X.append(x)
    print(f"OK {f.name} | lignes: {len(l)} | gares: {len(g)} | croisé: {len(x)} "
          f"| dates corrigées: {corr} | écartés: {ecart}")

lignes = finaliser(L, ["BETRIEBSTAG", "COMPAGNIE", "LIGNE", "CATEGORIE", "heure"])
gares = finaliser(G, ["BETRIEBSTAG", "GARE", "COMPAGNIE", "CATEGORIE", "heure"])
croise = finaliser(X, ["BETRIEBSTAG", "COMPAGNIE", "LIGNE", "CATEGORIE", "GARE"])

lignes.to_csv(dossier / "lignes_octobre.csv", index=False)
gares.to_csv(dossier / "gares_octobre.csv", index=False)
croise.to_csv(dossier / "lignes_gares_octobre.csv", index=False)

print("lignes:", lignes.shape, "| gares:", gares.shape, "| croisé:", croise.shape)
print("catégories :", sorted(lignes["CATEGORIE"].astype(str).unique()))
print("jours :", lignes["BETRIEBSTAG"].nunique())