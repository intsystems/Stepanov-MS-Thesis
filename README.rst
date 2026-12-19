|test| |codecov| |docs|

.. |test| image:: https://github.com/intsystems/Stepanov-MS-Thesis/workflows/test/badge.svg
    :target: https://github.com/intsystems/Stepanov-MS-Thesis/actions/workflows/test.yml
    :alt: Test status

.. |codecov| image:: https://img.shields.io/codecov/c/github/intsystems/Stepanov-MS-Thesis/master
    :target: https://app.codecov.io/gh/intsystems/Stepanov-MS-Thesis
    :alt: Test coverage

.. |docs| image:: https://github.com/intsystems/Stepanov-MS-Thesis/workflows/docs/badge.svg
    :target: https://intsystems.github.io/Stepanov-MS-Thesis/
    :alt: Docs status


.. class:: center

    :Название исследуемой задачи: Байесовское обновление и контрфактический выбор экспертов в языковой модели MoE
    :Тип научной работы: НИР
    :Автор: Степанов Илья Дмитриевич
    :Научный руководитель: к. ф.-м. н., Грабовой Андрей Валерьевич
    :Научный консультант(при наличии): —

Abstract
========

We investigate Bayesian routing over groups of experts in frozen mixture-of-experts language models. We establish the relationship between posterior routing probabilities and counterfactual losses of expert combinations, and show that maximizing the ELBO is equivalent to minimizing the KL divergence to the exact posterior distribution. Experiments on TinyStories demonstrate a 20.56% reduction in negative log-likelihood under oracle selection and a 10.75% reduction in KL divergence after router training.

Research publications
=====================

1. Степанов И. Д. Байесовское обновление и контрфактический выбор экспертов в языковой модели MoE. Рукопись статьи (`PDF <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/paper/main.pdf>`__, `TeX <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/paper/main.tex>`__).

Presentations at conferences on the topic of research
=====================================================

Conference presentations have not been documented. Research presentations:

1. Научно-исследовательская работа (`PDF <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/slides/main.pdf>`__, `TeX <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/slides/main.tex>`__).
2. Group-Aware Router (`PDF <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/slides/group_aware_router/group_aware_router_presentation.pdf>`__, `TeX <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/slides/group_aware_router/group_aware_router_presentation.tex>`__).

Software modules developed as part of the study
===============================================

1. Main experimental notebook (`GitHub <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/code/main.ipynb>`__, `Colab <https://colab.research.google.com/github/intsystems/Stepanov-MS-Thesis/blob/master/code/main.ipynb>`__).
2. Early pilot experiment (`notebook <https://github.com/intsystems/Stepanov-MS-Thesis/blob/master/code/early_pilot/tiny_moe_experiment_1.ipynb>`__).
3. Plotting scripts (`src <https://github.com/intsystems/Stepanov-MS-Thesis/tree/master/src/>`__) and experimental figures (`figures <https://github.com/intsystems/Stepanov-MS-Thesis/tree/master/figures/>`__).
4. Experimental results, router weights, training history and evaluation tables (`results <https://github.com/intsystems/Stepanov-MS-Thesis/tree/master/results/>`__).
5. Research proposal and theoretical notes (`doc <https://github.com/intsystems/Stepanov-MS-Thesis/tree/master/doc/>`__).
