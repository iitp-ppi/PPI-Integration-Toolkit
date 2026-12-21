network.kinematics
==================

.. py:module:: network.kinematics

15 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py>`__

Functions
---------

.. py:function:: avgQ(Qs)

   average a set of quaternions input dims: Qs - (B,N,R,4) averages across 'N' dimension

   `Source, line 20 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L20>`__

.. py:function:: c6d_to_bins(c6d, params)

   bin 2d distance and orientation maps

   Parameters with defaults: ``params``

   `Source, line 260 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L260>`__

.. py:function:: c6d_to_bins2(c6d, same_chain, negative, params)

   bin 2d distance and orientation maps

   Parameters with defaults: ``negative``, ``params``

   `Source, line 298 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L298>`__

.. py:function:: dist_to_bins(dist, params)

   bin 2d distance maps

   Parameters with defaults: ``params``

   `Source, line 284 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L284>`__

.. py:function:: dist_to_onehot(dist, params)

   Parameters with defaults: ``params``

   `Source, line 253 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L253>`__

.. py:function:: get_ang(a, b, c)

   calculate planar angles for all consecutive triples (a[i],b[i],c[i]) from Cartesian coordinates of three sets of atoms a,b,c

   `Source, line 87 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L87>`__

.. py:function:: get_dih(a, b, c, d)

   calculate dihedral angles for all consecutive quadruples (a[i],b[i],c[i],d[i]) given Cartesian coordinates of four sets of atoms a,b,c,d

   `Source, line 109 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L109>`__

.. py:function:: get_pair_dist(a, b)

   calculate pair distances between two sets of points

   `Source, line 70 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L70>`__

.. py:function:: normQ(Q)

   normalize a quaternions

   `Source, line 14 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L14>`__

.. py:function:: Qs2Rs(Qs)

   `Source, line 54 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L54>`__

.. py:function:: Rs2Qs(Rs)

   `Source, line 39 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L39>`__

.. py:function:: xyz_to_bbtor(xyz, params)

   Parameters with defaults: ``params``

   `Source, line 229 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L229>`__

.. py:function:: xyz_to_c6d(xyz, params)

   convert cartesian coordinates into 2d distance and orientation maps

   Parameters with defaults: ``params``

   `Source, line 138 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L138>`__

.. py:function:: xyz_to_chi1(xyz_t)

   convert template cartesian coordinates into chi1 angles

   `Source, line 203 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L203>`__

.. py:function:: xyz_to_t2d(xyz_t, mask, params)

   convert template cartesian coordinates into 2d distance and orientation maps

   Parameters with defaults: ``params``

   `Source, line 176 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/network/kinematics.py#L176>`__
