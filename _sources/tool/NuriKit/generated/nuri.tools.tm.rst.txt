nuri.tools.tm
=============

.. py:module:: nuri.tools.tm

7 named entries · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp>`__

Functions
---------

.. py:function:: tm_align(query, templ, l_norm, query_ss, templ_ss, d0, gapless, sec_str, local_sup, local_with_ss, fragment_gapless)

   Run TM-align algorithm with the given structures and parameters.

   Parameters with defaults: ``l_norm``, ``query_ss``, ``templ_ss``, ``d0``, ``gapless``, ``sec_str``, ``local_sup``, ``local_with_ss``, ``fragment_gapless``

   * ``query`` — The query structure, in which each residue is represented by a single atom (usually CA). Must be representable as a 2D numpy array of shape (N, 3), where N is the number of residues.
   * ``templ`` — The template structure, in which each residue is represented by a single atom (usually CA). Must be representable as a 2D numpy array of shape (M, 3), where M is the number of residues.
   * ``l_norm`` — Length normalization factor. If not specified, the length of the template structure is used.
   * ``query_ss`` — The secondary structure of the query structure. When provided, must be an ASCII string of length N.
   * ``templ_ss`` — The secondary structure of the template structure. When provided, must be an ASCII string of length M.
   * ``d0`` — Distance scale factor. If not specified, calculated based on the length normalization factor.
   * ``gapless`` — Enable gapless threading.
   * ``sec_str`` — Enable secondary structure assignment.
   * ``local_sup`` — Enable local superposition. Note that this is the most expensive initialization method due to the exhaustive pairwise distance calculation. Consider disabling this flag if alignment takes too long.
   * ``local_with_ss`` — Enable local superposition with secondary structure-based alignment.
   * ``fragment_gapless`` — Enable fragment gapless threading.
   * Raises ValueError — If:

   `Source, line 288 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L288>`__

.. py:function:: tm_score(query, templ, alignment, l_norm, d0)

   Run TM-align algorithm with the given structures and alignment. This is also known as the "TM-score" program in the TM-tools suite, from which the function got its name.

   Parameters with defaults: ``alignment``, ``l_norm``, ``d0``

   * ``query`` — The query structure, in which residues are represented by a single atom (usually CA). Must be representable as a 2D numpy array of shape (N, 3) where N is the number of residues.
   * ``templ`` — The template structure, in which residues are represented by a single atom (usually CA). Must be representable as a 2D numpy array of shape (M, 3) where M is the number of residues.
   * ``l_norm`` — Length normalization factor. If not specified, the length of the template structure is used.
   * ``d0`` — Distance scale factor. If not specified, calculated based on the length normalization factor.
   * Raises ValueError — If:

   `Source, line 354 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L354>`__

TMAlign
-------

.. py:class:: TMAlign

   `Source, line 146 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L146>`__

.. py:method:: TMAlign.aligned_pairs()

   Get pairwise alignment of the query and template structures.

   `Source, line 248 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L248>`__

.. py:method:: TMAlign.from_alignment(query, templ, alignment)

   Prepare TM-align algorithm with the given structures and user-provided alignment.

   Parameters with defaults: ``alignment``

   * ``query`` — The query structure, in which each residue is represented by a single atom (usually CA). Must be representable as a 2D numpy array of shape (N, 3), where N is the number of residues.
   * ``templ`` — The template structure, in which each residue is represented by a single atom (usually CA). Must be representable as a 2D numpy array of shape (M, 3), where M is the number of residues.
   * Raises ValueError — If:

   `Source, line 188 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L188>`__

.. py:method:: TMAlign.rmsd()

   The RMSD of the aligned pairs.

   `Source, line 240 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L240>`__

.. py:method:: TMAlign.score(l_norm, d0)

   Calculate TM-score using the current alignment.

   Parameters with defaults: ``l_norm``, ``d0``

   * ``l_norm`` — Length normalization factor. If not specified, the length of the template structure is used.
   * ``d0`` — Distance scale factor. If not specified, calculated based on the length normalization factor.

   `Source, line 221 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/tm_module.cpp#L221>`__
