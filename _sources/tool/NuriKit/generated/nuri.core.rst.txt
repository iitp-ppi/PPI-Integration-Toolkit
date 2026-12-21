nuri.core
=========

.. py:module:: nuri.core

131 named entries · `Source <https://github.com/iitp-ppi/nurikit/tree/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core>`__

Functions
---------

.. py:function:: seed_thread(seed)

   Set the seed of random number generator for the current thread.

   Parameters with defaults: ``seed``

   * ``seed`` — The seed to set. If not specified, a random seed is chosen.

   `Source, line 23 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/_core_module.cpp#L23>`__

Atom
----

.. py:class:: Atom

   An atom of a molecule.

   `Source, line 517 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L517>`__

.. py:method:: Atom.count_heavy_neighbors()

   Count heavy neighbors connected to the atom. A heavy atom is an atom that is not hydrogen.

   `Source, line 280 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L280>`__

.. py:method:: Atom.count_hydrogens()

   Count hydrogen atoms connected to the atom. Includes both explicit and implicit hydrogens.

   `Source, line 287 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L287>`__

.. py:method:: Atom.count_neighbors()

   Count connected atoms to the atom. Includes both explicit and implicit neighbors.

   `Source, line 269 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L269>`__

.. py:attribute:: Atom.id

   A unique identifier of the atom in the molecule. The identifier is guaranteed to be unique within the atoms of the molecule.

   * Type — int

   `Source, line 258 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L258>`__

AtomData
--------

.. py:class:: AtomData

   Data of an atom in a molecule. Refer to the nuri::AtomData class in the C++ reference for more details.

   `Source, line 513 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L513>`__

.. py:attribute:: AtomData.props

   A dictionary-like object to store additional properties of the atom. The keys and values are both strings.

   * Type — collections.abc.MutableMapping[str, str]

   `Source, line 245 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L245>`__

Bond
----

.. py:class:: Bond

   A bond of a molecule.

   `Source, line 536 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L536>`__

.. py:attribute:: Bond.id

   A unique identifier of the bond in the molecule. The identifier is guaranteed to be unique within the bonds of the molecule.

   * Type — int

   `Source, line 331 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L331>`__

.. py:method:: Bond.rotate(angle, rotate_src, strict, conf)

   Rotate the bond by the given angle. The components connected only to the destination atom (excluding this bond) are rotated around the bond axis. Rotation is done in the direction of the right-hand rule, i.e., the rotation is counter-clockwise with respect to the src -\> dst vector.

   Parameters with defaults: ``rotate_src``, ``strict``, ``conf``

   * ``angle`` — The angle to rotate the bond by, in degrees.
   * ``rotate_src`` — If True, the source atom side is rotated instead.
   * ``strict`` — If True, rotation will fail for multiple bonds and conjugated bonds. If False, the rotation will be attempted regardless.
   * ``conf`` — The index of the conformation to rotate the bond in. If not given, all conformations are rotated.
   * Raises ValueError — If the bond is not rotatable. If strict is False, it will be raised only if the bond is a member of a ring, as it will be impossible to rotate the bond without breaking the ring.

   `Source, line 343 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L343>`__

BondConfig
----------

.. py:class:: BondConfig

   `Source, line 228 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L228>`__

BondData
--------

.. py:class:: BondData

   Data of a bond in a molecule. Refer to the nuri::BondData class in the C++ reference for more details.

   `Source, line 532 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L532>`__

.. py:attribute:: BondData.props

   A dictionary-like object to store additional properties of the bond. The keys and values are both strings.

   * Type — collections.abc.MutableMapping[str, str]

   `Source, line 318 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L318>`__

BondOrder
---------

.. py:class:: BondOrder

   `Source, line 141 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L141>`__

Chirality
---------

.. py:class:: Chirality

   Chirality of an atom.

   `Source, line 151 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L151>`__

Element
-------

