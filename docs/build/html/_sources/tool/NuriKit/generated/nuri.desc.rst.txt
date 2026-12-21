nuri.desc
=========

.. py:module:: nuri.desc

1 named entry · `Source <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/desc/desc_module.cpp>`__

Functions
---------

.. py:function:: shrake_rupley_sasa(mol, conf, nprobe, rprobe)

   Calculate the Solvent-Accessible Surface Area (SASA) of a molecule conformation using the Shrake-Rupley algorithm.

   Parameters with defaults: ``conf``, ``nprobe``, ``rprobe``

   2 registered overloads. The signature above represents one declaration.

   * ``mol`` — The input molecule.
   * ``conf`` — The conformation index. If not specified, uses the first conformation.
   * ``nprobe`` — The number of probe spheres. Default is 92.
   * ``rprobe`` — The radius of the probe spheres. Default is 1.4 angstroms.
   * Raises IndexError — If the conformation index is out of range.
   * Raises ValueError — If nprobe or rprobe is not positive.

   `Source, line 31 <https://github.com/iitp-ppi/nurikit/blob/8248f98fc316eaabcc4e9d74f8832b97c6463d49/python/src/nuri/desc/desc_module.cpp#L31>`__
