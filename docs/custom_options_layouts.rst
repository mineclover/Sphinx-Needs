사용자 정의 옵션 및 레이아웃
=============================

``needs_extra_options`` 를 사용하여 need에 새로운 옵션을 추가할 수 있으며,
``needs_layouts`` 를 사용하여 need가 문서에 표시되는 방식을 완전히 제어할 수 있습니다.

아래 need는 ``priority`` 옵션을 사용하고, ``conf.py`` 에 정의된 ``my_layout`` 을 적용합니다.

.. req:: 사용자 정의 레이아웃 적용
   :id: CUST_001
   :priority: High
   :status: in_progress
   :layout: my_layout

   이것은 사용자 정의 ``priority`` 옵션과 ``my_layout`` 을 사용하여 표시되는 need입니다.