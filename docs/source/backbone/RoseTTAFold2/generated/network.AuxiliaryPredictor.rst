network.AuxiliaryPredictor
==========================

.. py:module:: network.AuxiliaryPredictor

21 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py>`__

BinderNetwork
-------------

.. py:class:: BinderNetwork(n_hidden, n_bin_pae)

   Base classes: ``nn.Module``

   Parameters with defaults: ``n_hidden``, ``n_bin_pae``

   `Source, line 114 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L114>`__

.. py:method:: BinderNetwork.forward(pae, same_chain)

   `Source, line 128 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L128>`__

.. py:method:: BinderNetwork.reset_parameter()

   `Source, line 122 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L122>`__

DistanceNetwork
---------------

.. py:class:: DistanceNetwork(n_feat, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 5 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L5>`__

.. py:method:: DistanceNetwork.forward(x)

   `Source, line 21 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L21>`__

.. py:method:: DistanceNetwork.reset_parameter()

   `Source, line 14 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L14>`__

EpitopeNetwork
--------------

.. py:class:: EpitopeNetwork(d_msa, d_state, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 137 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L137>`__

.. py:method:: EpitopeNetwork.forward(seq, state)

   `Source, line 150 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L150>`__

.. py:method:: EpitopeNetwork.reset_parameter()

   `Source, line 146 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L146>`__

ExpResolvedNetwork
------------------

.. py:class:: ExpResolvedNetwork(d_msa, d_state, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 78 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L78>`__

.. py:method:: ExpResolvedNetwork.forward(seq, state)

   `Source, line 91 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L91>`__

.. py:method:: ExpResolvedNetwork.reset_parameter()

   `Source, line 87 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L87>`__

LDDTNetwork
-----------

.. py:class:: LDDTNetwork(n_feat, d_hidden, n_bin_lddt)

   Base classes: ``nn.Module``

   Parameters with defaults: ``d_hidden``, ``n_bin_lddt``

   `Source, line 54 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L54>`__

.. py:method:: LDDTNetwork.forward(x)

   `Source, line 72 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L72>`__

.. py:method:: LDDTNetwork.reset_parameter()

   `Source, line 64 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L64>`__

MaskedTokenNetwork
------------------

.. py:class:: MaskedTokenNetwork(n_feat, p_drop)

   Base classes: ``nn.Module``

   Parameters with defaults: ``p_drop``

   `Source, line 37 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L37>`__

.. py:method:: MaskedTokenNetwork.forward(x)

   `Source, line 48 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L48>`__

.. py:method:: MaskedTokenNetwork.reset_parameter()

   `Source, line 44 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L44>`__

PAENetwork
----------

.. py:class:: PAENetwork(n_feat, n_bin_pae)

   Base classes: ``nn.Module``

   Parameters with defaults: ``n_bin_pae``

   `Source, line 100 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L100>`__

.. py:method:: PAENetwork.forward(x)

   `Source, line 109 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L109>`__

.. py:method:: PAENetwork.reset_parameter()

   `Source, line 105 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/AuxiliaryPredictor.py#L105>`__
