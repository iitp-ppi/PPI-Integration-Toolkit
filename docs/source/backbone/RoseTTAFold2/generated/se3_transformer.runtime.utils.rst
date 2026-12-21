se3_transformer.runtime.utils
=============================

.. py:module:: se3_transformer.runtime.utils

11 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py>`__

Functions
---------

.. py:function:: aggregate_residual(feats1, feats2, method)

   Add or concatenate two fiber features together. If degrees don't match, will use the ones of feats2.

   `Source, line 38 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L38>`__

.. py:function:: degree_to_dim(degree)

   `Source, line 48 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L48>`__

.. py:function:: get_local_rank()

   `Source, line 82 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L82>`__

.. py:function:: increase_l2_fetch_granularity()

   `Source, line 100 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L100>`__

.. py:function:: init_distributed()

   `Source, line 86 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L86>`__

.. py:function:: rank_zero_only(fn)

   `Source, line 119 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L119>`__

.. py:function:: seed_everything(seed)

   `Source, line 111 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L111>`__

.. py:function:: str2bool(v)

   `Source, line 56 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L56>`__

.. py:function:: to_cuda(x)

   Try to convert a Tensor, a collection of Tensors or a DGLGraph to CUDA

   `Source, line 67 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L67>`__

.. py:function:: unfuse_features(features, degrees)

   `Source, line 52 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L52>`__

.. py:function:: using_tensor_cores(amp)

   `Source, line 128 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/utils.py#L128>`__
