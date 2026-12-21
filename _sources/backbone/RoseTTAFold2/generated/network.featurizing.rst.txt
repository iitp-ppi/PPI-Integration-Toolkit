network.featurizing
===================

.. py:module:: network.featurizing

3 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/featurizing.py>`__

Functions
---------

.. py:function:: cluster_sum(data, assignment, N_seq, N_res)

   `Source, line 28 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/featurizing.py#L28>`__

.. py:function:: MSABlockDeletion(msa, ins, nb)

   Down-sample given MSA by randomly delete blocks of sequences

   Parameters with defaults: ``nb``

   `Source, line 11 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/featurizing.py#L11>`__

.. py:function:: MSAFeaturize(msa, ins, params, p_mask, eps, L_s)

   Seed MSA features: - aatype of seed sequence (20 regular aa + 1 gap/unknown + 1 mask) - profile of clustered sequences (22) - insertion statistics (2) - N-term or C-term? (2) extra sequence features: - aatype of extra sequence (22) - insertion info (1) - N-term or C-term? (2)

   Parameters with defaults: ``params``, ``p_mask``, ``eps``, ``L_s``

   `Source, line 33 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/featurizing.py#L33>`__
