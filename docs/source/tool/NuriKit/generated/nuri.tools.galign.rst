nuri.tools.galign
=================

.. py:module:: nuri.tools.galign

6 named entries · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp>`__

Functions
---------

.. py:function:: galign(query, templ, flexible, max_confs, qconf, tconf, vdw_scale, hetero_scale, dcut, max_translation, max_rotation, max_torsion, rigid_min_msd, rigid_max_confs, pool_size, sample_size, max_generations, patience, n_mutation, p_mutation, opt_ftol, opt_max_iters)

   Align the given query molecule to the template structure.

   Parameters with defaults: ``flexible``, ``max_confs``, ``qconf``, ``tconf``, ``vdw_scale``, ``hetero_scale``, ``dcut``, ``max_translation``, ``max_rotation``, ``max_torsion``, ``rigid_min_msd``, ``rigid_max_confs``, ``pool_size``, ``sample_size``, ``max_generations``, ``patience``, ``n_mutation``, ``p_mutation``, ``opt_ftol``, ``opt_max_iters``

   * ``query`` — The query molecule to be aligned. Must have at least one 3D conformation.
   * ``templ`` — The template structure. Must have at least 3 atoms and 3D coordinates.
   * ``flexible`` — Whether to perform flexible alignment. When False, only rigid alignment is performed and the flexible alignment parameters are ignored.
   * ``max_confs`` — The maximum number of alignment results to return.
   * ``qconf`` — The conformation index to use as the query structure. If not provided, the first conformation is used.
   * ``tconf`` — The conformation index to use as the template structure. If not provided, the first conformation is used.
   * ``vdw_scale`` — The scale factor for van der Waals radii when calculating shape overlap score.
   * ``hetero_scale`` — The scale factor for atom type mismatch when calculating shape overlap score.
   * ``dcut`` — The distance cutoff for neighbor search, in angstroms.
   * ``max_translation`` — The maximum translation allowed during flexible alignment, in angstroms.
   * ``max_rotation`` — The maximum rotation allowed during flexible alignment, in radians.
   * ``max_torsion`` — The maximum torsion angle change allowed during flexible alignment, in radians.
   * ``rigid_max_confs`` — The maximum number of conformations to consider for initial rigid alignment. Ignored if in rigid mode; set max\_confs instead.
   * ``pool_size`` — The size of the population pool during flexible alignment.
   * ``sample_size`` — The number of new trial conformations to sample in each generation.
   * ``max_generations`` — The maximum number of generations to run.
   * ``patience`` — The number of generations to wait for improvement before early stopping.
   * ``n_mutation`` — The number of mutation operations to perform when generating new trial conformations.
   * ``p_mutation`` — The probability of mutation when generating new trial conformations.
   * ``opt_ftol`` — The function tolerance for the Nelder-Mead optimization.
   * ``opt_max_iters`` — The maximum number of iterations for the Nelder-Mead optimization.
   * Raises ValueError — If the query or template molecule is invalid, or if any of the parameters are invalid (e.g., negative max\_translation).
   * Raises IndexError — If the provided conformation index is out of range.

   `Source, line 241 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp#L241>`__

GAlign
------

.. py:class:: GAlign

   `Source, line 158 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp#L158>`__

.. py:method:: GAlign.align(query, flexible, max_confs, conf, max_translation, max_rotation, max_torsion, rigid_min_msd, rigid_max_confs, pool_size, sample_size, max_generations, patience, n_mutation, p_mutation, opt_ftol, opt_max_iters)

   Align the given query molecule to the template structure.

   Parameters with defaults: ``flexible``, ``max_confs``, ``conf``, ``max_translation``, ``max_rotation``, ``max_torsion``, ``rigid_min_msd``, ``rigid_max_confs``, ``pool_size``, ``sample_size``, ``max_generations``, ``patience``, ``n_mutation``, ``p_mutation``, ``opt_ftol``, ``opt_max_iters``

   * ``query`` — The query molecule to be aligned. Must have at least one 3D conformation.
   * ``flexible`` — Whether to perform flexible alignment. When False, only rigid alignment is performed and the flexible alignment parameters are ignored.
   * ``max_confs`` — The maximum number of alignment results to return.
   * ``conf`` — The conformation index to use as the query structure. If not provided, the first conformation is used.
   * ``max_translation`` — The maximum translation allowed during flexible alignment, in angstroms.
   * ``max_rotation`` — The maximum rotation allowed during flexible alignment, in radians.
   * ``max_torsion`` — The maximum torsion angle change allowed during flexible alignment, in radians.
   * ``rigid_max_confs`` — The maximum number of conformations to consider for initial rigid alignment. Ignored if in rigid mode; set max\_confs instead.
   * ``pool_size`` — The size of the population pool during flexible alignment.
   * ``sample_size`` — The number of new trial conformations to sample in each generation.
   * ``max_generations`` — The maximum number of generations to run.
   * ``patience`` — The number of generations to wait for improvement before early stopping.
   * ``n_mutation`` — The number of mutation operations to perform when generating new trial conformations.
   * ``p_mutation`` — The probability of mutation when generating new trial conformations.
   * ``opt_ftol`` — The function tolerance for the Nelder-Mead optimization.
   * ``opt_max_iters`` — The maximum number of iterations for the Nelder-Mead optimization.
   * Raises ValueError — If the query molecule has no 3D conformation, or if invalid parameters are provided (e.g., negative max\_translation).
   * Raises IndexError — If the provided conformation index is out of range.

   `Source, line 181 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp#L181>`__

GAlignResult
------------

.. py:class:: GAlignResult

   `Source, line 146 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp#L146>`__

.. py:attribute:: GAlignResult.pos

   A copy of the aligned conformation as a 2D numpy array of shape (N, 3), where N is the number of atoms in the query molecule.

   `Source, line 147 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp#L147>`__

.. py:attribute:: GAlignResult.score

   The alignment score (shape overlap) of this result.

   `Source, line 153 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/tools/galign_module.cpp#L153>`__
