from pathlib import Path

import numpy as np

from mylib.results import load_elbo_results


RESULTS_DIR = Path(__file__).resolve().parents[1] / 'results' / '03_routers'


def test_elbo_training_curve():
    curve, epoch, _, _ = load_elbo_results(RESULTS_DIR)

    assert list(curve.index) == list(range(6))
    assert set(curve.columns) == {'train', 'validation'}
    assert epoch == 4
    assert np.isfinite(curve.to_numpy()).all()
    assert curve.loc[epoch, 'validation'] < curve.loc[0, 'validation']


def test_elbo_test_kl_reduction():
    _, _, before, after = load_elbo_results(RESULTS_DIR)

    assert after < before
    assert round(100 * (before - after) / before, 2) == 10.75
