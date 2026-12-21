input_prep.parse_cif
====================

.. py:module:: input_prep.parse_cif

6 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py>`__

Functions
---------

.. py:function:: get_tm_pairs(chains)

   Run TM-align for all pairs of input chains

   `Source, line 155 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py#L155>`__

.. py:function:: parse_mmcif(filename)

   `Source, line 263 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py#L263>`__

.. py:function:: parseAssemblies(data, chids)

   `Source, line 194 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py#L194>`__

.. py:function:: parseOperationExpression(expression)

   `Source, line 177 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py#L177>`__

.. py:function:: TMalign(chainA, chainB)

   Run TM-align for two chains

   `Source, line 92 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py#L92>`__

.. py:function:: writepdb(f, xyz, seq, bfac)

   Write protein chain to a PDB file

   Parameters with defaults: ``bfac``

   `Source, line 58 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/parse_cif.py#L58>`__
