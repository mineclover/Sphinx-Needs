Need 템플릿
===========

``:template:`` 옵션을 사용하면 need 데이터를 Jinja2 템플릿을 통해 사용자 정의 형식으로 표시할 수 있습니다.
템플릿 파일은 `docs/needs_templates` 디렉터리에 저장됩니다.

아래 need는 `my_req_template.rst` 템플릿을 사용하여 출력됩니다.

.. req:: 템플릿 적용된 요구사항
   :id: TPL_001
   :status: in_progress
   :template: my_req_template