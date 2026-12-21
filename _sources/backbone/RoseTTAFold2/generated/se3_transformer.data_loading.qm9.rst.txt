se3_transformer.data_loading.qm9
================================

.. py:module:: se3_transformer.data_loading.qm9

5 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/qm9.py>`__

CachedBasesQM9EdgeDataset
-------------------------

.. py:class:: CachedBasesQM9EdgeDataset(bases_kwargs, batch_size, num_workers, *args, **kwargs)

   Dataset extending the QM9 dataset from DGL with precomputed (cached in RAM) pairwise bases

   Base classes: ``QM9EdgeDataset``

   `Source, line 135 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/qm9.py#L135>`__

.. py:method:: CachedBasesQM9EdgeDataset.load()

   `Source, line 149 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/qm9.py#L149>`__

QM9DataModule
-------------

.. py:class:: QM9DataModule(data_dir, task, batch_size, num_workers, num_degrees, amp, precompute_bases, **kwargs)

   Datamodule wrapping https://docs.dgl.ai/en/latest/api/python/dgl.data.html#qm9edge-dataset Training set is 100k molecules. Test set is 10% of the dataset. Validation set is the rest. This includes all the molecules from QM9 except the ones that are uncharacterized.

   Base classes: ``DataModule``

   Parameters with defaults: ``task``, ``batch_size``, ``num_workers``, ``num_degrees``, ``amp``, ``precompute_bases``

   `Source, line 54 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/qm9.py#L54>`__

.. py:method:: QM9DataModule.add_argparse_args(parent_parser)

   `Source, line 120 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/qm9.py#L120>`__

.. py:method:: QM9DataModule.prepare_data()

   `Source, line 95 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/data_loading/qm9.py#L95>`__
