"""Indicateurs d'absence sur agrégats autorisés, Python 3.9+ sans dépendance."""
import json
import math
import sys

FIELDS = {"heures_prevues", "heures_absence", "effectif_moyen", "episodes_debutes", "personnes_exposees", "personnes_absentes", "episodes_clos_cohorte", "heures_cohorte_close"}
COUNTS = {"episodes_debutes", "personnes_exposees", "personnes_absentes", "episodes_clos_cohorte"}


def validate(value, integer=False):
    if value is None:
        return
    if type(value) not in (int, float) or (integer and type(value) is not int) or value < 0 or not math.isfinite(value):
        raise ValueError("Valeur non négative finie ou null requise; compte entier")


def divide(n, d, factor=1):
    if n is None or d is None or d == 0:
        return None
    result = n / d * factor
    if not math.isfinite(result):
        raise ValueError("Résultat non fini")
    return round(result, 6)


def calculate(data):
    if not isinstance(data, dict) or set(data) != {"agregats_autorises", "donnees"} or data["agregats_autorises"] is not True:
        raise ValueError("Schéma exact et agrégats autorisés requis")
    d = data["donnees"]
    if not isinstance(d, dict) or set(d) != FIELDS:
        raise ValueError("Champs exacts requis; aucune donnée individuelle")
    for key, value in d.items():
        validate(value, key in COUNTS)
    h, a, m, e, p, q, c, t = (d[k] for k in ("heures_prevues", "heures_absence", "effectif_moyen", "episodes_debutes", "personnes_exposees", "personnes_absentes", "episodes_clos_cohorte", "heures_cohorte_close"))
    if h is not None and a is not None and a > h:
        raise ValueError("Absences supérieures aux heures prévues")
    if p is not None and q is not None and q > p:
        raise ValueError("Personnes absentes supérieures aux personnes exposées")
    if c == 0 and t is not None and t > 0:
        raise ValueError("Heures de cohorte sans épisode clos")
    return {
        "taux_absence_pct": divide(a, h, 100),
        "frequence_debuts_pour_100_effectif_moyen": divide(e, m, 100),
        "part_personnes_absentes_pct": divide(q, p, 100),
        "duree_moyenne_cohorte_close_heures": divide(t, c),
        "limite": "Contrôles arithmétiques seulement. Champs, périodes, cohorte, sources et confidentialité à valider."
    }


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage : python calculs-absenteisme.py donnees.json")
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(calculate(json.load(f)), ensure_ascii=False, allow_nan=False, indent=2))
    except (ValueError, TypeError, OverflowError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
