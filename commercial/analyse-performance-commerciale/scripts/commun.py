"""Validation commune : JSON strict, calcul décimal et sortie UTF-8."""
import json,sys,re
from decimal import Decimal, localcontext, ROUND_HALF_UP

def schema(d,keys):
    if type(d) is not dict or set(d)!=set(keys.split()):
        raise ValueError("Schéma exact requis")
def dec(x,nullable=False,signed=False):
    if x is None and nullable:return None
    if type(x) not in (int,float,Decimal,str):raise ValueError("Nombre attendu")
    if len(str(x))>40:raise ValueError("Nombre trop long")
    v=Decimal(str(x))
    if not v.is_finite() or abs(v)>Decimal("1000000000000") or v.as_tuple().exponent < -6 or (not signed and v<0):
        raise ValueError("Nombre hors limites")
    return v
def whole(x,low=0,high=1000000):
    if type(x) is not int or not low<=x<=high:raise ValueError("Entier hors limites")
    return x
def yes(x):
    if type(x) is not bool:raise ValueError("Booléen attendu")
    return x
def code(x):
    if type(x) is not str or not re.fullmatch(r"[A-Z0-9_-]{1,32}",x):
        raise ValueError("Code agrégé fictif attendu")
    return x
def unique(rows,k="code",limit=200):
    if type(rows) is not list or not 1<=len(rows)<=limit:raise ValueError("Liste hors limites")
    seen=set()
    for r in rows:
        if type(r) is not dict or k not in r:raise ValueError("Code manquant")
        c=code(r[k])
        if c in seen:raise ValueError("Code dupliqué")
        seen.add(c)
    return rows
def sum_known(seq):
    seq=list(seq)
    return None if any(v is None for v in seq) else sum(seq,Decimal(0))
def delta(a,b):
    return None if a is None or b is None else a-b
def ratio(a,b):
    return None if a is None or b is None or b<=0 else a/b*100
def fmt(v):
    if isinstance(v,Decimal):
        return format(v.quantize(Decimal("0.000001"),rounding=ROUND_HALF_UP),"f")
    raise TypeError("Type non sérialisable")
def no_duplicates(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError("Clé JSON dupliquée")
        d[k]=v
    return d
def cli(calculate):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv)!=2:raise ValueError("Usage : python script.py fichier.json")
        with open(sys.argv[1],encoding="utf-8") as f:
            d=json.load(f,parse_float=Decimal,object_pairs_hook=no_duplicates)
        with localcontext() as ctx:
            ctx.prec=60
            print(json.dumps(calculate(d),ensure_ascii=False,default=fmt,allow_nan=False,indent=2))
    except (ValueError,TypeError,ArithmeticError,OSError) as e:
        print(str(e),file=sys.stderr);return 2
    return 0

def currency(x):
    if type(x) is not str or not re.fullmatch(r"[A-Z]{3}",x):
        raise ValueError("Code devise à trois lettres attendu")
    return x

def date_iso(x,nullable=False):
    from datetime import date
    if nullable and x is None:return None
    if type(x) is not str or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",x):raise ValueError("Date AAAA-MM-JJ attendue")
    return date.fromisoformat(x)

def probability(x):
    v=dec(x)
    if v>1:raise ValueError("Probabilité ou taux décimal entre 0 et 1")
    return v

def fraction(a,b):
    return None if a is None or b is None or b<=0 else a/b

def basis(x,expected):
    if x!=expected:raise ValueError("Base de mesure non comparable")
