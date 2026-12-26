import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.normalize_swc import normalize_slither_detector
from src.evaluate import compute_metrics

def test_normalize_reentrancy():
    cat, swc = normalize_slither_detector("reentrancy-eth")
    assert cat == "Reentrancy"
    assert swc == "SWC-107"

def test_compute_metrics_zero_division():
    p, r, f1 = compute_metrics(0, 0, 0)
    assert (p, r, f1) == (0.0, 0.0, 0.0)