.. py:class:: Element

   An element.

   `Source, line 56 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L56>`__

.. py:attribute:: Element.atomic_number

   `Source, line 143 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L143>`__

.. py:attribute:: Element.atomic_weight

   `Source, line 153 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L153>`__

.. py:attribute:: Element.covalent_radius

   `Source, line 155 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L155>`__

.. py:attribute:: Element.eneg

   `Source, line 159 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L159>`__

.. py:method:: Element.get_isotope(mass_number)

   Get an isotope of this element by mass number.

   * ``mass_number`` — The mass number of the isotope.
   * Raises ValueError — If no such isotope exists.

   `Source, line 165 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L165>`__

.. py:attribute:: Element.group

   `Source, line 151 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L151>`__

.. py:attribute:: Element.isotopes

   * Type — collections.abc.Sequence[Isotope]

   `Source, line 163 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L163>`__

.. py:attribute:: Element.major_isotope

   * Type — Isotope

   `Source, line 161 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L161>`__

.. py:attribute:: Element.name

   `Source, line 147 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L147>`__

.. py:attribute:: Element.period

   `Source, line 149 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L149>`__

.. py:attribute:: Element.symbol

   `Source, line 145 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L145>`__

.. py:attribute:: Element.vdw_radius

   `Source, line 157 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L157>`__

Hyb
---

.. py:class:: Hyb

   `Source, line 129 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L129>`__

Isotope
-------

.. py:class:: Isotope

   An isotope of an element.

   `Source, line 71 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L71>`__

.. py:attribute:: Isotope.abundance

   `Source, line 94 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L94>`__

.. py:attribute:: Isotope.atomic_weight

   `Source, line 93 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L93>`__

.. py:attribute:: Isotope.element

   The element of this isotope.

   * Type — Element

   `Source, line 81 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L81>`__

.. py:attribute:: Isotope.mass_number

   `Source, line 92 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L92>`__

Molecule
--------

.. py:class:: Molecule

   A molecule. Refer to the nuri::Molecule class in the C++ reference for more details.

   `Source, line 481 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L481>`__

.. py:method:: Molecule.add_conf(coords)

   Add a conformation to the molecule at the end.

   2 registered overloads. The signature above represents one declaration.

   * ``coords`` — The coordinates of the atoms in the conformation. Must be convertible to a numpy array of shape (num\_atoms, 3).

   `Source, line 869 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L869>`__

.. py:method:: Molecule.add_from(other)

   Add all atoms and bonds from another molecule to the molecule.

   3 registered overloads. The signature above represents one declaration.

   * ``other`` — The molecule to add from.

   `Source, line 1032 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1032>`__

.. py:method:: Molecule.assign_charges(method)

   Assign partial charges to the molecule.

   Parameters with defaults: ``method``

   * ``method`` — The charge assignment method. See below for the possible charge assignment methods. Default to "gasteiger".
   * Raises RuntimeError — If the charge assignment method fails.
   * Raises ValueError — If the charge assignment method is not supported.

   `Source, line 1146 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1146>`__

.. py:method:: Molecule.atom(idx)

   Get an atom of the molecule.

   * ``idx`` — The index of the atom to get.
   * Return type — Atom

   `Source, line 605 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L605>`__

.. py:method:: Molecule.bond(idx)

   Get a bond of the molecule.

   3 registered overloads. The signature above represents one declaration.

   * ``idx`` — The index of the bond to get.
   * Return type — Bond

   `Source, line 635 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L635>`__

.. py:method:: Molecule.bonds()

   A wrapper object to access the bonds of the molecule. You can iterate the bonds of the molecule with this object.

   * Return type — collections.abc.Sequence[Bond]

   `Source, line 627 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L627>`__

.. py:method:: Molecule.clear()

   Effectively resets the molecule to an empty state.

   `Source, line 1020 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1020>`__

