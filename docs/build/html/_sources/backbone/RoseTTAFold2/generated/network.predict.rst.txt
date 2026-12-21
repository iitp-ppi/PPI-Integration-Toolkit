network.predict
===============

.. py:module:: network.predict

8 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py>`__

Functions
---------

.. py:function:: get_args()

   `Source, line 27 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L27>`__

.. py:function:: get_striping_parameters(low_vram)

   Parameters with defaults: ``low_vram``

   `Source, line 96 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L96>`__

.. py:function:: merge_a3m_homo(msa_orig, ins_orig, nmer, mode)

   Parameters with defaults: ``mode``

   `Source, line 147 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L147>`__

.. py:function:: pae_unbin(pred_pae)

   `Source, line 138 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L138>`__

Predictor
---------

.. py:class:: Predictor(model_weights, device)

   Parameters with defaults: ``device``

   `Source, line 204 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L204>`__

.. py:method:: Predictor.load_model(model_weights)

   `Source, line 231 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L231>`__

.. py:method:: Predictor.predict(inputs, out_prefix, symm, ffdb, n_recycles, n_models, subcrop, topk, low_vram, nseqs, nseqs_full, n_templ, msa_mask, is_training, msa_concat_mode, cyclize)

   Parameters with defaults: ``symm``, ``ffdb``, ``n_recycles``, ``n_models``, ``subcrop``, ``topk``, ``low_vram``, ``nseqs``, ``nseqs_full``, ``n_templ``, ``msa_mask``, ``is_training``, ``msa_concat_mode``, ``cyclize``

   `Source, line 251 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L251>`__

.. py:method:: Predictor.run_prediction(msa_orig, ins_orig, t1d, xyz_t, alpha_t, mask_t, xyz_prev, mask_prev, same_chain, idx_pdb, symmids, symmsub, symmRs, symmmeta, L_s, n_recycles, nseqs, nseqs_full, subcrop, topk, low_vram, cyclize, out_prefix, msa_mask)

   Parameters with defaults: ``msa_mask``

   `Source, line 439 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/predict.py#L439>`__
