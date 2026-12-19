************
Installation
************

Run the main experiment in `Google Colab <https://colab.research.google.com/github/intsystems/Stepanov-MS-Thesis/blob/master/code/main.ipynb>`_ with a GPU.

To regenerate the figures from the saved results, install the plotting dependencies and run the script from the repository root:

.. code-block:: bash

    python -m pip install numpy pandas matplotlib
    python src/plot_kl.py

The generated files are written to ``figures/``.
