외부 Need 가져오기
===================

`needimport` 지시어를 사용하면 다른 `.rst` 파일이나 외부 소스에서 need들을 가져올 수 있습니다.

아래 `needimport`는 `needs_data.json` 파일에 정의된 need들을 가져옵니다.

.. needimport:: needs_data.json

가져온 Need 목록
-----------------

아래 `needtable`은 `needs_data.json`에서 가져온 need들을 보여줍니다.

.. needtable::
   :filter: id.startswith("EXT_")
   :columns: id, title, status