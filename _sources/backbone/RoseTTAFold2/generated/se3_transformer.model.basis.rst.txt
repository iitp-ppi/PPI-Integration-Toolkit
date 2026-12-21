se3_transformer.model.basis
===========================

.. py:module:: se3_transformer.model.basis

6 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py>`__

Functions
---------

.. py:function:: get_all_clebsch_gordon(max_degree, device)

   `Source, line 47 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py#L47>`__

.. py:function:: get_basis(relative_pos, max_degree, compute_gradients, use_pad_trick, amp)

   Parameters with defaults: ``max_degree``, ``compute_gradients``, ``use_pad_trick``, ``amp``

   `Source, line 163 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py#L163>`__

.. py:function:: get_basis_script(max_degree, use_pad_trick, spherical_harmonics, clebsch_gordon, amp)

   Compute pairwise bases matrices for degrees up to max\_degree

   * ``max_degree`` — Maximum input or output degree
   * ``use_pad_trick`` — Pad some of the odd dimensions for a better use of Tensor Cores
   * ``spherical_harmonics`` — List of computed spherical harmonics
   * ``clebsch_gordon`` — List of computed CB-coefficients
   * ``amp`` — When true, return bases in FP16 precision

   `Source, line 65 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py#L65>`__

.. py:function:: get_clebsch_gordon(J, d_in, d_out, device)

   Get the (cached) Q^{d\_out,d\_in}\_J matrices from equation (8)

   `Source, line 41 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py#L41>`__

.. py:function:: get_spherical_harmonics(relative_pos, max_degree)

   `Source, line 58 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py#L58>`__

.. py:function:: update_basis_with_fused(basis, max_degree, use_pad_trick, fully_fused)

   Update the basis dict with partially and optionally fully fused bases

   `Source, line 101 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/basis.py#L101>`__
