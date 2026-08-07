import unittest
from pathlib import Path


class TestGPUPlotting(unittest.TestCase):
    def test_plot_does_not_close_before_showing(self):
        source = Path("notebooks/scripts/gpu_plotting.py").read_text()
        close_idx = source.find("plt.close(fig)")
        return_idx = source.find("if show:\n            return fig")
        self.assertGreater(return_idx, -1)
        self.assertGreater(
            return_idx,
            close_idx,
            "plt.close(fig) must appear after the show=True return path",
        )

