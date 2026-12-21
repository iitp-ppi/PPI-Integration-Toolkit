se3_transformer.model.layers.norm
=================================

.. py:module:: se3_transformer.model.layers.norm

4 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/norm.py>`__

Functions
---------

.. py:function:: clamped_norm(x, clamp)

   `Source, line 36 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/norm.py#L36>`__

.. py:function:: rescale(x, norm, new_norm)

   `Source, line 40 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/norm.py#L40>`__

NormSE3
-------

.. py:class:: NormSE3(fiber, nonlinearity)

   Norm-based SE(3)-equivariant nonlinearity.

   Base classes: ``nn.Module``

   Parameters with defaults: ``nonlinearity``

   `Source, line 44 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/norm.py#L44>`__

.. py:method:: NormSE3.forward(features, *args, **kwargs)

   `Source, line 70 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/norm.py#L70>`__
