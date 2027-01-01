"""Original, small synthetic experiments for M06; no external data."""
from __future__ import annotations
import hashlib
from io import StringIO
from math import isfinite, fsum
from numbers import Real
import numpy as np
import pandas as pd
from scipy.linalg import solve
from scipy.integrate import quad
from scipy.sparse import csr_matrix
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split

FEATURES = ["marker_a", "marker_b"]
FASTA = ">synthetic_a\nACGTAC\n>synthetic_b\nGGNN\n"

def mean_signal(values):
    try:
        if len(values) == 0 or not all(isinstance(v, Real) and not isinstance(v, bool) and isfinite(v) for v in values):
            raise ValueError("Expected nonempty finite real values")
        return fsum(values) / len(values)
    except OverflowError as exc:
        raise ValueError("Input or sum exceeds numerical range") from exc

def join_metadata(measurements, metadata):
    if measurements["donor"].isna().any() or metadata["donor"].isna().any():
        raise ValueError("Null donor key")
    if not metadata["donor"].is_unique:
        raise ValueError("Duplicate donor key")
    out = measurements.merge(metadata, on="donor", how="left",
                             validate="many_to_one", indicator=True)
    if len(out) != len(measurements) or not out["_merge"].eq("both").all():
        raise ValueError("Unmatched donor")
    return out.drop(columns="_merge")

def normalize_counts(x):
    x = np.asarray(x, dtype=float)
    if x.ndim != 2 or min(x.shape) == 0 or not np.isfinite(x).all() or (x < 0).any():
        raise ValueError("Expected finite nonnegative 2D counts")
    with np.errstate(over="ignore"):
        totals = x.sum(axis=1, keepdims=True)
    if not np.isfinite(totals).all():
        raise ValueError("Library total outside finite float range")
    if (totals <= 0).any():
        raise ValueError("Zero library")
    return (x / totals) * 1e6

def gc_bounds(seq):
    seq = seq.upper()
    if not seq or set(seq) - set("ACGTN"):
        raise ValueError("Expected nonempty ACGTN sequence")
    gc = seq.count("G") + seq.count("C")
    unknown = seq.count("N")
    known = len(seq) - unknown
    return {"length":len(seq), "known_fraction":gc/known if known else None,
            "lower":gc/len(seq), "upper":(gc+unknown)/len(seq)}

def bio_records(fasta=FASTA):
    from Bio import SeqIO
    records = list(SeqIO.parse(StringIO(fasta), "fasta"))
    if not records:
        raise ValueError("No sequence records")
    if len({r.id for r in records}) != len(records):
        raise ValueError("Duplicate sequence identifiers")
    for r in records:
        gc_bounds(str(r.seq))
    return records

def pooled_gc(sequences):
    """Composition per base, not per record; all sequences use ACGTN contract."""
    total = gc = unknown = 0
    for seq in sequences:
        gc_bounds(seq)
        seq = seq.upper()
        total += len(seq)
        gc += seq.count("G") + seq.count("C")
        unknown += seq.count("N")
    if total == 0:
        raise ValueError("No bases")
    return {"length":total, "gc":gc, "unknown":unknown,
            "known_fraction":gc/(total-unknown) if total>unknown else None,
            "lower":gc/total, "upper":(gc+unknown)/total}


def align_observations(ids, metadata):
    """Reject incomplete or duplicate IDs; align exact observation keys."""
    ids = pd.Index(ids)
    if (not ids.is_unique or ids.hasnans or
            not metadata.index.is_unique or metadata.index.hasnans or
            set(ids) != set(metadata.index)):
        raise ValueError("Observation IDs must match uniquely")
    return metadata.reindex(ids).copy()


def donor_leakage_demo():
    """Constructed nearest-neighbor example; no estimate of real leakage."""
    from sklearn.neighbors import KNeighborsClassifier
    x = np.array([[0.], [1.], [10.], [11.]])
    y = np.array([0, 1, 0, 1])
    # Each donor has two identical technical replicates.
    memorized = KNeighborsClassifier(n_neighbors=1).fit(x, y).predict(x.copy())
    train, test = [0, 3], [1, 2]
    heldout = KNeighborsClassifier(n_neighbors=1).fit(x[train], y[train]).predict(x[test])
    return {"row_accuracy":float(np.mean(memorized == y)),
            "donor_accuracy":float(np.mean(heldout == y[test])),
            "baseline":float(np.mean(y[test] == 0)),
            "heldout_predictions":heldout.tolist()}


