network.SE3_network
===================

.. py:module:: network.SE3_network

3 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/SE3_network.py>`__

SE3TransformerWrapper
---------------------

.. py:class:: SE3TransformerWrapper(num_layers, num_channels, num_degrees, n_heads, div, l0_in_features, l0_out_features, l1_in_features, l1_out_features, num_edge_features)

   SE(3) equivariant GCN with attention

   Base classes: ``nn.Module``

   Parameters with defaults: ``num_layers``, ``num_channels``, ``num_degrees``, ``n_heads``, ``div``, ``l0_in_features``, ``l0_out_features``, ``l1_in_features``, ``l1_out_features``, ``num_edge_features``

   `Source, line 12 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/SE3_network.py#L12>`__

.. py:method:: SE3TransformerWrapper.forward(G, type_0_features, type_1_features, edge_features)

   Parameters with defaults: ``type_1_features``, ``edge_features``

   `Source, line 79 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/SE3_network.py#L79>`__

.. py:method:: SE3TransformerWrapper.reset_parameter()

   `Source, line 57 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/SE3_network.py#L57>`__