.. py:method:: Molecule.clear_atoms()

   Clear all atoms and bonds of the molecule. Other metadata are left unmodified.

   `Source, line 998 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L998>`__

.. py:method:: Molecule.clear_bonds()

   Clear all bonds of the molecule. Atoms and other metadata are left unmodified.

   `Source, line 1009 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1009>`__

.. py:method:: Molecule.clear_confs()

   Remove all conformations from the molecule.

   `Source, line 925 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L925>`__

.. py:method:: Molecule.conceal_hydrogens()

   Convert trivial explicit hydrogen atoms of the molecule to implicit hydrogens.

   `Source, line 982 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L982>`__

.. py:method:: Molecule.conformers()

   Get an iterable object of all conformations of the molecule. Each conformation is a 2D array of shape (num\_atoms, 3). It is not available to update the coordinates from the returned conformers; you should manually assign to the conformers to update the coordinates.

   * Return type — collections.abc.Iterable[numpy.ndarray]

   `Source, line 930 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L930>`__

.. py:method:: Molecule.del_conf(conf)

   Remove a conformation from the molecule.

   * ``conf`` — The index of the conformation to remove.

   `Source, line 909 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L909>`__

.. py:method:: Molecule.get_conf(conf)

   Get the coordinates of the atoms in a conformation.

   Parameters with defaults: ``conf``

   * ``conf`` — The index of the conformation to get the coordinates from.

   `Source, line 839 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L839>`__

.. py:method:: Molecule.has_bond(src, dst)

   Check if two atoms are connected by a bond.

   2 registered overloads. The signature above represents one declaration.

   * ``src`` — The source atom of the bond.
   * ``dst`` — The destination atom of the bond.
   * Raises IndexError — If the source or destination atom does not exist.

   `Source, line 707 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L707>`__

.. py:method:: Molecule.mutator()

   Get a mutator for the molecule. Use this as a context manager to make changes to the molecule.

   `Source, line 944 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L944>`__

.. py:attribute:: Molecule.name

   `Source, line 1126 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1126>`__

.. py:method:: Molecule.neighbor(src, dst)

   Get a neighbor of the molecule.

   2 registered overloads. The signature above represents one declaration.

   * ``src`` — The index of the source atom of the neighbor.
   * ``dst`` — The index of the destination atom of the neighbor.
   * Return type — Neighbor
   * Raises ValueError — If the underlying bond does not exist.
   * Raises IndexError — If the source or destination atom does not exist.

   `Source, line 739 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L739>`__

.. py:method:: Molecule.num_atoms()

   Get the number of atoms in the molecule. Equivalent to len(mol).

   `Source, line 623 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L623>`__

.. py:method:: Molecule.num_bonds()

   Get the number of bonds in the molecule. Equivalent to len(mol.bonds).

   `Source, line 735 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L735>`__

.. py:method:: Molecule.num_confs()

   Get the number of conformations of the molecule.

   `Source, line 920 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L920>`__

.. py:method:: Molecule.num_fragments()

   The number of connected components (fragments) in the molecule.

   `Source, line 1137 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1137>`__

.. py:method:: Molecule.num_sssr()

   The number of smallest set of smallest rings (SSSR) in the molecule.

   `Source, line 1130 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1130>`__

.. py:attribute:: Molecule.props

   A dictionary-like object to store additional properties of the molecule. The keys and values are both strings.

   * Type — collections.abc.MutableMapping[str, str]

   `Source, line 1110 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1110>`__

.. py:method:: Molecule.reveal_hydrogens(update_confs, optimize)

   Convert implicit hydrogen atoms of the molecule to explicit hydrogens.

   Parameters with defaults: ``update_confs``, ``optimize``

   * ``update_confs`` — If True, the conformations of the molecule will be updated to include the newly added hydrogens. When set to False, the coordinates of the added hydrogens will have garbage values. Default to True.
   * ``optimize`` — If True, the conformations will be optimized after adding hydrogens. Default to True. This parameter is ignored if update\_confs is False.
   * Raises ValueError — If the hydrogens cannot be added. This can only happen if update\_confs is True and the molecule has at least one conformation.

   `Source, line 959 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L959>`__

