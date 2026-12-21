network.Track_module
====================

.. py:module:: network.Track_module

25 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py>`__

Functions
---------

.. py:function:: update_symm_Rs(Rs, Ts, Lasu, symmsub_in, symmsub, symmRs)

   `Source, line 411 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L411>`__

.. py:function:: update_symm_subs(Rs, Ts, pair, symmids, symmsub_in, symmsub, symmRs, metasymm)

   `Source, line 435 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L435>`__

IterativeSimulator
------------------

.. py:class:: IterativeSimulator(n_extra_block, n_main_block, n_ref_block, d_msa, d_msa_full, d_pair, d_hidden, n_head_msa, n_head_pair, SE3_param_full, SE3_param_topk, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``n_extra_block``, ``n_main_block``, ``n_ref_block``, ``d_msa``, ``d_msa_full``, ``d_pair``, ``d_hidden``, ``n_head_msa``, ``n_head_pair``, ``SE3_param_full``, ``SE3_param_topk``, ``p_drop``

   `Source, line 701 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L701>`__

.. py:method:: IterativeSimulator.forward(seq, msa, msa_full, pair, xyz_in, state, idx, strides, symmids, symmsub, symmRs, symmmeta, use_checkpoint, p2p_crop, topk_crop, low_vram, nc_cycle)

   Parameters with defaults: ``use_checkpoint``, ``p2p_crop``, ``topk_crop``, ``low_vram``, ``nc_cycle``

   `Source, line 753 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L753>`__

.. py:method:: IterativeSimulator.reset_parameter()

   `Source, line 747 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L747>`__

IterBlock
---------

.. py:class:: IterBlock(d_msa, d_pair, d_rbf, n_head_msa, n_head_pair, use_global_attn, d_hidden, d_hidden_msa, p_drop, SE3_param)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``d_rbf``, ``n_head_msa``, ``n_head_pair``, ``use_global_attn``, ``d_hidden``, ``d_hidden_msa``, ``p_drop``, ``SE3_param``

   `Source, line 619 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L619>`__

.. py:method:: IterBlock.forward(msa, pair, R_in, T_in, xyz, state, idx, strides, symmids, symmsub_in, symmsub, symmRs, symmmeta, use_checkpoint, topk, crop, low_vram, nc_cycle)

   Parameters with defaults: ``use_checkpoint``, ``topk``, ``crop``, ``low_vram``, ``nc_cycle``

   `Source, line 646 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L646>`__

MSA2Pair
--------

.. py:class:: MSA2Pair(d_msa, d_pair, d_hidden, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``d_hidden``, ``p_drop``

   `Source, line 297 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L297>`__

.. py:method:: MSA2Pair.forward(msa, pair, strides)

   `Source, line 319 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L319>`__

.. py:method:: MSA2Pair.reset_parameter()

   `Source, line 308 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L308>`__

MSAPairStr2MSA
--------------

.. py:class:: MSAPairStr2MSA(d_msa, d_pair, n_head, d_state, d_rbf, d_hidden, p_drop, use_global_attn)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``n_head``, ``d_state``, ``d_rbf``, ``d_hidden``, ``p_drop``, ``use_global_attn``

   `Source, line 49 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L49>`__

.. py:method:: MSAPairStr2MSA.forward(msa, pair, rbf_feat, state, strides)

   `Source, line 78 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L78>`__

.. py:method:: MSAPairStr2MSA.reset_parameter()

   `Source, line 69 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L69>`__

PairStr2Pair
------------

.. py:class:: PairStr2Pair(d_pair, n_head, d_hidden, d_hidden_state, d_rbf, d_state, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_pair``, ``n_head``, ``d_hidden``, ``d_hidden_state``, ``d_rbf``, ``d_state``, ``p_drop``

   `Source, line 132 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L132>`__

.. py:method:: PairStr2Pair.forward(pair, rbf_feat, state, strides, crop)

   Parameters with defaults: ``crop``

   `Source, line 218 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L218>`__

.. py:method:: PairStr2Pair.reset_parameter()

   `Source, line 158 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L158>`__

.. py:method:: PairStr2Pair.subblock(OP, pair, rbf_feat, crop)

   `Source, line 173 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L173>`__

SCPred
------

.. py:class:: SCPred(d_msa, d_state, d_hidden, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_state``, ``d_hidden``, ``p_drop``

   `Source, line 351 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L351>`__

.. py:method:: SCPred.forward(seq, state)

   Predict side-chain torsion angles along with backbone torsions

   `Source, line 391 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L391>`__

.. py:method:: SCPred.reset_parameter()

   `Source, line 370 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L370>`__

SeqSep
------

.. py:class:: SeqSep(d_model, minpos, maxpos)

   Base classes: ``nn.Module``

   Parameters with defaults: ``minpos``, ``maxpos``

   `Source, line 19 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L19>`__

.. py:method:: SeqSep.forward(idx, idx2, oligo, L, nc_cycle)

   Parameters with defaults: ``idx2``, ``oligo``, ``L``, ``nc_cycle``

   `Source, line 28 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L28>`__

Str2Str
-------

.. py:class:: Str2Str(d_msa, d_pair, d_state, d_rbf, SE3_param, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``d_state``, ``d_rbf``, ``SE3_param``, ``p_drop``

   `Source, line 490 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L490>`__

.. py:method:: Str2Str.forward(msa, pair, R_in, T_in, xyz, state, idx_in, strides, top_k, eps, nc_cycle)

   Parameters with defaults: ``top_k``, ``eps``, ``nc_cycle``

   `Source, line 533 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L533>`__

.. py:method:: Str2Str.reset_parameter()

   `Source, line 519 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Track_module.py#L519>`__
