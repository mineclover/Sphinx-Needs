Need 시각화: 테이블과 리스트
================================

``needtable`` 지시어를 사용하면 문서에 정의된 need들을 표 형태로 시각화할 수 있습니다.

모든 Need 목록
----------------

다음은 이 문서에 존재하는 모든 need의 목록입니다.

.. needtable::

'open' 상태인 Need 목록
--------------------------

``:filter:`` 옵션을 사용하여 ``status`` 가 "open" 인 need만 필터링합니다.

.. needtable::
   :filter: status == "open"

'spec' 유형인 Need 목록
--------------------------

``:filter:`` 옵션을 사용하여 ``type`` 이 "spec" 인 need만 필터링합니다.

.. needtable::
   :filter: type == "spec"

Need 통계: 원그래프
--------------------

``needpie`` 는 각 줄에 명시된 필터 조건에 따라 need의 개수를 집계하여 원그래프를 생성합니다.

.. needpie:: Need 상태 분포
   :labels: open, in_progress, planned, new
   :legend:

   status == "open"
   status == "in_progress"
   status == "planned"
   status == "new"

Need 목록: 리스트
------------------

`needlist` 지시어를 사용하면 need들을 목록 형태로 표시할 수 있습니다.
`needtable`과 마찬가지로 `:filter:` 옵션을 사용할 수 있습니다.

모든 Need 리스트
^^^^^^^^^^^^^^^^

.. needlist::

'req' 유형 Need 리스트
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. admonition:: 팁: 제목 밑줄 길이 경고 해결 (한글)

   한글과 같은 멀티바이트 문자를 사용하는 제목의 경우, Sphinx/Docutils가 시각적 길이를 다르게 계산하여 "Title underline too short" 경고가 발생할 수 있습니다.
   이 경우, 밑줄(`^` 또는 `=`)의 길이를 제목의 문자 수보다 훨씬 길게 (예: 제목 문자 수의 2배 이상) 늘려주면 경고가 해결됩니다.

.. needlist::
   :filter: type == "req"

Need 통계: 유형별 원그래프
--------------------------

`needpie`를 사용하여 `type` 별 need의 분포를 보여주는 예제입니다.

.. needpie:: Need 유형 분포
   :labels: Requirement, Specification, Implementation, Test Case, User Story
   :legend:

   type == "req"
   type == "spec"
   type == "impl"
   type == "test"
   type == "story"