network.scheduler
=================

.. py:module:: network.scheduler

6 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py>`__

Functions
---------

.. py:function:: get_linear_schedule_with_warmup(optimizer, num_warmup_steps, num_training_steps, min_ratio, last_epoch)

   Create a schedule with a learning rate that decreases linearly from the initial lr set in the optimizer to 0, after a warmup period during which it increases linearly from 0 to the initial lr set in the optimizer.

   Parameters with defaults: ``min_ratio``, ``last_epoch``

   `Source, line 126 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py#L126>`__

.. py:function:: get_stepwise_decay_schedule_with_warmup(optimizer, num_warmup_steps, num_steps_decay, decay_rate, last_epoch)

   Create a schedule with a learning rate that decreases linearly from the initial lr set in the optimizer to 0, after a warmup period during which it increases linearly from 0 to the initial lr set in the optimizer.

   Parameters with defaults: ``last_epoch``

   `Source, line 154 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py#L154>`__

CosineAnnealingWarmupRestarts
-----------------------------

.. py:class:: CosineAnnealingWarmupRestarts(optimizer, first_cycle_steps, cycle_mult, max_lr, min_lr, warmup_steps, gamma, last_epoch)

   Base classes: ``_LRScheduler``

   Parameters with defaults: ``cycle_mult``, ``max_lr``, ``min_lr``, ``warmup_steps``, ``gamma``, ``last_epoch``

   `Source, line 40 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py#L40>`__

.. py:method:: CosineAnnealingWarmupRestarts.get_lr()

   `Source, line 87 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py#L87>`__

.. py:method:: CosineAnnealingWarmupRestarts.init_lr()

   `Source, line 81 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py#L81>`__

.. py:method:: CosineAnnealingWarmupRestarts.step(epoch)

   Parameters with defaults: ``epoch``

   `Source, line 98 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/scheduler.py#L98>`__
