network.data_loader
===================

.. py:module:: network.data_loader

23 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py>`__

Functions
---------

.. py:function:: cluster_sum(data, assignment, N_seq, N_res)

   `Source, line 66 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L66>`__

.. py:function:: featurize_homo(msa_orig, ins_orig, tplt, pdbA, pdbid, interfaces, params, pick_top, random_noise)

   Parameters with defaults: ``pick_top``, ``random_noise``

   `Source, line 626 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L626>`__

.. py:function:: featurize_single_chain(msa, ins, tplt, pdb, params, unclamp, pick_top, random_noise)

   Parameters with defaults: ``unclamp``, ``pick_top``, ``random_noise``

   `Source, line 583 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L583>`__

.. py:function:: get_complex_crop(len_s, mask, device, params)

   `Source, line 461 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L461>`__

.. py:function:: get_crop(l, mask, device, crop_size, unclamp)

   Parameters with defaults: ``unclamp``

   `Source, line 440 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L440>`__

.. py:function:: get_msa(a3mfilename, item, max_seq)

   Parameters with defaults: ``max_seq``

   `Source, line 773 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L773>`__

.. py:function:: get_pdb(pdbfilename, plddtfilename, item, lddtcut, sccut)

   `Source, line 760 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L760>`__

.. py:function:: get_spatial_crop(xyz, mask, sel, len_s, params, label, cutoff, eps)

   Parameters with defaults: ``cutoff``, ``eps``

   `Source, line 489 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L489>`__

.. py:function:: get_train_valid_set(params, OFFSET)

   Parameters with defaults: ``OFFSET``

   `Source, line 270 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L270>`__

.. py:function:: loader_complex(item, L_s, taxID, assem, params, negative, pick_top, random_noise)

   Parameters with defaults: ``negative``, ``pick_top``, ``random_noise``

   `Source, line 857 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L857>`__

.. py:function:: loader_fb(item, params, unclamp, random_noise)

   Parameters with defaults: ``unclamp``, ``random_noise``

   `Source, line 801 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L801>`__

.. py:function:: loader_pdb(item, params, homo, unclamp, pick_top, p_homo_cut)

   Parameters with defaults: ``unclamp``, ``pick_top``, ``p_homo_cut``

   `Source, line 778 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L778>`__

.. py:function:: merge_a3m_hetero(a3mA, a3mB, L_s, orig)

   Parameters with defaults: ``orig``

   `Source, line 511 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L511>`__

.. py:function:: merge_a3m_homo(msa_orig, ins_orig, nmer)

   `Source, line 563 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L563>`__

.. py:function:: MSABlockDeletion(msa, ins, nb)

   Down-sample given MSA by randomly delete blocks of sequences

   Parameters with defaults: ``nb``

   `Source, line 49 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L49>`__

.. py:function:: MSAFeaturize(msa, ins, params, p_mask, eps, L_s)

   Seed MSA features: - aatype of seed sequence (20 regular aa + 1 gap/unknown + 1 mask) - profile of clustered sequences (22) - insertion statistics (2) - N-term or C-term? (2) extra sequence features: - aatype of extra sequence (22) - insertion info (1) - N-term or C-term? (2)

   Parameters with defaults: ``p_mask``, ``eps``, ``L_s``

   `Source, line 75 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L75>`__

.. py:function:: set_data_loader_params(args)

   `Source, line 16 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L16>`__

.. py:function:: TemplFeaturize(tplt, qlen, params, offset, npick, npick_global, pick_top, random_noise)

   Parameters with defaults: ``offset``, ``npick``, ``npick_global``, ``pick_top``, ``random_noise``

   `Source, line 212 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L212>`__

Dataset
-------

.. py:class:: Dataset(IDs, loader, item_dict, params, homo, unclamp_cut, pick_top, p_homo_cut)

   Base classes: ``data.Dataset``

   Parameters with defaults: ``unclamp_cut``, ``pick_top``, ``p_homo_cut``

   `Source, line 970 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L970>`__

DatasetComplex
--------------

.. py:class:: DatasetComplex(IDs, loader, item_dict, params, pick_top, negative)

   Base classes: ``data.Dataset``

   Parameters with defaults: ``pick_top``, ``negative``

   `Source, line 999 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L999>`__

DistilledDataset
----------------

.. py:class:: DistilledDataset(pdb_IDs, pdb_loader, pdb_dict, compl_IDs, compl_loader, compl_dict, neg_IDs, neg_loader, neg_dict, fb_IDs, fb_loader, fb_dict, homo, params, p_homo_cut)

   Base classes: ``data.Dataset``

   Parameters with defaults: ``p_homo_cut``

   `Source, line 1023 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L1023>`__

DistributedWeightedSampler
--------------------------

.. py:class:: DistributedWeightedSampler(dataset, pdb_weights, compl_weights, neg_weights, fb_weights, num_example_per_epoch, fraction_fb, fraction_compl, num_replicas, rank, replacement)

   Base classes: ``data.Sampler``

   Parameters with defaults: ``num_example_per_epoch``, ``fraction_fb``, ``fraction_compl``, ``num_replicas``, ``rank``, ``replacement``

   `Source, line 1094 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L1094>`__

.. py:method:: DistributedWeightedSampler.set_epoch(epoch)

   `Source, line 1164 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/data_loader.py#L1164>`__
