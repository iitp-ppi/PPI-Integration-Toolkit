se3_transformer.runtime.loggers
===============================

.. py:module:: se3_transformer.runtime.loggers

12 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py>`__

DLLogger
--------

.. py:class:: DLLogger(save_dir, filename)

   Base classes: ``Logger``

   `Source, line 85 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L85>`__

.. py:method:: DLLogger.log_hyperparams(params)

   `Source, line 94 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L94>`__

.. py:method:: DLLogger.log_metrics(metrics, step)

   Parameters with defaults: ``step``

   `Source, line 99 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L99>`__

Logger
------

.. py:class:: Logger

   Base classes: ``ABC``

   `Source, line 37 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L37>`__

.. py:method:: Logger.log_hyperparams(params)

   `Source, line 40 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L40>`__

.. py:method:: Logger.log_metrics(metrics, step)

   Parameters with defaults: ``step``

   `Source, line 45 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L45>`__

LoggerCollection
----------------

.. py:class:: LoggerCollection(loggers)

   Base classes: ``Logger``

   `Source, line 66 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L66>`__

.. py:method:: LoggerCollection.log_hyperparams(params)

   `Source, line 80 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L80>`__

.. py:method:: LoggerCollection.log_metrics(metrics, step)

   Parameters with defaults: ``step``

   `Source, line 75 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L75>`__

WandbLogger
-----------

.. py:class:: WandbLogger(name, save_dir, id, project)

   Base classes: ``Logger``

   Parameters with defaults: ``id``, ``project``

   `Source, line 106 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L106>`__

.. py:method:: WandbLogger.log_hyperparams(params)

   `Source, line 125 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L125>`__

.. py:method:: WandbLogger.log_metrics(metrics, step)

   Parameters with defaults: ``step``

   `Source, line 130 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/loggers.py#L130>`__
