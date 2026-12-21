network.RoseTTAFoldModel
========================

.. py:module:: network.RoseTTAFoldModel

2 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/RoseTTAFoldModel.py>`__

RoseTTAFoldModule
-----------------

.. py:class:: RoseTTAFoldModule(n_extra_block, n_main_block, n_ref_block, d_msa, d_msa_full, d_pair, d_templ, n_head_msa, n_head_pair, n_head_templ, d_hidden, d_hidden_templ, p_drop, for_ab, SE3_param_full, SE3_param_topk)

   Base classes: ``nn.Module``

   Parameters with defaults: ``n_extra_block``, ``n_main_block``, ``n_ref_block``, ``d_msa``, ``d_msa_full``, ``d_pair``, ``d_templ``, ``n_head_msa``, ``n_head_pair``, ``n_head_templ``, ``d_hidden``, ``d_hidden_templ``, ``p_drop``, ``for_ab``, ``SE3_param_full``, ``SE3_param_topk``

   `Source, line 11 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/RoseTTAFoldModel.py#L11>`__

.. py:method:: RoseTTAFoldModule.forward(msa_latent, msa_full, seq, xyz, idx, t1d, t2d, xyz_t, alpha_t, mask_t, chain_idx, same_chain, msa_prev, pair_prev, state_prev, mask_recycle, epitope_info, return_raw, return_full, use_checkpoint, p2p_crop, topk_crop, nc_cycle, symmids, symmsub, symmRs, symmmeta, striping, low_vram)

   Parameters with defaults: ``msa_latent``, ``msa_full``, ``seq``, ``xyz``, ``idx``, ``t1d``, ``t2d``, ``xyz_t``, ``alpha_t``, ``mask_t``, ``chain_idx``, ``same_chain``, ``msa_prev``, ``pair_prev``, ``state_prev``, ``mask_recycle``, ``epitope_info``, ``return_raw``, ``return_full``, ``use_checkpoint``, ``p2p_crop``, ``topk_crop``, ``nc_cycle``, ``symmids``, ``symmsub``, ``symmRs``, ``symmmeta``, ``striping``, ``low_vram``

   `Source, line 57 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/RoseTTAFoldModel.py#L57>`__