.. py:method:: Molecule.sanitize(conjugation, aromaticity, hyb, valence)

   Sanitize the molecule.

   Parameters with defaults: ``conjugation``, ``aromaticity``, ``hyb``, ``valence``

   * ``conjugation`` — If True, sanitize conjugation.
   * ``aromaticity`` — If True, sanitize aromaticity.
   * ``hyb`` — If True, sanitize hybridization.
   * ``valence`` — If True, sanitize valence.
   * Raises ValueError — If the sanitization fails.

   `Source, line 787 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L787>`__

.. py:method:: Molecule.set_conf(coords, conf)

   Set the coordinates of the atoms in a conformation.

   Parameters with defaults: ``conf``

   * ``coords`` — The coordinates of the atoms in the conformation. Must be convertible to a numpy array of shape (num\_atoms, 3).
   * ``conf`` — The index of the conformation to set the coordinates to.

   `Source, line 856 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L856>`__

.. py:method:: Molecule.sub(atoms, bonds, cat)

   Create a substructure of the molecule.

   Parameters with defaults: ``atoms``, ``bonds``, ``cat``

   * ``cat`` — The category of the substructure.

   `Source, line 1068 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1068>`__

.. py:attribute:: Molecule.subs

   A container of substructures of the molecule. You can iterate the substructures of the molecule with this object.

   * Type — SubstructureContainer

   `Source, line 1102 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1102>`__

Mutator
-------

.. py:class:: Mutator

   A mutator for a molecule. Use this as a context manager to make changes to a molecule.

   `Source, line 485 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L485>`__

.. py:method:: Mutator.add_atom(data)

   Add an atom to the molecule.

   Parameters with defaults: ``data``

   2 registered overloads. The signature above represents one declaration.

   * ``data`` — The data of the atom to add. If not given, the atom is added with default properties.

   `Source, line 1180 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1180>`__

.. py:method:: Mutator.add_bond(src, dst, order)

   Add a bond to the molecule.

   Parameters with defaults: ``order``

   4 registered overloads. The signature above represents one declaration.

   * ``src`` — The index of the source atom.
   * ``dst`` — The index of the destination atom.
   * ``order`` — The order of the bond to add. Other properties of the bond are set to default. If not given, the bond is added with single bond order.

   `Source, line 1228 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1228>`__

.. py:method:: Mutator.clear()

   Effectively resets the molecule to an empty state.

   `Source, line 1364 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1364>`__

.. py:method:: Mutator.clear_atoms()

   Clear all atoms and bonds of the molecule. Other metadata are left unmodified.

   `Source, line 1352 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1352>`__

.. py:method:: Mutator.clear_bonds()

   Clear all bonds of the molecule. Atoms and other metadata are left unmodified.

   `Source, line 1358 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1358>`__

.. py:method:: Mutator.mark_atom_erase(idx)

   Mark an atom to be erased from the molecule. The atom is not erased until the context manager is exited.

   2 registered overloads. The signature above represents one declaration.

   * ``idx`` — The index of the atom to erase.

   `Source, line 1204 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1204>`__

.. py:method:: Mutator.mark_bond_erase(src, dst)

   Mark a bond to be erased from the molecule. The bond is not erased until the context manager is exited.

   4 registered overloads. The signature above represents one declaration.

   * ``src`` — The index of the source atom of the bond.
   * ``dst`` — The index of the destination atom of the bond.
   * Raises ValueError — If the bond does not exist.

   `Source, line 1294 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L1294>`__

Neighbor
--------

.. py:class:: Neighbor

   A neighbor of an atom in a molecule.

   `Source, line 510 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L510>`__

