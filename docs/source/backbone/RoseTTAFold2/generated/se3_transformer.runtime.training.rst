se3_transformer.runtime.training
================================

.. py:module:: se3_transformer.runtime.training

5 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/training.py>`__

Functions
---------

.. py:function:: load_state(model, optimizer, path, callbacks)

   Loads model, optimizer and epoch states from path

   `Source, line 68 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/training.py#L68>`__

.. py:function:: print_parameters_count(model)

   `Source, line 185 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/training.py#L185>`__

.. py:function:: save_state(model, optimizer, epoch, path, callbacks)

   Saves model, optimizer and epoch states to path (only once per node)

   `Source, line 52 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/training.py#L52>`__

.. py:function:: train(model, loss_fn, train_dataloader, val_dataloader, callbacks, logger, args)

   `Source, line 113 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/training.py#L113>`__

.. py:function:: train_epoch(model, train_dataloader, loss_fn, epoch_idx, grad_scaler, optimizer, local_rank, callbacks, args)

   `Source, line 84 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/training.py#L84>`__
