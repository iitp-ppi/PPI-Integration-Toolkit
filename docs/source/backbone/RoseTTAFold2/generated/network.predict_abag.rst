network.predict_abag
====================

.. py:module:: network.predict_abag

8 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py>`__

Functions
---------

.. py:function:: get_args()

   `Source, line 27 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L27>`__

.. py:function:: get_striping_parameters(low_vram)

   Parameters with defaults: ``low_vram``

   `Source, line 91 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L91>`__

.. py:function:: merge_a3m_homo(msa_orig, ins_orig, nmer, mode)

   Parameters with defaults: ``mode``

   `Source, line 142 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L142>`__

.. py:function:: pae_unbin(pred_pae)

   `Source, line 133 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L133>`__

Predictor
---------

.. py:class:: Predictor(model_weights, device)

   Parameters with defaults: ``device``

   `Source, line 199 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L199>`__

.. py:method:: Predictor.load_model(model_weights)

   `Source, line 231 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L231>`__

.. py:method:: Predictor.predict_abag(msa, ab_pdb, ag_pdb, epi_s, out_prefix, n_recycles, n_models, subcrop, topk, low_vram, nseqs, nseqs_full, n_templ, msa_mask, is_training, msa_concat_mode, cyclize)

   Parameters with defaults: ``n_recycles``, ``n_models``, ``subcrop``, ``topk``, ``low_vram``, ``nseqs``, ``nseqs_full``, ``n_templ``, ``msa_mask``, ``is_training``, ``msa_concat_mode``, ``cyclize``

   `Source, line 251 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L251>`__

.. py:method:: Predictor.run_prediction_abag(msa_orig, ins_orig, t1d, xyz_t, alpha_t, mask_t, xyz_prev, mask_prev, same_chain, idx_pdb, chain_idx, epi_info, symmids, symmsub, symmRs, symmmeta, L_s, n_recycles, nseqs, nseqs_full, subcrop, topk, low_vram, cyclize, out_prefix, msa_mask)

   Parameters with defaults: ``msa_mask``

   `Source, line 394 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict_abag.py#L394>`__
