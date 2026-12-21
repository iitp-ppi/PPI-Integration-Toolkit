network.Embeddings
==================

.. py:module:: network.Embeddings

17 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py>`__

Extra_emb
---------

.. py:class:: Extra_emb(d_msa, d_init, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_init``, ``p_drop``

   `Source, line 115 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L115>`__

.. py:method:: Extra_emb.forward(msa, seq, idx, oligo)

   Parameters with defaults: ``oligo``

   `Source, line 131 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L131>`__

.. py:method:: Extra_emb.reset_parameter()

   `Source, line 127 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L127>`__

MSA_emb
-------

.. py:class:: MSA_emb(d_msa, d_pair, d_state, d_init, minpos, maxpos, p_drop, for_ab)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``d_state``, ``d_init``, ``minpos``, ``maxpos``, ``p_drop``, ``for_ab``

   `Source, line 51 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L51>`__

.. py:method:: MSA_emb.forward(msa, seq, idx, chain_idx, epi_info)

   Parameters with defaults: ``chain_idx``, ``epi_info``

   `Source, line 83 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L83>`__

.. py:method:: MSA_emb.reset_parameter()

   `Source, line 74 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L74>`__

PositionalEncoding2D
--------------------

.. py:class:: PositionalEncoding2D(d_model, minpos, maxpos, minchain, maxchain, for_ab)

   Base classes: ``nn.Module``

   Parameters with defaults: ``minpos``, ``maxpos``, ``minchain``, ``maxchain``, ``for_ab``

   `Source, line 14 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L14>`__

.. py:method:: PositionalEncoding2D.forward(idx, chain_idx)

   Parameters with defaults: ``chain_idx``

   `Source, line 31 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L31>`__

Recycling
---------

.. py:class:: Recycling(d_msa, d_pair, d_state, d_rbf)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``d_state``, ``d_rbf``

   `Source, line 345 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L345>`__

.. py:method:: Recycling.forward(seq, msa, pair, state, xyz, stride, mask_recycle)

   Parameters with defaults: ``mask_recycle``

   `Source, line 365 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L365>`__

.. py:method:: Recycling.reset_parameter()

   `Source, line 359 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L359>`__

Templ_emb
---------

.. py:class:: Templ_emb(d_t1d, d_t2d, d_tor, d_pair, d_state, n_block, d_templ, n_head, d_hidden, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_t1d``, ``d_t2d``, ``d_tor``, ``d_pair``, ``d_state``, ``n_block``, ``d_templ``, ``n_head``, ``d_hidden``, ``p_drop``

   `Source, line 195 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L195>`__

.. py:method:: Templ_emb.forward(t1d, t2d, alpha_t, xyz_t, mask_t, pair, state, strides, use_checkpoint, p2p_crop, symmids)

   Parameters with defaults: ``use_checkpoint``, ``p2p_crop``, ``symmids``

   `Source, line 280 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L280>`__

.. py:method:: Templ_emb.reset_parameter()

   `Source, line 226 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L226>`__

TemplatePairStack
-----------------

.. py:class:: TemplatePairStack(n_block, d_templ, n_head, d_hidden, d_t1d, d_state, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``n_block``, ``d_templ``, ``n_head``, ``d_hidden``, ``d_t1d``, ``d_state``, ``p_drop``

   `Source, line 148 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L148>`__

.. py:method:: TemplatePairStack.forward(templ, rbf_feat, t1d, strides, use_checkpoint, p2p_crop)

   Parameters with defaults: ``use_checkpoint``, ``p2p_crop``

   `Source, line 166 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L166>`__

.. py:method:: TemplatePairStack.reset_parameter()

   `Source, line 162 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Embeddings.py#L162>`__
