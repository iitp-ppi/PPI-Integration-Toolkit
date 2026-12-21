se3_transformer.model.layers.convolution
========================================

.. py:module:: se3_transformer.model.layers.convolution

7 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py>`__

ConvSE3
-------

.. py:class:: ConvSE3(fiber_in, fiber_out, fiber_edge, pool, use_layer_norm, self_interaction, max_degree, fuse_level, allow_fused_output, low_memory)

   SE(3)-equivariant graph convolution (Tensor Field Network convolution). This convolution can map an arbitrary input Fiber to an arbitrary output Fiber, while preserving equivariance. Features of different degrees interact together to produce output features.

   Base classes: ``nn.Module``

   Parameters with defaults: ``pool``, ``use_layer_norm``, ``self_interaction``, ``max_degree``, ``fuse_level``, ``allow_fused_output``, ``low_memory``

   `Source, line 199 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L199>`__

.. py:method:: ConvSE3.forward(node_feats, edge_feats, graph, basis)

   `Source, line 316 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L316>`__

ConvSE3FuseLevel
----------------

.. py:class:: ConvSE3FuseLevel

   Enum to select a maximum level of fusing optimizations that will be applied when certain conditions are met.

   Base classes: ``Enum``

   `Source, line 41 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L41>`__

RadialProfile
-------------

.. py:class:: RadialProfile(num_freq, channels_in, channels_out, edge_dim, mid_dim, use_layer_norm)

   Radial profile function. Outputs weights used to weigh basis matrices in order to get convolution kernels. In TFN notation: $R^{l,k}$ In SE(3)-Transformer notation: $\\phi^{l,k}$

   Base classes: ``nn.Module``

   Parameters with defaults: ``edge_dim``, ``mid_dim``, ``use_layer_norm``

   `Source, line 72 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L72>`__

.. py:method:: RadialProfile.forward(features)

   `Source, line 118 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L118>`__

VersatileConvSE3
----------------

.. py:class:: VersatileConvSE3(freq_sum, channels_in, channels_out, edge_dim, use_layer_norm, fuse_level)

   Building block for TFN convolutions. This single module can be used for fully fused convolutions, partially fused convolutions, or pairwise convolutions.

   Base classes: ``nn.Module``

   `Source, line 122 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L122>`__

.. py:method:: VersatileConvSE3.forward(features, invariant_edge_feats, basis)

   `Source, line 146 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/convolution.py#L146>`__
