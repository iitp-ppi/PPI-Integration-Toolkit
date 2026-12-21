se3_transformer.model.transformer
=================================

.. py:module:: se3_transformer.model.transformer

9 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py>`__

Functions
---------

.. py:function:: get_populated_edge_features(relative_pos, edge_features)

   Add relative positions to existing edge features

   Parameters with defaults: ``edge_features``

   `Source, line 51 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L51>`__

SE3Transformer
--------------

.. py:class:: SE3Transformer(num_layers, fiber_in, fiber_hidden, fiber_out, num_heads, channels_div, fiber_edge, return_type, pooling, final_layer, norm, use_layer_norm, tensor_cores, low_memory, populate_edge, sum_over_edge, **kwargs)

   Base classes: ``nn.Module``

   Parameters with defaults: ``fiber_edge``, ``return_type``, ``pooling``, ``final_layer``, ``norm``, ``use_layer_norm``, ``tensor_cores``, ``low_memory``, ``populate_edge``, ``sum_over_edge``

   * ``num_layers`` — Number of attention layers
   * ``fiber_in`` — Input fiber description
   * ``fiber_hidden`` — Hidden fiber description
   * ``fiber_out`` — Output fiber description
   * ``fiber_edge`` — Input edge fiber description
   * ``num_heads`` — Number of attention heads
   * ``channels_div`` — Channels division before feeding to attention layer
   * ``return_type`` — Return only features of this type
   * ``pooling`` — 'avg' or 'max' graph pooling before MLP layers
   * ``norm`` — Apply a normalization layer after each attention block
   * ``use_layer_norm`` — Apply layer normalization between MLP layers
   * ``tensor_cores`` — True if using Tensor Cores (affects the use of fully fused convs, and padded bases)
   * ``low_memory`` — If True, will use slower ops that use less memory

   `Source, line 63 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L63>`__

.. py:method:: SE3Transformer.add_argparse_args(parser)

   `Source, line 198 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L198>`__

.. py:method:: SE3Transformer.forward(graph, node_feats, edge_feats, basis)

   Parameters with defaults: ``edge_feats``, ``basis``

   `Source, line 161 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L161>`__

SE3TransformerPooled
--------------------

.. py:class:: SE3TransformerPooled(fiber_in, fiber_out, fiber_edge, num_degrees, num_channels, output_dim, **kwargs)

   Base classes: ``nn.Module``

   `Source, line 219 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L219>`__

.. py:method:: SE3TransformerPooled.add_argparse_args(parent_parser)

   `Source, line 252 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L252>`__

.. py:method:: SE3TransformerPooled.forward(graph, node_feats, edge_feats, basis)

   Parameters with defaults: ``basis``

   `Source, line 246 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L246>`__

Sequential
----------

.. py:class:: Sequential

   Sequential module with arbitrary forward args and kwargs. Used to pass graph, basis and edge features.

   Base classes: ``nn.Sequential``

   `Source, line 42 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L42>`__

.. py:method:: Sequential.forward(input, *args, **kwargs)

   `Source, line 45 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/transformer.py#L45>`__
