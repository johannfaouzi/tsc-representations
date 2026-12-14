"""Compare the own KG-MTP (tsrep.impl.kg_mtp) with the official implementation.

Usage: python scripts/compare_kgmtp_official.py <KG-MTP clone> [<repository root>]

The official repository has no licence, so it is not included; clone it first:
    git clone https://github.com/WangPanJie2024/KG-MTP
    git -C KG-MTP checkout fd1d84fd809e178f45a6f2a68a74b82965733bec

Prints the test accuracy of both on resamples 0-2 of five datasets, with the same
classifier (standardisation + RidgeClassifierCV). Results: results/checks/.
"""
import importlib.util
import sys
from itertools import combinations

import numpy as np
import torch
from scipy import fftpack
from sklearn.linear_model import RidgeClassifierCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from tsrep.cores import KGMTPPublished
from tsrep.data import load_dataset, resample

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("kgmtp_official", root + "/models/KGMTP.py")
K = importlib.util.module_from_spec(spec)
sys.modules["kgmtp_official"] = K
spec.loader.exec_module(K)
spec = importlib.util.spec_from_file_location("kgmtp_tools", root + "/utils/tools.py")
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)


def weights():
    out = []
    for n, scale in zip(range(1, 6), (1, 1, 1, 2, 5), strict=True):
        c = list(combinations(range(6), n))
        W = -np.ones((len(c), 6), np.float32)
        for i, cc in enumerate(c):
            W[i, list(cc)] = (6 - n) / n
        out.append(W * scale)
    return np.concatenate(out)


def clf():
    return make_pipeline(StandardScaler(), RidgeClassifierCV(alphas=np.logspace(-3, 3, 10)))


def reps(x):
    return [x, np.stack([fftpack.hilbert(s) for s in x]), np.diff(x, 1)]


d = sys.argv[2] if len(sys.argv) > 2 else "."
print("dataset,resample,official,own")
for name in ["GunPoint", "ItalyPowerDemand", "Beef", "DodgerLoopDay", "GesturePebbleZ1"]:
    ds = load_dataset(name, d + "/datasets")
    for k in range(3):
        Xtr, ytr, Xte, yte = resample(ds, k, d + "/PythonResampleIndices")
        xtr, xte = Xtr[:, 0], Xte[:, 0]
        ms = [K.KGMTP(num_features=50000 // 3, weights=weights()) for _ in range(3)]
        tr = [m.fit(r) for m, r in zip(ms, reps(xtr), strict=True)]
        te = [m.predict(r) for m, r in zip(ms, reps(xte), strict=True)]
        sc = T.SparseScaler()
        Htr = np.array(sc.fit_transform(torch.FloatTensor(np.c_[tuple(t[1] for t in tr)])))
        Hte = np.array(sc.transform(torch.FloatTensor(np.c_[tuple(t[1] for t in te)])))
        c = clf().fit(np.c_[tuple(np.nan_to_num(t[0]) for t in tr) + (Htr,)], ytr)
        a_off = c.score(np.c_[tuple(np.nan_to_num(t[0]) for t in te) + (Hte,)], yte)
        p = KGMTPPublished(random_state=k).fit(Xtr)
        a_own = clf().fit(p.transform(Xtr), ytr).score(p.transform(Xte), yte)
        print(f"{name},{k},{a_off:.4f},{a_own:.4f}", flush=True)
