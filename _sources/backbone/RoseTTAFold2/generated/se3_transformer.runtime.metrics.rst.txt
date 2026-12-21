se3_transformer.runtime.metrics
===============================

.. py:module:: se3_transformer.runtime.metrics

8 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py>`__

MeanAbsoluteError
-----------------

.. py:class:: MeanAbsoluteError

   Base classes: ``Metric``

   `Source, line 69 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L69>`__

.. py:method:: MeanAbsoluteError.update(preds, targets)

   `Source, line 75 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L75>`__

Metric
------

.. py:class:: Metric

   Metric class with synchronization capabilities similar to TorchMetrics

   Base classes: ``ABC``

   `Source, line 31 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L31>`__

.. py:method:: Metric.add_state(name, default)

   `Source, line 37 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L37>`__

.. py:method:: Metric.compute()

   `Source, line 54 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L54>`__

.. py:method:: Metric.reset()

   `Source, line 50 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L50>`__

.. py:method:: Metric.synchronize()

   `Source, line 42 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L42>`__

.. py:method:: Metric.update(preds, targets)

   `Source, line 65 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/metrics.py#L65>`__
