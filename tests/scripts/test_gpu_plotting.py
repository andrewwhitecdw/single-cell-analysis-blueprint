import anndata
import numpy as np
import pandas as pd
import pytest

cudf = pytest.importorskip("cudf")

from notebooks.scripts.gpu_plotting import GPUUMAPPlotter


def _make_adata():
    obs = pd.DataFrame({"leiden": ["0", "1", "0"]})
    obsm = {"X_umap": np.random.rand(3, 2).astype("float32")}
    return anndata.AnnData(obs=obs, obsm=obsm)


def test_all_invalid_color_keys_raises():
    adata = _make_adata()
    with pytest.raises(ValueError, match="No valid color keys found"):
        GPUUMAPPlotter(adata, coords_keys="X_umap", color_keys=["missing_key"])


def test_partial_invalid_color_keys_keeps_valid():
    adata = _make_adata()
    plotter = GPUUMAPPlotter(adata, coords_keys="X_umap", color_keys=["missing_key", "leiden"])
    assert plotter.color_keys == ["leiden"]
