"""Módulo de geração, ingestão, normalização incremental e impressão digital de streams.

Disciplina: FACOM32701 — Ciência de Dados II (UFU)
Tema 1: BIRCH com CF-tree simplificada
"""

import hashlib
import numpy as np
import pandas as pd

RANDOM_STATE = 42

# Base sintética
SYN_N_POR_FASE = 5_000
SYN_DESVIO = 0.7

# Base real Elec2
ELEC2_FEATURES = ["nswprice", "nswdemand", "vicprice", "vicdemand", "transfer"]

# Normalização incremental
CLIP_Z = 5.0


def gerar_base_sintetica(n_por_fase=SYN_N_POR_FASE, desvio=SYN_DESVIO, seed=RANDOM_STATE):
    """Gera um stream 2D com 3 clusters e drift gradual na fase 2.

    Retorna:
        X     -> matriz (n, 2) na ORDEM DE CHEGADA
        y     -> rótulo verdadeiro (cluster de origem), usado só na avaliação
        fase  -> fase do stream (1, 2 ou 3) de cada objeto
    """
    rng = np.random.default_rng(seed)
    centros_ini = np.array([[0.0, 0.0], [6.0, 0.0], [3.0, 5.0]])
    centros_fim = np.array([[2.0, 3.0], [8.0, 4.0], [5.0, 9.0]])

    X, y, fase = [], [], []
    n_total = 3 * n_por_fase
    for t in range(n_total):
        f = t // n_por_fase + 1
        if f == 1:
            centros = centros_ini
        elif f == 2:
            alpha = (t - n_por_fase) / n_por_fase
            centros = (1 - alpha) * centros_ini + alpha * centros_fim
        else:
            centros = centros_fim

        c = rng.integers(0, 3)
        X.append(rng.normal(centros[c], desvio))
        y.append(c)
        fase.append(f)

    return np.array(X), np.array(y), np.array(fase)


def carregar_elec2():
    """Carrega a base Elec2 sequencialmente via river.datasets.Elec2()."""
    from river import datasets

    registros, rotulos = [], []
    for x, y in datasets.Elec2():
        registros.append(x)
        rotulos.append(int(y))

    df_elec = pd.DataFrame(registros)
    df_elec.insert(0, "ordem", np.arange(len(df_elec)))
    df_elec["classe"] = rotulos

    X_elec = df_elec[ELEC2_FEATURES].to_numpy(dtype=float)
    y_elec = df_elec["classe"].to_numpy()
    return df_elec, X_elec, y_elec


class WelfordScaler:
    """Padronização z-score incremental (algoritmo de Welford).

    Memória O(d): guarda apenas n, média e M2 por atributo, nunca os objetos.
    """

    def __init__(self):
        self.n = 0
        self.mean = None
        self.M2 = None

    def learn_one(self, x):
        x = np.asarray(x, dtype=float)
        if self.mean is None:
            self.mean = np.zeros_like(x)
            self.M2 = np.zeros_like(x)
        self.n += 1
        delta = x - self.mean
        self.mean += delta / self.n
        self.M2 += delta * (x - self.mean)
        return self

    @property
    def std(self):
        if self.n < 2:
            return np.ones_like(self.mean)
        s = np.sqrt(self.M2 / self.n)
        return np.where(s == 0, 1.0, s)

    def transform_one(self, x, clip=None):
        x = np.asarray(x, dtype=float)
        if self.n == 0:
            return np.zeros_like(x)
        z = (x - self.mean) / self.std
        if clip is not None:
            z = np.clip(z, -clip, clip)
        return z


def normalizar_stream_welford(X, clip=CLIP_Z):
    """Normaliza o stream na ordem de chegada: transforma com o passado e depois aprende."""
    scaler = WelfordScaler()
    Z = np.empty_like(X, dtype=float)
    for i, x in enumerate(X):
        Z[i] = scaler.transform_one(x, clip)
        scaler.learn_one(x)
    return Z, scaler


def stream_fingerprint(X, y, nome=""):
    """Gera impressão digital determinística SHA-256 sobre matriz de entrada e rótulos."""
    X_arr = np.ascontiguousarray(X, dtype=np.float64)
    y_arr = np.ascontiguousarray(y, dtype=np.int64)
    h = hashlib.sha256()
    h.update(f"{X_arr.shape}".encode("utf-8"))
    h.update(X_arr.tobytes())
    h.update(y_arr.tobytes())
    digest = h.hexdigest()
    return {
        "nome": nome,
        "n_objetos": int(X_arr.shape[0]),
        "n_atributos": int(X_arr.shape[1]),
        "sha256": digest,
        "curto": digest[:16],
    }


def iterar_stream(Z, y):
    """Itera sobre o stream normalizado objeto a objeto (yield x, y_i)."""
    for x, yi in zip(Z, y):
        yield x, yi


if __name__ == "__main__":
    X_syn, y_syn, _ = gerar_base_sintetica()
    Z_syn, _ = normalizar_stream_welford(X_syn)
    fp_syn_bruto = stream_fingerprint(X_syn, y_syn, "Sintética (bruta)")
    fp_syn_norm = stream_fingerprint(Z_syn, y_syn, "Sintética (Welford)")

    _, X_elec, y_elec = carregar_elec2()
    Z_elec, _ = normalizar_stream_welford(X_elec)
    fp_elec_bruto = stream_fingerprint(X_elec, y_elec, "Elec2 (bruta)")
    fp_elec_norm = stream_fingerprint(Z_elec, y_elec, "Elec2 (Welford)")

    for fp in [fp_syn_bruto, fp_syn_norm, fp_elec_bruto, fp_elec_norm]:
        print(
            f"{fp['nome']:22s} | shape=({fp['n_objetos']:,}, {fp['n_atributos']}) "
            f"| sha256={fp['sha256']} (curto={fp['curto']})"
        )
