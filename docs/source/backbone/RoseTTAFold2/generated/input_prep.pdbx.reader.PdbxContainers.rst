input_prep.pdbx.reader.PdbxContainers
=====================================

.. py:module:: input_prep.pdbx.reader.PdbxContainers

63 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py>`__

CifName
-------

.. py:class:: CifName

   Class of utilities for CIF-style data names -

   Base classes: ``object``

   `Source, line 48 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L48>`__

.. py:method:: CifName.attributePart(name)

   `Source, line 69 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L69>`__

.. py:method:: CifName.categoryPart(name)

   `Source, line 55 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L55>`__

ContainerBase
-------------

.. py:class:: ContainerBase(name)

   Container base class for data and definition objects.

   Base classes: ``object``

   `Source, line 77 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L77>`__

.. py:method:: ContainerBase.append(obj)

   Add the input object to the current object catalog. An existing object of the same name will be overwritten.

   `Source, line 116 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L116>`__

.. py:method:: ContainerBase.exists(name)

   `Source, line 101 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L101>`__

.. py:method:: ContainerBase.getName()

   `Source, line 95 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L95>`__

.. py:method:: ContainerBase.getObj(name)

   `Source, line 107 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L107>`__

.. py:method:: ContainerBase.getObjNameList()

   `Source, line 113 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L113>`__

.. py:method:: ContainerBase.getType()

   `Source, line 89 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L89>`__

.. py:method:: ContainerBase.printIt(fh, type)

   Parameters with defaults: ``fh``, ``type``

   `Source, line 133 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L133>`__

.. py:method:: ContainerBase.remove(curName)

   Revmove object by name. Return True on success or False otherwise.

   `Source, line 157 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L157>`__

.. py:method:: ContainerBase.rename(curName, newName)

   Change the name of an object in place -

   `Source, line 145 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L145>`__

.. py:method:: ContainerBase.replace(obj)

   Replace an existing object with the input object

   `Source, line 126 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L126>`__

.. py:method:: ContainerBase.setName(name)

   `Source, line 98 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L98>`__

.. py:method:: ContainerBase.setType(type)

   `Source, line 92 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L92>`__

DataCategory
------------

.. py:class:: DataCategory(name, attributeNameList, rowList)

   Methods for creating, accessing, and formatting PDBx cif data categories.

   Base classes: ``DataCategoryBase``

   Parameters with defaults: ``attributeNameList``, ``rowList``

   `Source, line 275 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L275>`__

.. py:method:: DataCategory.append(row)

   `Source, line 414 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L414>`__

.. py:method:: DataCategory.appendAttribute(attributeName)

   `Source, line 418 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L418>`__

.. py:method:: DataCategory.appendAttributeExtendRows(attributeName)

   `Source, line 433 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L433>`__

.. py:method:: DataCategory.dumpIt(fh)

   Parameters with defaults: ``fh``

   `Source, line 592 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L592>`__

.. py:method:: DataCategory.getAttributeCount()

   `Source, line 384 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L384>`__

.. py:method:: DataCategory.getAttributeIndex(attributeName)

   `Source, line 393 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L393>`__

.. py:method:: DataCategory.getAttributeLengthMaximumList()

   `Source, line 555 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L555>`__

.. py:method:: DataCategory.getAttributeList()

   `Source, line 381 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L381>`__

.. py:method:: DataCategory.getAttributeListWithOrder()

   `Source, line 387 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L387>`__

.. py:method:: DataCategory.getAttributeValueMaxLengthList(steps)

   Parameters with defaults: ``steps``

   `Source, line 763 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L763>`__

.. py:method:: DataCategory.getCurrentAttribute()

   `Source, line 334 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L334>`__

.. py:method:: DataCategory.getFormatTypeList(steps)

   Parameters with defaults: ``steps``

   `Source, line 771 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L771>`__

.. py:method:: DataCategory.getFormatTypeListX()

   `Source, line 797 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L797>`__

.. py:method:: DataCategory.getFullRow(index)

   Return a full row based on the length of the the attribute list.

   `Source, line 367 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L367>`__

.. py:method:: DataCategory.getIndex(attributeName)

   `Source, line 402 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L402>`__

.. py:method:: DataCategory.getItemNameList()

   `Source, line 408 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L408>`__

.. py:method:: DataCategory.getName()

   `Source, line 378 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L378>`__

.. py:method:: DataCategory.getRow(index)

   `Source, line 347 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L347>`__

.. py:method:: DataCategory.getRowCount()

   `Source, line 344 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L344>`__

.. py:method:: DataCategory.getRowIndex()

   `Source, line 338 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L338>`__

.. py:method:: DataCategory.getRowList()

   `Source, line 341 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L341>`__

.. py:method:: DataCategory.getValue(attributeName, rowIndex)

   Parameters with defaults: ``attributeName``, ``rowIndex``

   `Source, line 452 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L452>`__

.. py:method:: DataCategory.getValueFormatted(attributeName, rowIndex)

   Parameters with defaults: ``attributeName``, ``rowIndex``

   `Source, line 735 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L735>`__

.. py:method:: DataCategory.getValueFormattedByIndex(attributeIndex, rowIndex)

   `Source, line 756 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L756>`__

.. py:method:: DataCategory.hasAttribute(attributeName)

   `Source, line 399 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L399>`__

.. py:method:: DataCategory.invokeAttributeMethod(attributeName, type, method, db)

   `Source, line 530 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L530>`__

.. py:method:: DataCategory.invokeCategoryMethod(type, method, db)

   `Source, line 551 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L551>`__

.. py:method:: DataCategory.printIt(fh)

   Parameters with defaults: ``fh``

   `Source, line 574 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L574>`__

.. py:method:: DataCategory.removeRow(index)

   `Source, line 353 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L353>`__

.. py:method:: DataCategory.renameAttribute(curAttributeName, newAttributeName)

   Change the name of an attribute in place -

   `Source, line 562 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L562>`__

.. py:method:: DataCategory.replaceSubstring(oldValue, newValue, attributeName)

   `Source, line 518 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L518>`__

.. py:method:: DataCategory.replaceValue(oldValue, newValue, attributeName)

   `Source, line 507 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L507>`__

.. py:method:: DataCategory.setValue(value, attributeName, rowIndex)

   Parameters with defaults: ``attributeName``, ``rowIndex``

   `Source, line 469 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L469>`__

DataCategoryBase
----------------

.. py:class:: DataCategoryBase(name, attributeNameList, rowList)

   Base object definition for a data category -

   Base classes: ``object``

   Parameters with defaults: ``attributeNameList``, ``rowList``

   `Source, line 230 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L230>`__

.. py:method:: DataCategoryBase.get()

   `Source, line 270 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L270>`__

.. py:method:: DataCategoryBase.setAttributeNameList(attributeNameList)

   `Source, line 263 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L263>`__

.. py:method:: DataCategoryBase.setName(name)

   `Source, line 267 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L267>`__

.. py:method:: DataCategoryBase.setRowList(rowList)

   `Source, line 260 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L260>`__

DataContainer
-------------

.. py:class:: DataContainer(name)

   Container class for DataCategory objects.

   Base classes: ``ContainerBase``

   `Source, line 210 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L210>`__

.. py:method:: DataContainer.getGlobal()

   `Source, line 225 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L225>`__

.. py:method:: DataContainer.invokeDataBlockMethod(type, method, db)

   `Source, line 218 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L218>`__

.. py:method:: DataContainer.setGlobal()

   `Source, line 222 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L222>`__

DefinitionContainer
-------------------

.. py:class:: DefinitionContainer(name)

   Base classes: ``ContainerBase``

   `Source, line 174 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L174>`__

.. py:method:: DefinitionContainer.isAttribute()

   `Source, line 184 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L184>`__

.. py:method:: DefinitionContainer.isCategory()

   `Source, line 179 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L179>`__

.. py:method:: DefinitionContainer.printIt(fh, type)

   Parameters with defaults: ``fh``, ``type``

   `Source, line 190 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/input_prep/pdbx/reader/PdbxContainers.py#L190>`__
