network.Attention_module
========================

.. py:module:: network.Attention_module

24 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py>`__

Attention
---------

.. py:class:: Attention(d_query, d_key, n_head, d_hidden, d_out, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 52 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L52>`__

.. py:method:: Attention.forward(query, key, value, stride)

   `Source, line 80 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L80>`__

.. py:method:: Attention.reset_parameter()

   `Source, line 70 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L70>`__

BiasedAxialAttention
--------------------

.. py:class:: BiasedAxialAttention(d_pair, d_bias, n_head, d_hidden, p_drop, is_row)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``, ``is_row``

   `Source, line 419 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L419>`__

.. py:method:: BiasedAxialAttention.forward(pair, bias, stride)

   `Source, line 459 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L459>`__

.. py:method:: BiasedAxialAttention.reset_parameter()

   `Source, line 442 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L442>`__

FeedForwardLayer
----------------

.. py:class:: FeedForwardLayer(d_model, r_ff, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 9 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L9>`__

.. py:method:: FeedForwardLayer.forward(src, stride)

   Parameters with defaults: ``stride``

   `Source, line 28 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L28>`__

.. py:method:: FeedForwardLayer.reset_parameter()

   `Source, line 19 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L19>`__

MSAColAttention
---------------

.. py:class:: MSAColAttention(d_msa, n_head, d_hidden)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``n_head``, ``d_hidden``

   `Source, line 284 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L284>`__

.. py:method:: MSAColAttention.forward(msa, stride)

   `Source, line 316 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L316>`__

.. py:method:: MSAColAttention.reset_parameter()

   `Source, line 302 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L302>`__

MSAColGlobalAttention
---------------------

.. py:class:: MSAColGlobalAttention(d_msa, n_head, d_hidden)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``n_head``, ``d_hidden``

   `Source, line 364 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L364>`__

.. py:method:: MSAColGlobalAttention.forward(msa, stride)

   `Source, line 395 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L395>`__

.. py:method:: MSAColGlobalAttention.reset_parameter()

   `Source, line 381 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L381>`__

MSARowAttentionWithBias
-----------------------

.. py:class:: MSARowAttentionWithBias(d_msa, d_pair, n_head, d_hidden)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_msa``, ``d_pair``, ``n_head``, ``d_hidden``

   `Source, line 168 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L168>`__

.. py:method:: MSARowAttentionWithBias.forward(msa, pair, stride_n, stride_l)

   `Source, line 206 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L206>`__

.. py:method:: MSARowAttentionWithBias.reset_parameter()

   `Source, line 189 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L189>`__

SequenceWeight
--------------

.. py:class:: SequenceWeight(d_msa, n_head, d_hidden, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 124 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L124>`__

.. py:method:: SequenceWeight.forward(msa, MSANorm, stride)

   Parameters with defaults: ``stride``

   `Source, line 142 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L142>`__

.. py:method:: SequenceWeight.reset_parameter()

   `Source, line 137 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L137>`__

TriangleMultiplication
----------------------

.. py:class:: TriangleMultiplication(d_pair, d_hidden, outgoing)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_hidden``, ``outgoing``

   `Source, line 531 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L531>`__

.. py:method:: TriangleMultiplication.forward(pair, stride)

   `Source, line 574 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L574>`__

.. py:method:: TriangleMultiplication.reset_parameter()

   `Source, line 551 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/Attention_module.py#L551>`__
