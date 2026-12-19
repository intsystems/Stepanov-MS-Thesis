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
===============================

1. Степанов И. Д. Байесовское обновление и контрфактический выбор экспертов в языковой модели MoE. Рукопись статьи (`PDF <paper/moe_article.pdf>`_, `TeX <paper/main.tex>`_).

Presentations at conferences on the topic of research
================================================

Conference presentations have not been documented. Research presentations:

1. Научно-исследовательская работа (`PDF <slides/nir_report_updated.pdf>`_, `TeX <slides/nir_report_updated.tex>`_).
2. Group-Aware Router (`PDF <slides/group_aware_router/group_aware_router_presentation.pdf>`_, `TeX <slides/group_aware_router/group_aware_router_presentation.tex>`_).

Software modules developed as part of the study
======================================================

1. Main experimental notebook (`GitHub <code/TinyMoE_Colab.ipynb>`_, `Colab <https://colab.research.google.com/github/intsystems/Stepanov-MS-Thesis/blob/master/code/TinyMoE_Colab.ipynb>`_).
2. Early pilot experiment (`notebook <code/early_pilot/tiny_moe_experiment_1.ipynb>`_).
3. Plotting scripts (`src <src/>`_) and experimental figures (`figures <figures/>`_).
4. Experimental results, router weights, training history and evaluation tables (`results <results/>`_).
5. Research proposal and theoretical notes (`doc <doc/>`_).
