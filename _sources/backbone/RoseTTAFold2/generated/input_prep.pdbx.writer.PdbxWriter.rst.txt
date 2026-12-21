input_prep.pdbx.writer.PdbxWriter
=================================

.. py:module:: input_prep.pdbx.writer.PdbxWriter

5 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/writer/PdbxWriter.py>`__

PdbxError
---------

.. py:class:: PdbxError

   Class for catch general errors

   Base classes: ``Exception``

   `Source, line 23 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/writer/PdbxWriter.py#L23>`__

PdbxWriter
----------

.. py:class:: PdbxWriter(ofh)

   Write PDBx data files or dictionaries using the input container or container list.

   Base classes: ``object``

   Parameters with defaults: ``ofh``

   `Source, line 28 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/writer/PdbxWriter.py#L28>`__

.. py:method:: PdbxWriter.setRowPartition(numRows)

   Maximum number of rows checked for value length and format

   `Source, line 43 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/writer/PdbxWriter.py#L43>`__

.. py:method:: PdbxWriter.write(containerList)

   `Source, line 48 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/writer/PdbxWriter.py#L48>`__

.. py:method:: PdbxWriter.writeContainer(container)

   `Source, line 53 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/writer/PdbxWriter.py#L53>`__
