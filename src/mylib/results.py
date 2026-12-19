"""Load the saved router experiment and the selected ELBO training curve."""

from pathlib import Path

import numpy as np
import pandas as pd


def load_elbo_results(results_dir: Path):
    """Return the train/validation KL curve, selected epoch and test KL values."""
    history = pd.read_csv(results_dir / 'history.csv')
    selection = pd.read_csv(results_dir / 'selection.csv').set_index('model')
    summary = pd.read_csv(results_dir / 'test_summary.csv').set_index('model')

    learning_rate = selection.loc[3, 'lr']
    epoch = int(selection.loc[3, 'epoch'])
    curve = history[(history.model == 3) & np.isclose(history.lr, learning_rate)]
    curve = curve.pivot(index='epoch', columns='split', values='kl')
    before, after = summary.loc[[1, 3], 'kl']
    if not np.isclose(before - after, summary.loc[3, 'kl_gain']):
        raise ValueError('Saved KL gain does not match the test summary')
    return curve, epoch, before, after
