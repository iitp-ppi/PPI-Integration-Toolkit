se3_transformer.data_loading.data_module
========================================

.. py:module:: se3_transformer.data_loading.data_module

5 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/data_module.py>`__

DataModule
----------

.. py:class:: DataModule(**dataloader_kwargs)

   Abstract DataModule. Children must define self.ds\_{train \| val \| test}.

   Base classes: ``ABC``

   `Source, line 37 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/data_module.py#L37>`__

.. py:method:: DataModule.prepare_data()

   Method called only once per node. Put here any downloading or preprocessing

   `Source, line 53 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/data_module.py#L53>`__

.. py:method:: DataModule.test_dataloader()

   `Source, line 63 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/data_module.py#L63>`__

.. py:method:: DataModule.train_dataloader()

   `Source, line 57 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/data_module.py#L57>`__

.. py:method:: DataModule.val_dataloader()

   `Source, line 60 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/data_module.py#L60>`__
