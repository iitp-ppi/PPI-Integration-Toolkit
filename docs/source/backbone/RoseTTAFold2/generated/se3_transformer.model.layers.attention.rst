se3_transformer.model.layers.attention
======================================

.. py:module:: se3_transformer.model.layers.attention

4 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/attention.py>`__

AttentionBlockSE3
-----------------

.. py:class:: AttentionBlockSE3(fiber_in, fiber_out, fiber_edge, num_heads, channels_div, use_layer_norm, max_degree, fuse_level, low_memory, **kwargs)

   Multi-headed sparse graph self-attention block with skip connection, linear projection (SE(3)-equivariant)

   Base classes: ``nn.Module``

   Parameters with defaults: ``fiber_edge``, ``num_heads``, ``channels_div``, ``use_layer_norm``, ``max_degree``, ``fuse_level``, ``low_memory``

   `Source, line 106 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/attention.py#L106>`__

.. py:method:: AttentionBlockSE3.forward(node_features, edge_features, graph, basis)

   `Source, line 149 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/attention.py#L149>`__

AttentionSE3
------------

.. py:class:: AttentionSE3(num_heads, key_fiber, value_fiber)

   Multi-headed sparse graph self-attention (SE(3)-equivariant)

   Base classes: ``nn.Module``

   `Source, line 40 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/attention.py#L40>`__

.. py:method:: AttentionSE3.forward(value, key, query, graph)

   `Source, line 59 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/layers/attention.py#L59>`__
