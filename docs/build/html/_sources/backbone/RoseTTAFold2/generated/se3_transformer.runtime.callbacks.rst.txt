se3_transformer.runtime.callbacks
=================================

.. py:module:: se3_transformer.runtime.callbacks

26 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py>`__

BaseCallback
------------

.. py:class:: BaseCallback

   Base classes: ``ABC``

   `Source, line 36 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L36>`__

.. py:method:: BaseCallback.on_batch_start()

   `Source, line 46 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L46>`__

.. py:method:: BaseCallback.on_checkpoint_load(checkpoint)

   `Source, line 55 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L55>`__

.. py:method:: BaseCallback.on_checkpoint_save(checkpoint)

   `Source, line 58 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L58>`__

.. py:method:: BaseCallback.on_epoch_end()

   `Source, line 43 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L43>`__

.. py:method:: BaseCallback.on_fit_end()

   `Source, line 40 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L40>`__

.. py:method:: BaseCallback.on_fit_start(optimizer, args, start_epoch)

   `Source, line 37 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L37>`__

.. py:method:: BaseCallback.on_validation_end(epoch)

   Parameters with defaults: ``epoch``

   `Source, line 52 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L52>`__

.. py:method:: BaseCallback.on_validation_step(input, target, pred)

   `Source, line 49 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L49>`__

LRSchedulerCallback
-------------------

.. py:class:: LRSchedulerCallback(logger)

   Base classes: ``BaseCallback``

   Parameters with defaults: ``logger``

   `Source, line 62 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L62>`__

.. py:method:: LRSchedulerCallback.get_scheduler(optimizer, args, last_epoch)

   `Source, line 68 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L68>`__

.. py:method:: LRSchedulerCallback.on_checkpoint_load(checkpoint)

   `Source, line 76 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L76>`__

.. py:method:: LRSchedulerCallback.on_checkpoint_save(checkpoint)

   `Source, line 79 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L79>`__

.. py:method:: LRSchedulerCallback.on_epoch_end()

   `Source, line 82 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L82>`__

.. py:method:: LRSchedulerCallback.on_fit_start(optimizer, args, start_epoch)

   `Source, line 71 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L71>`__

PerformanceCallback
-------------------

.. py:class:: PerformanceCallback(logger, batch_size, warmup_epochs, mode)

   Base classes: ``BaseCallback``

   Parameters with defaults: ``warmup_epochs``, ``mode``

   `Source, line 125 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L125>`__

.. py:method:: PerformanceCallback.on_batch_start()

   `Source, line 134 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L134>`__

.. py:method:: PerformanceCallback.on_epoch_end()

   `Source, line 146 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L146>`__

.. py:method:: PerformanceCallback.on_fit_end()

   `Source, line 149 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L149>`__

.. py:method:: PerformanceCallback.process_performance_stats()

   `Source, line 154 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L154>`__

QM9LRSchedulerCallback
----------------------

.. py:class:: QM9LRSchedulerCallback(logger, epochs)

   Base classes: ``LRSchedulerCallback``

   `Source, line 115 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L115>`__

.. py:method:: QM9LRSchedulerCallback.get_scheduler(optimizer, args, last_epoch)

   `Source, line 120 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L120>`__

QM9MetricCallback
-----------------

.. py:class:: QM9MetricCallback(logger, targets_std, prefix)

   Logs the rescaled mean absolute error for QM9 regression tasks

   Base classes: ``BaseCallback``

   Parameters with defaults: ``prefix``

   `Source, line 88 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L88>`__

.. py:method:: QM9MetricCallback.on_fit_end()

   `Source, line 109 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L109>`__

.. py:method:: QM9MetricCallback.on_validation_end(epoch)

   Parameters with defaults: ``epoch``

   `Source, line 102 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L102>`__

.. py:method:: QM9MetricCallback.on_validation_step(input, target, pred)

   `Source, line 99 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/callbacks.py#L99>`__
