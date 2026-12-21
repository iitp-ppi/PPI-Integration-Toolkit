network.train_multi_deep
========================

.. py:module:: network.train_multi_deep

15 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py>`__

Functions
---------

.. py:function:: add_weight_decay(model, l2_coeff)

   `Source, line 45 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L45>`__

.. py:function:: count_parameters(model)

   `Source, line 57 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L57>`__

EMA
---

.. py:class:: EMA(model, decay)

   Base classes: ``nn.Module``

   `Source, line 60 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L60>`__

.. py:method:: EMA.forward(*args, **kwargs)

   `Source, line 98 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L98>`__

.. py:method:: EMA.update()

   `Source, line 72 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L72>`__

Trainer
-------

.. py:class:: Trainer(model_name, n_epoch, lr, l2_coeff, port, interactive, model_param, loader_param, loss_param, batch_size, accum_step, maxcycle)

   Parameters with defaults: ``model_name``, ``n_epoch``, ``lr``, ``l2_coeff``, ``port``, ``interactive``, ``model_param``, ``loader_param``, ``loss_param``, ``batch_size``, ``accum_step``, ``maxcycle``

   `Source, line 104 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L104>`__

.. py:method:: Trainer.calc_acc(prob, dist, idx_pdb, mask_2d)

   `Source, line 334 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L334>`__

.. py:method:: Trainer.calc_loss(logit_s, label_s, logit_aa_s, label_aa_s, mask_aa_s, logit_exp, logit_pae, p_bind, pred, pred_tors, true, mask_crds, mask_BB, mask_2d, same_chain, pred_lddt, idx, unclamp, negative, pred_prev_s, w_dist, w_aa, w_str, w_all, w_exp, w_con, w_pae, w_lddt, w_blen, w_bang, w_lj, w_hb, w_bind, lj_lin, use_H, eps, clashcut)

   Parameters with defaults: ``unclamp``, ``negative``, ``pred_prev_s``, ``w_dist``, ``w_aa``, ``w_str``, ``w_all``, ``w_exp``, ``w_con``, ``w_pae``, ``w_lddt``, ``w_blen``, ``w_bang``, ``w_lj``, ``w_hb``, ``w_bind``, ``lj_lin``, ``use_H``, ``eps``, ``clashcut``

   `Source, line 150 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L150>`__

.. py:method:: Trainer.checkpoint_fn(model_name, description)

   `Source, line 387 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L387>`__

.. py:method:: Trainer.load_model(model, optimizer, scheduler, scaler, model_name, rank, suffix, resume_train)

   Parameters with defaults: ``suffix``, ``resume_train``

   `Source, line 365 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L365>`__

.. py:method:: Trainer.run_model_training(world_size)

   `Source, line 398 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L398>`__

.. py:method:: Trainer.train_cycle(ddp_model, train_loader, optimizer, scheduler, scaler, rank, gpu, world_size, epoch)

   `Source, line 752 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L752>`__

.. py:method:: Trainer.train_model(rank, world_size)

   `Source, line 414 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L414>`__

.. py:method:: Trainer.valid_pdb_cycle(ddp_model, valid_loader, rank, gpu, world_size, epoch, header)

   Parameters with defaults: ``header``

   `Source, line 883 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L883>`__

.. py:method:: Trainer.valid_ppi_cycle(ddp_model, valid_pos_loader, valid_neg_loader, rank, gpu, world_size, epoch, verbose)

   Parameters with defaults: ``verbose``

   `Source, line 966 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/train_multi_deep.py#L966>`__