.. py:attribute:: Neighbor.bond

   The bond between the source and destination atoms.

   * Type — Bond

   `Source, line 574 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L574>`__

.. py:attribute:: Neighbor.dst

   The destination atom of the bond.

   * Type — Atom

   `Source, line 568 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L568>`__

.. py:attribute:: Neighbor.src

   The source atom of the bond.

   * Type — Atom

   `Source, line 562 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/molecule.cpp#L562>`__

PeriodicTable
-------------

.. py:class:: PeriodicTable

   The periodic table of elements.

   `Source, line 194 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L194>`__

.. py:method:: PeriodicTable.get()

   Get the singleton PeriodicTable object (same as nuri.periodic\_table).

   `Source, line 246 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/element.cpp#L246>`__

ProxySubAtom
------------

.. py:class:: ProxySubAtom

   `Source, line 1036 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1036>`__

ProxySubBond
------------

.. py:class:: ProxySubBond

   `Source, line 1037 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1037>`__

ProxySubNeighbor
----------------

.. py:class:: ProxySubNeighbor

   `Source, line 1038 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1038>`__

ProxySubstructure
-----------------

.. py:class:: ProxySubstructure

   This represents a substructure managed by a molecule. If a user wishes to create a short-lived substructure not managed by a molecule, use Molecule.substructure method instead.

   `Source, line 1020 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1020>`__

.. py:method:: ProxySubstructure.copy()

   Create a copy of the substructure. The returned substructure is not managed by the parent molecule.

   `Source, line 1087 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1087>`__

.. py:attribute:: ProxySubstructure.props

   A dictionary-like object to store additional properties of the substructure. The keys and values are both strings.

   * Type — collections.abc.MutableMapping[str, str]

   `Source, line 1072 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1072>`__

SubAtom
-------

.. py:class:: SubAtom

   Atom of a substructure.

   `Source, line 1008 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1008>`__

.. py:method:: SubAtom.as_parent()

   Returns the parent atom of this atom.

   `Source, line 237 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L237>`__

.. py:attribute:: SubAtom.id

   A unique identifier of the atom in the substructure. The identifier is guaranteed to be unique within the atoms of the substructure.

   * Type — int

   `Source, line 222 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L222>`__

SubBond
-------

.. py:class:: SubBond

   Bond of a substructure.

   `Source, line 1011 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1011>`__

.. py:method:: SubBond.as_parent()

   Returns the parent bond of this bond.

   `Source, line 259 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L259>`__

.. py:attribute:: SubBond.id

   A unique identifier of the bond in the substructure. The identifier is guaranteed to be unique within the atoms of the substructure.

   * Type — int

   `Source, line 244 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L244>`__

SubNeighbor
-----------

.. py:class:: SubNeighbor

   Neighbor of a substructure.

   `Source, line 1014 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1014>`__

.. py:method:: SubNeighbor.as_parent()

   Returns the parent version of this neighbor.

   `Source, line 269 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L269>`__

.. py:attribute:: SubNeighbor.bond

   Bond between the source and destination atoms.

   `Source, line 266 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L266>`__

.. py:attribute:: SubNeighbor.dst

   Destination atom of the neighbor.

   `Source, line 264 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L264>`__

.. py:attribute:: SubNeighbor.src

   Source atom of the neighbor.

   `Source, line 262 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L262>`__

Substructure
------------

.. py:class:: Substructure

   A substructure of a molecule.

   `Source, line 996 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L996>`__

.. py:method:: Substructure.add_atoms(atoms, add_bonds)

   Add atoms to the substructure.

   Parameters with defaults: ``add_bonds``

   * Raises TypeError — If any atom is not an Atom or int.
   * Raises ValueError — If any atom does not belong to the same molecule.
   * Raises IndexError — If any atom index is out of range.

   `Source, line 578 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L578>`__