def make_anndata():
    import anndata as ad
    counts = csr_matrix([[1,2,0],[4,0,5]])
    obs = pd.DataFrame({"batch":["B1","B2"]},index=["S1","S2"])
    var = pd.DataFrame(index=["G1","G2","G3"])
    obj = ad.AnnData(X=counts, obs=align_observations(["S1","S2"], obs), var=var)
    obj.layers["counts"] = obj.X.copy()
    return obj

def numeric_controls():
    A = np.array([[2.,1.],[1.,3.]])
    b = np.array([5.,5.])
    x = solve(A,b)
    v,err = quad(lambda t:t*t,0,1)
    return x, np.linalg.norm(b-A@x),v,err

def synthetic(seed=42, confounded=False):
    """40 independent synthetic donors; 3 technical measurements each."""
    rng = np.random.default_rng(seed)
    meta, measurements = [], []
    for i in range(40):
        condition = i % 2
        batch = condition if confounded else (i//2)%2
        donor = f"D{i:02}"
        shift = rng.normal(0,.7)
        meta.append({"donor":donor,"condition":condition,"batch":f"B{batch}"})
        for replicate in range(3):
            a=2+1.5*condition+.25*batch+shift+rng.normal(0,.25)
            b=5-.5*condition+.4*batch+shift+rng.normal(0,.3)
            # All marker_b measurements missing for two donors.
            if i in (3,12) or (replicate==0 and i%5==0):
                b=np.nan
            measurements.append({"donor":donor,"replicate":replicate,
                                 "marker_a":a,"marker_b":b})
    return pd.DataFrame(measurements),pd.DataFrame(meta)

def aggregate(measurements,metadata):
    if measurements["replicate"].isna().any():
        raise ValueError("Null technical replicate key")
    if metadata[["condition","batch"]].isna().any().any():
        raise ValueError("Missing condition or batch")
    if any(not pd.api.types.is_numeric_dtype(measurements[f]) or pd.api.types.is_bool_dtype(measurements[f]) for f in FEATURES):
        raise ValueError("Markers must be numeric")
    if np.isinf(measurements[FEATURES].to_numpy(dtype=float, na_value=np.nan)).any():
        raise ValueError("Infinite marker value")
    if measurements.duplicated(["donor","replicate"]).any():
        raise ValueError("Duplicate technical measurement")
    merged=join_metadata(measurements,metadata)
    donor=merged.groupby(["donor","condition","batch"],as_index=False)[FEATURES].mean()
    if not donor.donor.is_unique or len(donor)!=len(metadata):
        raise ValueError("Unexpected donor grain")
    return donor

def project(seed=42,confounded=False):
    measurements, metadata = synthetic(seed,confounded)
    donor=aggregate(measurements,metadata)
    train,test=train_test_split(donor,test_size=.3,random_state=seed,
                                stratify=donor["condition"])
    if not set(train.donor).isdisjoint(test.donor):
        raise ValueError("Donor leakage")
    if train[FEATURES].isna().all().any():
        raise ValueError("All-missing training feature")
    model=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),
                        LogisticRegression(max_iter=1000,random_state=seed))
    model.fit(train[FEATURES],train.condition)
    baseline=DummyClassifier(strategy="most_frequent").fit(train[FEATURES],train.condition)
    pred=model.predict(test[FEATURES])
    basepred=baseline.predict(test[FEATURES])
    metrics={"accuracy":float(accuracy_score(test.condition,pred)),
             "baseline":float(accuracy_score(test.condition,basepred)),
             "confusion":confusion_matrix(test.condition,pred,labels=[0,1]).tolist(),
             "train_donors":len(train),"test_donors":len(test),
             "missing_donors":int(donor.marker_b.isna().sum())}
    return donor,train,test,model,metrics

def frame_hash(frame):
    """Stable for the same CSV serialization and software version."""
    return hashlib.sha256(frame.to_csv(index=False,lineterminator="\n",
        float_format="%.10g",na_rep="NA").encode("utf-8")).hexdigest()

