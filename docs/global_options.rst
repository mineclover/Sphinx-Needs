전역 옵션
==========

`needs_global_options`를 사용하면 `conf.py`에서 모든 need에 적용될 기본값을 설정할 수 있습니다.
이 문서에서는 모든 need의 `status` 기본값을 "open"으로 설정했습니다.

아래 요구사항은 `:status:` 옵션을 명시적으로 설정하지 않았습니다.

.. req:: 상태가 없는 요구사항
   :id: G_REQ_001

결과 확인
----------

``needtable`` 을 통해 ``G_REQ_001`` 의 상태가 전역 설정에 따라 "open"으로 자동 설정된 것을 확인할 수 있습니다.

.. needtable::
   :filter: id == "G_REQ_001"
   :columns: id, title, status