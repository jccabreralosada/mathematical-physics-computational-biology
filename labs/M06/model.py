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
    if len(values) == 0 or not all(isinstance(v, Real) and not isinstance(v, bool) and isfinite(v) for v in values):
        raise ValueError("Expected nonempty finite real values")
    try:
        return fsum(values) / len(values)
    except OverflowError as exc:
        raise ValueError("Sum exceeds numerical range") from exc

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
    if x.ndim != 2 or not np.isfinite(x).all() or (x < 0).any():
        raise ValueError("Expected finite nonnegative 2D counts")
    totals = x.sum(axis=1, keepdims=True)
    if (totals <= 0).any():
        raise ValueError("Zero library")
    return 1e6 * x / totals

def gc_bounds(seq):
    seq = seq.upper()
    if not seq or set(seq) - set("ACGTN"):
        raise ValueError("Expected nonempty ACGTN sequence")
    gc = seq.count("G") + seq.count("C")
    unknown = seq.count("N")
    known = len(seq) - unknown
    return {"length":len(seq), "known_fraction":gc/known if known else None,
            "lower":gc/len(seq), "upper":(gc+unknown)/len(seq)}

def bio_records():
    from Bio import SeqIO
    records = list(SeqIO.parse(StringIO(FASTA), "fasta"))
    if len({r.id for r in records}) != len(records):
        raise ValueError("Duplicate sequence identifiers")
    for r in records:
        gc_bounds(str(r.seq))
    return records

def make_anndata():
    import anndata as ad
    counts = csr_matrix([[1,2,0],[4,0,5]])
    obs = pd.DataFrame({"batch":["B1","B2"]},index=["S1","S2"])
    var = pd.DataFrame(index=["G1","G2","G3"])
    obj = ad.AnnData(X=counts, obs=obs, var=var)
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
