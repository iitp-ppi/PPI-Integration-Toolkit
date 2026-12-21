se3_transformer.model.layers.pooling
====================================

.. py:module:: se3_transformer.model.layers.pooling

2 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/pooling.py>`__

GPooling
--------

.. py:class:: GPooling(feat_type, pool)

   Graph max/average pooling on a given feature type. The average can be taken for any feature type, and equivariance will be maintained. The maximum can only be taken for invariant features (type 0). If you want max-pooling for type \> 0 features, look into Vector Neurons.

   Base classes: ``nn.Module``

   Parameters with defaults: ``feat_type``, ``pool``

   `Source, line 32 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/pooling.py#L32>`__

.. py:method:: GPooling.forward(features, graph, **kwargs)

   `Source, line 51 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/pooling.py#L51>`__
