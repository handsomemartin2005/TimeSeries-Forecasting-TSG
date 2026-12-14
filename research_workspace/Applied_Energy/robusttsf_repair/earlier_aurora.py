"""Run the earlier disjoint backtest from scratch with the archive learning rate."""
from types import SimpleNamespace

import retrain_aurora as study


if __name__ == "__main__":
    study.FOLDS = {"earlier": study.FOLDS["earlier"]}
    study.EPOCHS = 20
    study.LEARNING_RATE = 2e-5
    study.run(SimpleNamespace(folds=["earlier"], output=study.HERE / "earlier_stable_results"))
