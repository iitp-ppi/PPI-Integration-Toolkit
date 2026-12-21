se3_transformer.model.fiber
===========================

.. py:module:: se3_transformer.model.fiber

9 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py>`__

Fiber
-----

.. py:class:: Fiber(structure)

   Describes the structure of some set of features. Features are split into types (0, 1, 2, 3, ...). A feature of type k has a dimension of 2k+1. Type-0 features: invariant scalars Type-1 features: equivariant 3D vectors Type-2 features: equivariant symmetric traceless matrices ...

   Base classes: ``dict``

   `Source, line 37 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L37>`__

.. py:attribute:: Fiber.channels

   `Source, line 65 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L65>`__

.. py:method:: Fiber.combine_max(f1, f2)

   Combine two fiber by taking the maximum multiplicity for each degree in both fibers

   `Source, line 121 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L121>`__

.. py:method:: Fiber.combine_selectively(f1, f2)

   Combine two fiber by taking the sum of multiplicities for each degree in the first fiber

   `Source, line 130 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L130>`__

.. py:method:: Fiber.create(num_degrees, num_channels)

   Create a Fiber with degrees 0..num\_degrees-1, all with the same multiplicity

   `Source, line 74 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L74>`__

.. py:attribute:: Fiber.degrees

   `Source, line 61 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L61>`__

.. py:method:: Fiber.from_features(feats)

   Infer the Fiber structure from a feature dict

   `Source, line 79 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L79>`__

.. py:attribute:: Fiber.num_features

   Size of the resulting tensor if all features were concatenated together

   `Source, line 69 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L69>`__

.. py:method:: Fiber.to_attention_heads(tensors, num_heads)

   `Source, line 139 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/model/fiber.py#L139>`__