.. py:method:: Substructure.add_bonds(bonds)

   Add bonds to the substructure. If any atom of the bond does not belong to the substructure, the atom is also added to the substructure.

   * Raises TypeError — If any bond is not a Bond or int.
   * Raises ValueError — If any bond does not belong to the same molecule.
   * Raises IndexError — If any bond index is out of range.

   `Source, line 607 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L607>`__

.. py:method:: Substructure.atom(idx)

   Get a substructure atom by index.

   2 registered overloads. The signature above represents one declaration.

   * ``idx`` — The index of the atom.
   * Returns — The atom at the given index.
   * Return type — SubAtom

   `Source, line 312 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L312>`__

.. py:method:: Substructure.bond(idx)

   Get a bond by index.

   4 registered overloads. The signature above represents one declaration.

   * ``idx`` — The index of the bond.
   * Returns — The bond at the given index.
   * Return type — SubBond

   `Source, line 357 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L357>`__

.. py:method:: Substructure.bonds()

   Get a collection of bonds in the substructure. Invalidated when the parent molecule is modified, or if the substructure is modified.

   * Return type — collections.abc.Sequence[SubBond]

   `Source, line 348 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L348>`__

.. py:attribute:: Substructure.category

   The category of the substructure. This is used to categorize the substructure.

   * Type — SubstructureCategory

   `Source, line 862 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L862>`__

.. py:method:: Substructure.clear()

   Effectively reset the substructure to an empty state.

   `Source, line 833 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L833>`__

.. py:method:: Substructure.clear_atoms()

   Remove all atoms from the substructure. The bonds are also removed. Other metadata of the substructure is not affected.

   `Source, line 813 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L813>`__

.. py:method:: Substructure.clear_bonds()

   Remove all bonds from the substructure. The atoms and other metadata of the substructure is not affected.

   `Source, line 823 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L823>`__

.. py:method:: Substructure.conceal_hydrogens()

   Convert trivial explicit hydrogen atoms of the substructure to implicit hydrogens.

   `Source, line 801 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L801>`__

.. py:method:: Substructure.conformers()

   Get an iterable object of all conformations of the substructure. Each conformation is a 2D array of shape (num\_atoms, 3). It is not available to update the coordinates from the returned conformers; you should manually assign to the conformers to update the coordinates.

   * Return type — collections.abc.Iterable[numpy.ndarray]

   `Source, line 562 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L562>`__

.. py:method:: Substructure.erase_atom(sub_atom)

   Remove an atom from the substructure. Any bonds connected to the atom are also removed.

   2 registered overloads. The signature above represents one declaration.

   * ``sub_atom`` — The sub-atom to remove.

   `Source, line 645 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L645>`__

.. py:method:: Substructure.erase_bond(sub_bond)

   Remove a bond from the substructure.

   4 registered overloads. The signature above represents one declaration.

   * ``sub_bond`` — The sub-bond to remove.

   `Source, line 684 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L684>`__

.. py:method:: Substructure.get_conf(conf)

   Get the coordinates of the atoms in a conformation of the substructure.

   Parameters with defaults: ``conf``

   * ``conf`` — The index of the conformation to get the coordinates from.

   `Source, line 520 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L520>`__

.. py:method:: Substructure.has_bond(src, dst)

   Check if two atoms are connected by a bond.

   2 registered overloads. The signature above represents one declaration.

   * ``src`` — The source sub-atom of the bond.
   * ``dst`` — The destination sub-atom of the bond.
   * Raises ValueError — If any of the sub-atoms does not belong to the substructure.

   `Source, line 436 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L436>`__

.. py:attribute:: Substructure.id

   An integral identifier of the substructure. The identifier is mostly for use in the protein residue numbering system.

   * Type — int

   `Source, line 840 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L840>`__

.. py:attribute:: Substructure.molecule

   The parent molecule of the substructure.

   * Type — Molecule

   `Source, line 307 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L307>`__

