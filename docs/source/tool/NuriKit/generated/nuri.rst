nuri
====

.. py:module:: nuri

7 named entries · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/__init__.py>`__

Functions
---------

.. py:function:: readfile(fmt, path, sanitize, skip_on_error)

   Read a molecule from a file.

   Parameters with defaults: ``sanitize``, ``skip_on_error``

   * ``fmt`` — The format of the file.
   * ``path`` — The path to the file.
   * ``sanitize`` — Whether to sanitize the produced molecule. For formats that is known to produce molecules with insufficient bond information (e.g. PDB), this option will trigger guessing based on the 3D coordinates (nuri.algo.guess\_everything()).
   * ``skip_on_error`` — Whether to skip a molecule if an error occurs, instead of raising an exception.
   * Raises OSError — If any file-related error occurs.
   * Raises ValueError — If the format is unknown or sanitization fails, unless skip\_on\_error is set.
   * Return type — collections.abc.Iterable[Molecule]

   `Source, line 143 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L143>`__

.. py:function:: readstring(fmt, data, sanitize, skip_on_error)

   Read a molecule from string.

   Parameters with defaults: ``sanitize``, ``skip_on_error``

   * ``fmt`` — The format of the file.
   * ``data`` — The string to read.
   * ``sanitize`` — Whether to sanitize the produced molecule. For formats that is known to produce molecules with insufficient bond information (e.g. PDB), this option will trigger guessing based on the 3D coordinates (nuri.algo.guess\_everything()).
   * ``skip_on_error`` — Whether to skip a molecule if an error occurs, instead of raising an exception.
   * Raises ValueError — If the format is unknown or sanitization fails, unless skip\_on\_error is set.
   * Return type — collections.abc.Iterable[Molecule]

   `Source, line 171 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L171>`__

.. py:function:: seed_thread(seed)

   Set the seed of random number generator for the current thread.

   Parameters with defaults: ``seed``

   * ``seed`` — The seed to set. If not specified, a random seed is chosen.

   `Source, line 23 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/_core_module.cpp#L23>`__

.. py:function:: to_mol2(mol, conf, write_sub)

   Convert a molecule to Mol2 string.

   Parameters with defaults: ``conf``, ``write_sub``

   * ``mol`` — The molecule to convert.
   * ``conf`` — The conformation to convert. If not specified, writes all conformations. Ignored if the molecule has no conformations.
   * ``write_sub`` — Whether to write the substructures.
   * Raises IndexError — If the molecule has any conformations and conf is out of range.
   * Raises ValueError — If the conversion fails.

   `Source, line 214 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L214>`__

.. py:function:: to_pdb(mol, conf)

   Convert a molecule to PDB string.

   Parameters with defaults: ``conf``

   * ``mol`` — The molecule to convert.
   * ``conf`` — The conformation to convert. If not specified, writes all conformations. Ignored if the molecule has no conformations.
   * Raises IndexError — If the molecule has any conformations and conf is out of range.
   * Raises ValueError — If the conversion fails.

   `Source, line 265 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L265>`__

.. py:function:: to_sdf(mol, conf, version)

   Convert a molecule to SDF string.

   Parameters with defaults: ``conf``, ``version``

   * ``mol`` — The molecule to convert.
   * ``conf`` — The conformation to convert. If not specified, writes all conformations. Ignored if the molecule has no conformations.
   * ``version`` — The SDF version to write. If not specified, the version is automatically determined. Only 2000 and 3000 are supported.
   * Raises IndexError — If the molecule has any conformations and conf is out of range.
   * Raises ValueError — If the conversion fails, or if the version is invalid.

   `Source, line 232 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L232>`__

.. py:function:: to_smiles(mol)

   Convert a molecule to SMILES string.

   * ``mol`` — The molecule to convert.
   * Raises ValueError — If the conversion fails.

   `Source, line 203 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L203>`__
