network.util_module
===================

.. py:module:: network.util_module

21 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py>`__

Functions
---------

.. py:function:: create_custom_forward(module, **kwargs)

   `Source, line 57 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L57>`__

.. py:function:: get_clones(module, N)

   `Source, line 62 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L62>`__

.. py:function:: get_seqsep(idx, nc_cycle)

   Parameters with defaults: ``nc_cycle``

   `Source, line 93 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L93>`__

.. py:function:: get_topk(D, sep, top_k, kmin)

   Parameters with defaults: ``top_k``, ``kmin``

   `Source, line 113 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L113>`__

.. py:function:: init_lecun_normal(module, scale)

   Parameters with defaults: ``scale``

   `Source, line 10 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L10>`__

.. py:function:: init_lecun_normal_param(weight, scale)

   Parameters with defaults: ``scale``

   `Source, line 33 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L33>`__

.. py:function:: make_full_graph(xyz, pair, idx, top_k, kmin)

   Parameters with defaults: ``top_k``, ``kmin``

   `Source, line 189 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L189>`__

.. py:function:: make_graph_w_2nodes(xyz, pair, idx, top_k_BB, top_k_SC, kmin, eps)

   Parameters with defaults: ``top_k_BB``, ``top_k_SC``, ``kmin``, ``eps``

   `Source, line 129 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L129>`__

.. py:function:: make_rot_axis(angs, u, eps)

   Parameters with defaults: ``eps``

   `Source, line 298 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L298>`__

.. py:function:: make_rotX(angs, eps)

   Parameters with defaults: ``eps``

   `Source, line 272 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L272>`__

.. py:function:: make_rotZ(angs, eps)

   Parameters with defaults: ``eps``

   `Source, line 285 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L285>`__

.. py:function:: make_topk_graph(xyz, pair, idx, top_k, kmin, eps)

   Parameters with defaults: ``top_k``, ``kmin``, ``eps``

   `Source, line 221 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L221>`__

.. py:function:: rbf(D, D_min, D_count, D_sigma)

   Parameters with defaults: ``D_min``, ``D_count``, ``D_sigma``

   `Source, line 84 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L84>`__

ComputeAllAtomCoords
--------------------

.. py:class:: ComputeAllAtomCoords

   Base classes: ``nn.Module``

   `Source, line 321 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L321>`__

.. py:method:: ComputeAllAtomCoords.forward(seq, xyz, alphas, non_ideal, use_H)

   Parameters with defaults: ``non_ideal``, ``use_H``

   `Source, line 329 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L329>`__

Dropout
-------

.. py:class:: Dropout(broadcast_dim, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``broadcast_dim``, ``p_drop``

   `Source, line 65 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L65>`__

.. py:method:: Dropout.forward(x)

   `Source, line 73 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L73>`__

XYZConverter
------------

.. py:class:: XYZConverter

   Base classes: ``nn.Module``

   `Source, line 413 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L413>`__

.. py:method:: XYZConverter.compute_all_atom(seq, xyz, alphas, non_ideal, use_H)

   Parameters with defaults: ``non_ideal``, ``use_H``

   `Source, line 425 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L425>`__

.. py:method:: XYZConverter.get_tor_mask(seq, mask_in)

   Parameters with defaults: ``mask_in``

   `Source, line 509 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L509>`__

.. py:method:: XYZConverter.get_torsions(xyz_in, seq, mask_in)

   Parameters with defaults: ``mask_in``

   `Source, line 539 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/util_module.py#L539>`__
