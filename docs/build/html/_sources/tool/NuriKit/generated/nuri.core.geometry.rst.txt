nuri.core.geometry
==================

.. py:module:: nuri.core.geometry

3 named entries · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/geometry_module.cpp>`__

Functions
---------

.. py:function:: align_points(query, template, method, reflection)

   Find a 4x4 best-fit rigid-body transformation tensor, to align query to template.

   Parameters with defaults: ``method``, ``reflection``

   * ``query`` — The query points. Must be representable as a 2D numpy array of shape (N, 3).
   * ``template`` — The template points. Must be representable as a 2D numpy array of shape (N, 3).
   * ``method`` — The alignment method to use. Defaults to "qcp". Currently supported methods are:
   * ``reflection`` — Whether to allow reflection in the alignment. Defaults to False.

   `Source, line 78 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/geometry_module.cpp#L78>`__

.. py:function:: align_rmsd(query, template, method, reflection)

   Calculate the RMSD of the best-fit rigid-body alignment of query to template.

   Parameters with defaults: ``method``, ``reflection``

   * ``query`` — The query points. Must be representable as a 2D numpy array of shape (N, 3).
   * ``template`` — The template points. Must be representable as a 2D numpy array of shape (N, 3).
   * ``method`` — The alignment method to use. Defaults to "qcp". Currently supported methods are:
   * ``reflection`` — Whether to allow reflection in the alignment. Defaults to False.

   `Source, line 130 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/geometry_module.cpp#L130>`__

.. py:function:: transform(tensor, pts)

   Transform a set of points using a 4x4 transformation tensor.

   * ``tensor`` — The transformation tensor. Must be representable as a 2D numpy array of shape (4, 4).
   * ``pts`` — The points to transform. Must be representable as a 2D numpy array of shape (N, 3).

   `Source, line 174 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/geometry_module.cpp#L174>`__