# Optional experiment: independent uniform synthetic identifiers, no real data.
def collision_probability(n, m=365):
    """Exact probability of >=1 collision, using a stable complement."""
    from math import log1p, expm1
    if type(n) is not int or type(m) is not int or n < 0 or m < 1:
        raise ValueError("n >= 0 and m >= 1 must be integers")
    if n > m:
        return 1.0
    if n < 2:
        return 0.0
    return -expm1(fsum(log1p(-i/m) for i in range(n)))


def collision_flags(draws):
    """One flag per experiment (row); sorting only within each row."""
    draws = np.asarray(draws)
    if draws.ndim != 2:
        raise ValueError("Expected rows of draws")
    ordered = np.sort(draws, axis=1)
    return (ordered[:, 1:] == ordered[:, :-1]).any(axis=1)


def collision_experiment(n, m=365, repetitions=10000, batch=2000, seed=42,
                         method="vector"):
    """Return reproducible count and array bytes; profile separately from RNG."""
    from math import sqrt
    p = collision_probability(n, m)
    if (type(repetitions) is not int or type(batch) is not int
            or repetitions < 1 or batch < 1 or method not in {"vector", "scalar"}):
        raise ValueError("Positive integer repetitions/batch; valid method")
    rng = np.random.default_rng(seed)
    hits = 0
    buffer_bytes = 0
    for start in range(0, repetitions, batch):
        r = min(batch, repetitions-start)
        # Exact boundaries need no sampled array.
        if n < 2 or n > m:
            hits += r if n > m else 0
            continue
        draws = rng.integers(0, m, size=(r, n), dtype=np.int64)
        # Count principal arrays, not process memory or sort workspace.
        if method == "vector":
            flags = collision_flags(draws)
            buffer_bytes = max(buffer_bytes, 2*draws.nbytes + r*(n-1) + flags.nbytes)
            hits += int(flags.sum())
        else:
            buffer_bytes = max(buffer_bytes, draws.nbytes)
            hits += sum(len(set(row)) != n for row in draws)
    phat = hits / repetitions
    # Wilson interval, normal-score approximation at each n (not simultaneous).
    z = 1.959963984540054
    d = 1 + z*z/repetitions
    center = (phat + z*z/(2*repetitions))/d
    half = z*sqrt(phat*(1-phat)/repetitions + z*z/(4*repetitions**2))/d
    lo, hi = max(0.0, center-half), min(1.0, center+half)
    if hits == 0:
        lo = 0.0
    if hits == repetitions:
        hi = 1.0
    if n < 2 or n > m:
        lo = hi = p  # analytically determined boundaries
    return {"n": n, "m": m, "repetitions": repetitions, "hits": hits,
            "estimate": phat, "exact": p, "se": sqrt(phat*(1-phat)/repetitions),
            "lo": lo, "hi": hi, "array_bytes": buffer_bytes}


def collision_curve(sizes=(5, 10, 15, 20, 23, 30, 40, 50, 60),
                    m=365, repetitions=20000, batch=2000, seed=42):
    """Independent RNG stream for each n; same configuration reproduces results."""
    children = np.random.SeedSequence(seed).spawn(len(sizes))
    return pd.DataFrame([collision_experiment(n, m, repetitions, batch, child)
                         for n, child in zip(sizes, children)])


def plot_collision_curve(table):
    """Draw theory, simulation and pointwise 95% Wilson intervals."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    m = int(table.m.iloc[0])
    x = np.arange(int(table.n.min()), int(table.n.max())+1)
    ax.plot(x, [collision_probability(int(n), m) for n in x],
            color="#254d77", lw=2, label="Teoría exacta")
    ax.errorbar(table.n, table.estimate,
                yerr=np.vstack([table.estimate-table.lo, table.hi-table.estimate]),
                fmt="o", color="#b47c23", capsize=3, label="MC + IC 95 %")
    ax.set(xlabel="Identificadores por ensayo (n)",
           ylabel="Probabilidad de colisión", ylim=(-.03, 1.03),
           title=f"Claves sintéticas uniformes (m={m})")
    ax.grid(alpha=.2)
    ax.legend(loc="lower right")
    fig.tight_layout()
    return fig