.. py:attribute:: Substructure.name

   A name of the substructure. This is for user convenience and has no effect on the substructure's behavior.

   * Type — str

   `Source, line 852 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L852>`__

.. py:method:: Substructure.neighbor(src, dst)

   Get a neighbor of the substructure.

   2 registered overloads. The signature above represents one declaration.

   * ``src`` — The source sub-atom of the neighbor.
   * ``dst`` — The destination sub-atom of the neighbor.
   * Return type — SubNeighbor
   * Raises ValueError — If the underlying bond does not exist, or any of the sub-atoms does not belong to the substructure.

   `Source, line 469 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L469>`__

.. py:method:: Substructure.num_atoms()

   The number of atoms in the substructure. Equivalent to len(sub).

   `Source, line 343 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L343>`__

.. py:method:: Substructure.num_bonds()

   The number of bonds in the substructure. Equivalent to len(sub.bonds).

   `Source, line 464 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L464>`__

.. py:method:: Substructure.num_confs()

   Get the number of conformations of the substructure.

   `Source, line 557 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L557>`__

.. py:method:: Substructure.parent_atoms()

   The parent atom indices of the substructure atoms. The indices are guaranteed to be unique and in ascending order.

   * Return type — list[int]

   `Source, line 769 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L769>`__

.. py:method:: Substructure.parent_bonds()

   The parent bond indices of the substructure bonds. The indices are guaranteed to be unique and in ascending order.

   * Return type — list[int]

   `Source, line 785 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L785>`__

.. py:attribute:: Substructure.props

   A dictionary-like object to store additional properties of the substructure. The keys and values are both strings.

   * Type — collections.abc.MutableMapping[str, str]

   `Source, line 1055 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1055>`__

.. py:method:: Substructure.refresh_bonds()

   Refresh the bonds of the substructure. All bonds between the atoms of the substructure are removed, and new bonds are added based on the parent molecule.

   `Source, line 635 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L635>`__

.. py:method:: Substructure.set_conf(coords, conf)

   Set the coordinates of the atoms in a conformation of the substructure.

   Parameters with defaults: ``conf``

   * ``coords`` — The coordinates of the atoms in the conformation. Must be convertible to a numpy array of shape (num\_atoms, 3).
   * ``conf`` — The index of the conformation to set the coordinates to.

   `Source, line 538 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L538>`__

SubstructureCategory
--------------------

.. py:class:: SubstructureCategory

   The category of a substructure.

   `Source, line 987 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L987>`__

SubstructureContainer
---------------------

.. py:class:: SubstructureContainer

   A collection of substructures of a molecule.

   `Source, line 1095 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1095>`__

.. py:method:: SubstructureContainer.add(atoms, bonds, cat)

   Add a substructure to the collection and return it.

   Parameters with defaults: ``atoms``, ``bonds``, ``cat``

   2 registered overloads. The signature above represents one declaration.

   * ``cat`` — The category of the substructure.

   `Source, line 1147 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1147>`__

.. py:method:: SubstructureContainer.append(other)

   Add a substructure to the collection.

   2 registered overloads. The signature above represents one declaration.

   `Source, line 1229 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1229>`__

.. py:method:: SubstructureContainer.clear()

   Remove all substructures from the collection. Effectively invalidates all currently existing substructures.

   `Source, line 1309 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1309>`__

.. py:method:: SubstructureContainer.insert(idx, other)

   Add a substructure to the collection at the given index. Effectively invalidates all currently existing substructures.

   2 registered overloads. The signature above represents one declaration.

   `Source, line 1259 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1259>`__

.. py:method:: SubstructureContainer.pop(idx)

   Remove a substructure from the collection and return it.

   Parameters with defaults: ``idx``

   * ``idx`` — The index of the substructure to remove. If not given, removes the last substructure.

   `Source, line 1124 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/core/substructure.cpp#L1124>`__
