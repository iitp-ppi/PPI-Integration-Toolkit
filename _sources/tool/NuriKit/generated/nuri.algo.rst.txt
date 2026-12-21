nuri.algo
=========

.. py:module:: nuri.algo

7 named entries · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp>`__

Functions
---------

.. py:function:: find_all_rings(mol, max_size)

   Find all rings (a.k.a. elementary circuits) in a molecule.

   Parameters with defaults: ``max_size``

   3 registered overloads. The signature above represents one declaration.

   * ``mol`` — The molecule to find rings in.
   * ``max_size`` — The maximum size of rings to find. If not specified, all rings are found.
   * Returns — A list of substructures, each representing a ring.
   * Return type — list[nuri.core.Substructure]
   * Raises ValueError — If the molecule has too many rings to find. Currently, this will fail if and only if any atom is a member of more than 100 rings.

   `Source, line 82 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L82>`__

.. py:function:: find_relevant_rings(mol, max_size)

   Find union of all SSSR (smallest set of smallest rings) in a molecule.

   Parameters with defaults: ``max_size``

   3 registered overloads. The signature above represents one declaration.

   * ``mol`` — The molecule to find rings in.
   * ``max_size`` — The maximum size of rings to find. If not specified, all rings are found.
   * Returns — A list of substructures, each representing a ring.
   * Return type — list[nuri.core.Substructure]

   `Source, line 139 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L139>`__

.. py:function:: find_sssr(mol, max_size)

   Find a SSSR (smallest set of smallest rings) in a molecule.

   Parameters with defaults: ``max_size``

   3 registered overloads. The signature above represents one declaration.

   * ``mol`` — The molecule to find rings in.
   * ``max_size`` — The maximum size of rings to find. If not specified, all rings are found.
   * Returns — A list of substructures, each representing a ring.
   * Return type — list[nuri.core.Substructure]

   `Source, line 184 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L184>`__

.. py:function:: generate_coords(mol, method, max_trial)

   Generate 3D coordinates of a molecule. The generated coordinates are stored in the last conformer of the molecule if the generation is successful.

   Parameters with defaults: ``method``, ``max_trial``

   * ``mol`` — The molecule to generate coordinates.
   * ``method`` — The method to use for coordinate generation (case insensitive). Currently, only DG (distance geometry) is supported.
   * ``max_trial`` — The maximum number of trials to generate trial distances.
   * Raises ValueError — If the generation fails. On exception, the molecule is left unmodified.

   `Source, line 322 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L322>`__

.. py:function:: guess_all_types(mol, conf)

   Guess types of atoms and bonds, and number of hydrogens of a molecule.

   Parameters with defaults: ``conf``

   * ``mol`` — The molecule to be guessed.
   * ``conf`` — The index of the conformation used for guessing.
   * Raises IndexError — If the conformer index is out of range.
   * Raises ValueError — If the guessing fails. The state of molecule is not guaranteed to be preserved in this case. If you want to preserve the state, copy the molecule before calling this function using ~nuri.core.Molecule.copy.

   `Source, line 294 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L294>`__

.. py:function:: guess_connectivity(mutator, conf, threshold)

   Guess connectivity information of a molecule.

   Parameters with defaults: ``conf``, ``threshold``

   * ``mutator`` — The mutator of the molecule to be guessed.
   * ``conf`` — The index of the conformation used for guessing.
   * ``threshold`` — The threshold for guessing connectivity. Will be added to the sum of two covalent radii of the atoms to determine the maximum distance between two atoms to be considered as bonded.
   * Raises IndexError — If the conformer index is out of range. This function never fails otherwise.

   `Source, line 268 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L268>`__

.. py:function:: guess_everything(mutator, conf, threshold)

   Guess connectivity information of a molecule, then guess types of atoms and bonds, and number of hydrogens of a molecule.

   Parameters with defaults: ``conf``, ``threshold``

   * ``mutator`` — The mutator of the molecule to be guessed.
   * ``conf`` — The index of the conformation used for guessing.
   * ``threshold`` — The threshold for guessing connectivity. Will be added to the sum of two covalent radii of the atoms to determine the maximum distance between two atoms to be considered as bonded.
   * Raises IndexError — If the conformer index is out of range.
   * Raises ValueError — If the guessing fails. The state of molecule is not guaranteed to be preserved in this case. If you want to preserve the state, copy the molecule before calling this function using ~nuri.core.Molecule.copy.

   `Source, line 233 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/algo/algo_module.cpp#L233>`__
