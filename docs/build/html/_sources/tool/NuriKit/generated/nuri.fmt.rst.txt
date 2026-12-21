nuri.fmt
========

.. py:module:: nuri.fmt

21 named entries · `Source <https://github.com/iitp-ppi/nurikit/tree/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt>`__

Functions
---------

.. py:function:: cif_ddl2_frame_as_dict(frame)

   Convert a CIF frame to a dictionary of lists of dictionaries.

   * ``frame`` — The CIF frame to convert.
   * Returns — A dictionary of lists of dictionaries, where the keys are the parent keys and the values are the rows of the table.

   `Source, line 353 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L353>`__

.. py:function:: mmcif_load_frame(frame)

   Load a CIF frame as a list of molecules.

   * ``frame`` — The CIF frame to load.
   * Returns — A list of molecules loaded from the frame.

   `Source, line 361 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L361>`__

.. py:function:: read_cif(path)

   Create a parser object from a CIF file path.

   * ``path`` — The path to the CIF file.
   * Returns — A parser object that can be used to iterate over the blocks in the file.

   `Source, line 347 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L347>`__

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

CifBlock
--------

.. py:class:: CifBlock

   `Source, line 337 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L337>`__

.. py:attribute:: CifBlock.data

   `Source, line 341 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L341>`__

.. py:attribute:: CifBlock.is_global

   `Source, line 339 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L339>`__

.. py:attribute:: CifBlock.name

   `Source, line 338 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L338>`__

.. py:attribute:: CifBlock.save_frames

   `Source, line 340 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L340>`__

CifFrame
--------

.. py:class:: CifFrame

   `Source, line 322 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L322>`__

.. py:attribute:: CifFrame.name

   `Source, line 332 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L332>`__

.. py:method:: CifFrame.prefix_search_first(prefix)

   Search for the first table containing a column starting with the given prefix.

   * ``prefix`` — The prefix to search for.
   * Returns — The first table containing the given prefix, or None if not found.

   `Source, line 325 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L325>`__

CifParser
---------

.. py:class:: CifParser

   `Source, line 343 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L343>`__

CifTable
--------

.. py:class:: CifTable

   `Source, line 308 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L308>`__

.. py:method:: CifTable.keys()

   `Source, line 318 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/cif.cpp#L318>`__

MoleculeReader
--------------

.. py:class:: MoleculeReader

   `Source, line 139 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/fmt_module.cpp#L139>`__
