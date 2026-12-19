The tests check the saved ELBO training curve and test-set KL reduction. Run them from the repository root:

```bash
python -m pip install -r src/requirements.txt pytest
PYTHONPATH=src python -m pytest tests/
```
