se3_transformer.model.layers.linear
===================================

.. py:module:: se3_transformer.model.layers.linear

2 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/linear.py>`__

LinearSE3
---------

.. py:class:: LinearSE3(fiber_in, fiber_out)

   Graph Linear SE(3)-equivariant layer, equivalent to a 1x1 convolution. Maps a fiber to a fiber with the same degrees (channels may be different). No interaction between degrees, but interaction between channels.

   Base classes: ``nn.Module``

   `Source, line 35 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/linear.py#L35>`__

.. py:method:: LinearSE3.forward(features, *args, **kwargs)

   `Source, line 55 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/linear.py#L55>`__
