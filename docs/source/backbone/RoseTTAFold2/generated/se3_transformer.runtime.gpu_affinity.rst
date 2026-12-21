se3_transformer.runtime.gpu_affinity
====================================

.. py:module:: se3_transformer.runtime.gpu_affinity

16 named entries · `Source <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py>`__

Functions
---------

.. py:function:: build_thread_siblings_dict(siblings_list)

   `Source, line 92 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L92>`__

.. py:function:: check_affinities(affinities)

   `Source, line 144 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L144>`__

.. py:function:: get_affinities(nproc_per_node, scope, exclude_unavailable_cores)

   Parameters with defaults: ``exclude_unavailable_cores``

   `Source, line 154 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L154>`__

.. py:function:: get_grouped_affinities(nproc_per_node, exclude_unavailable_cores)

   Parameters with defaults: ``exclude_unavailable_cores``

   `Source, line 170 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L170>`__

.. py:function:: get_thread_siblings_list()

   Returns a list of 2-element integer tuples representing pairs of hyperthreading cores.

   `Source, line 73 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L73>`__

.. py:function:: group_list_by_key(the_list, key)

   `Source, line 101 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L101>`__

.. py:function:: set_affinity(gpu_id, nproc_per_node, *, mode, scope, cores, balanced, min_cores, max_cores)

   The process is assigned with a proper CPU affinity that matches CPU-GPU hardware architecture on a given platform. Usually, setting proper affinity improves and stabilizes the performance of deep learning training workloads.

   Parameters with defaults: ``mode``, ``scope``, ``cores``, ``balanced``, ``min_cores``, ``max_cores``

   `Source, line 398 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L398>`__

.. py:function:: set_all(gpu_id, nproc_per_node, scope, cores, min_cores, max_cores)

   The process is assigned with all available physical CPU cores recommended by pynvml for the GPU with a given id.

   `Source, line 228 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L228>`__

.. py:function:: set_single(gpu_id, nproc_per_node, scope, cores, min_cores, max_cores)

   The process is assigned with the first available physical CPU core from the list of all physical CPU cores recommended by pynvml for the GPU with a given id.

   Parameters with defaults: ``min_cores``, ``max_cores``

   `Source, line 249 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L249>`__

.. py:function:: set_single_unique(gpu_id, nproc_per_node, scope, cores, min_cores, max_cores)

   The process is assigned with a single unique available physical CPU core from the list of all physical CPU cores recommended by pynvml for the GPU with a given id.

   Parameters with defaults: ``min_cores``, ``max_cores``

   `Source, line 272 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L272>`__

.. py:function:: set_unique(gpu_id, nproc_per_node, scope, cores, mode, min_cores, max_cores, balanced)

   The process is assigned with a unique subset of available physical CPU cores from the list of all CPU cores recommended by pynvml for the GPU with a given id.

   Parameters with defaults: ``balanced``

   `Source, line 308 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L308>`__

.. py:function:: ungroup_affinities(affinities, scope, cores, min_cores, max_cores)

   Parameters with defaults: ``min_cores``, ``max_cores``

   `Source, line 109 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L109>`__

Device
------

.. py:class:: Device(device_idx)

   `Source, line 33 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L33>`__

.. py:method:: Device.get_cpu_affinity(scope)

   `Source, line 51 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L51>`__

.. py:method:: Device.get_name()

   `Source, line 45 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L45>`__

.. py:method:: Device.get_uuid()

   `Source, line 48 <https://github.com/iitp-ppi/iitp-RF2/blob/86287641d03cb79963a38c7c5706ef4486a9507b/SE3Transformer/se3_transformer/runtime/gpu_affinity.py#L48>`__
