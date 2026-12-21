nuri.fmt.pdb
============

.. py:module:: nuri.fmt.pdb

31 named entries · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp>`__

Functions
---------

.. py:function:: read_models(path, skip_on_error)

   Read PDB models from a file.

   Parameters with defaults: ``skip_on_error``

   * ``path`` — The path to the PDB file.
   * ``skip_on_error`` — Whether to skip a model if an error occurs, instead of raising an exception.
   * Raises OSError — If any file-related error occurs.
   * Raises ValueError — If reading a model fails, unless skip\_on\_error is set.

   `Source, line 239 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L239>`__

Atom
----

.. py:class:: Atom

   `Source, line 190 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L190>`__

.. py:attribute:: Atom.element

   `Source, line 193 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L193>`__

.. py:attribute:: Atom.formal_charge

   `Source, line 194 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L194>`__

.. py:attribute:: Atom.hetero

   `Source, line 195 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L195>`__

.. py:attribute:: Atom.name

   `Source, line 192 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L192>`__

.. py:attribute:: Atom.res_id

   `Source, line 191 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L191>`__

.. py:attribute:: Atom.sites

   `Source, line 196 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L196>`__

AtomSite
--------

.. py:class:: AtomSite

   `Source, line 179 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L179>`__

.. py:attribute:: AtomSite.altloc

   `Source, line 180 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L180>`__

.. py:attribute:: AtomSite.occupancy

   `Source, line 185 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L185>`__

.. py:attribute:: AtomSite.pos

   `Source, line 181 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L181>`__

.. py:attribute:: AtomSite.tempfactor

   `Source, line 186 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L186>`__

Chain
-----

.. py:class:: Chain

   `Source, line 207 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L207>`__

.. py:attribute:: Chain.id

   `Source, line 214 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L214>`__

.. py:attribute:: Chain.res_idxs

   `Source, line 215 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L215>`__

Model
-----

.. py:class:: Model

   `Source, line 220 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L220>`__

.. py:method:: Model.as_dict()

   Convert the PDB model to a dictionary.

   `Source, line 237 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L237>`__

.. py:attribute:: Model.atoms

   `Source, line 231 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L231>`__

.. py:attribute:: Model.chains

   `Source, line 229 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L229>`__

.. py:attribute:: Model.major_conf

   `Source, line 232 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L232>`__

.. py:attribute:: Model.props

   `Source, line 236 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L236>`__

.. py:attribute:: Model.residues

   `Source, line 230 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L230>`__

Residue
-------

.. py:class:: Residue

   `Source, line 199 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L199>`__

.. py:attribute:: Residue.atom_idxs

   `Source, line 202 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L202>`__

.. py:attribute:: Residue.id

   `Source, line 200 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L200>`__

.. py:attribute:: Residue.name

   `Source, line 201 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L201>`__

ResidueId
---------

.. py:class:: ResidueId

   `Source, line 172 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L172>`__

.. py:attribute:: ResidueId.chain_id

   `Source, line 173 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L173>`__

.. py:attribute:: ResidueId.ins_code

   `Source, line 175 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L175>`__

.. py:attribute:: ResidueId.res_seq

   `Source, line 174 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/fmt/pdb.cpp#L174>`__
