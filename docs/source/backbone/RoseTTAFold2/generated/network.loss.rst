network.loss
============

.. py:module:: network.loss

18 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py>`__

Functions
---------

.. py:function:: angle(a, b, c, eps)

   Calculate cos/sin angle between ab and cb a,b,c have shape of (B, L, 3)

   Parameters with defaults: ``eps``

   `Source, line 271 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L271>`__

.. py:function:: calc_allatom_lddt(P, Q, atm_mask, idx, same_chain, negative, eps)

   Parameters with defaults: ``negative``, ``eps``

   `Source, line 642 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L642>`__

.. py:function:: calc_allatom_lddt_w_loss(P, Q, atm_mask, pred_lddt, idx, same_chain, negative, eps)

   Parameters with defaults: ``negative``, ``eps``

   `Source, line 596 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L596>`__

.. py:function:: calc_BB_bond_geom(pred, idx, eps, ideal_NC, ideal_CACN, ideal_CNCA, sig_len, sig_ang)

   Calculate backbone bond geometry (bond length and angle) and put loss on them

   Parameters with defaults: ``eps``, ``ideal_NC``, ``ideal_CACN``, ``ideal_CNCA``, ``sig_len``, ``sig_ang``

   `Source, line 326 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L326>`__

.. py:function:: calc_c6d_loss(logit_s, label_s, mask_2d, eps)

   Parameters with defaults: ``eps``

   `Source, line 44 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L44>`__

.. py:function:: calc_hb(seq, xs, aamask, hbtypes, hbbaseatoms, hbpolys, hb_sp2_range_span, hb_sp2_BAH180_rise, hb_sp2_outer_width, hb_sp3_softmax_fade, threshold_distance, eps, normalize)

   Parameters with defaults: ``hb_sp2_range_span``, ``hb_sp2_BAH180_rise``, ``hb_sp2_outer_width``, ``hb_sp3_softmax_fade``, ``threshold_distance``, ``eps``, ``normalize``

   `Source, line 466 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L466>`__

.. py:function:: calc_lddt(pred_ca, true_ca, mask_crds, mask_2d, same_chain, negative, eps)

   Parameters with defaults: ``negative``, ``eps``

   `Source, line 569 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L569>`__

.. py:function:: calc_lj(seq, xs, aamask, same_chain, ljparams, ljcorr, num_bonds, use_H, negative, lj_lin, lj_hb_dis, lj_OHdon_dis, lj_hbond_hdis, lj_maxrad, eps, normalize, reswise, atom_mask)

   Parameters with defaults: ``use_H``, ``negative``, ``lj_lin``, ``lj_hb_dis``, ``lj_OHdon_dis``, ``lj_hbond_hdis``, ``lj_maxrad``, ``eps``, ``normalize``, ``reswise``, ``atom_mask``

   `Source, line 365 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L365>`__

.. py:function:: calc_rmsd(pred, true, mask)

   `Source, line 16 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L16>`__

.. py:function:: calc_str_loss(pred, true, logit_pae, mask_2d, same_chain, negative, d_clamp, d_clamp_inter, A, gamma, eps)

   Calculate Backbone FAPE loss

   Parameters with defaults: ``negative``, ``d_clamp``, ``d_clamp_inter``, ``A``, ``gamma``, ``eps``

   `Source, line 62 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L62>`__

.. py:function:: compute_FAPE(Rs, Ts, xs, Rsnat, Tsnat, xsnat, Z, dclamp, eps)

   Parameters with defaults: ``Z``, ``dclamp``, ``eps``

   `Source, line 262 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L262>`__

.. py:function:: get_t(N, Ca, C, non_ideal, eps)

   Parameters with defaults: ``non_ideal``, ``eps``

   `Source, line 54 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L54>`__

.. py:function:: length(a, b)

   `Source, line 297 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L297>`__

.. py:function:: resolve_equiv_natives(xs, natstack, maskstack)

   `Source, line 132 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L132>`__

.. py:function:: resolve_symmetry(xs, Rsnat_all, xsnat, Rsnat_all_alt, xsnat_alt, atm_mask)

   `Source, line 113 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L113>`__

.. py:function:: resolve_symmetry_predictions(pred, true, mask, Lasu)

   `Source, line 194 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L194>`__

.. py:function:: torsion(a, b, c, d, eps)

   Parameters with defaults: ``eps``

   `Source, line 300 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L300>`__

.. py:function:: torsionAngleLoss(alpha, alphanat, alphanat_alt, tors_mask, tors_planar, eps)

   Parameters with defaults: ``eps``

   `Source, line 246 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/loss.py#L246>`__
