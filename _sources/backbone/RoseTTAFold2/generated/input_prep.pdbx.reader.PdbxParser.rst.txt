input_prep.pdbx.reader.PdbxParser
=================================

.. py:module:: input_prep.pdbx.reader.PdbxParser

7 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py>`__

PdbxError
---------

.. py:class:: PdbxError

   Class for catch general errors

   Base classes: ``Exception``

   `Source, line 40 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L40>`__

PdbxReader
----------

.. py:class:: PdbxReader(ifh)

   PDBx reader for data files and dictionaries.

   Base classes: ``object``

   `Source, line 58 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L58>`__

.. py:method:: PdbxReader.read(containerList)

   Appends to the input list of definition and data containers.

   `Source, line 74 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L74>`__

PdbxWriter
----------

.. py:class:: PdbxWriter(ofh)

   Write PDBx data files or dictionaries using the input container or container list.

   Base classes: ``object``

   Parameters with defaults: ``ofh``

   `Source, line 489 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L489>`__

.. py:method:: PdbxWriter.write(containerList)

   `Source, line 502 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L502>`__

.. py:method:: PdbxWriter.writeContainer(container)

   `Source, line 507 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L507>`__

SyntaxError
-----------

.. py:class:: SyntaxError(lineNumber, text)

   Class for catching syntax errors

   Base classes: ``Exception``

   `Source, line 45 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxParser.py#L45>`__
