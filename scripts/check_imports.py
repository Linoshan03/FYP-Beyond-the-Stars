import sys, importlib
print("python", sys.version.split()[0])
mods = ["duckdb","pandas","pyarrow","sklearn","statsmodels","scipy","torch","transformers",
        "sentence_transformers","bertopic","umap","hdbscan","gensim","matplotlib","plotly","streamlit","ipykernel"]
for m in mods:
    try:
        mod = importlib.import_module(m); print(f"OK   {m:22s} {getattr(mod,'__version__','')}")
    except Exception as e:
        print(f"FAIL {m:22s} {e}")
import torch; print("MPS available:", torch.backends.mps.is_available())
