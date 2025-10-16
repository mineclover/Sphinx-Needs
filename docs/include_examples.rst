Include 지시어 사용 예시
========================

이 문서는 `include` 및 `literalinclude` 지시어의 다양한 사용법을 보여줍니다.

다른 `.rst` 파일 포함
----------------------

.. include:: included_content.rst

일반 텍스트 파일 포함
--------------------

.. include:: included_text.txt

코드 블록 포함 (`literalinclude`)
--------------------------------

`literalinclude` 지시어를 사용하여 소스 코드 파일을 포함하고 구문 강조를 적용할 수 있습니다.

.. literalinclude:: included_code.py
   :language: python
   :linenos:
   :caption: included_code.py

특정 부분만 포함하기
--------------------

`literalinclude`의 `:start-after:` 및 `:end-before:` 옵션을 사용하여 파일의 특정 부분만 포함할 수 있습니다.

.. literalinclude:: included_code.py
   :language: python
   :linenos:
   :start-after: # START_EXAMPLE
   :end-before: # END_EXAMPLE
   :caption: included_code.py (부분 발췌)


심화 예시: `literalinclude` 옵션 활용
------------------------------------

`literalinclude`는 다양한 옵션을 제공하여 코드 포함 방식을 세밀하게 제어할 수 있습니다.

특정 줄만 포함하기 (`:lines:`)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

파일의 특정 줄 범위만 포함할 수 있습니다.

.. literalinclude:: included_code.py
   :language: python
   :lines: 1-3
   :caption: included_code.py (1-3줄)

줄 번호 없이 포함하기 (`:linenos: false`)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

줄 번호를 표시하지 않고 코드를 포함할 수 있습니다.

.. literalinclude:: included_code.py
   :linenos: false

특정 파이썬 객체만 포함하기 (`:pyobject:`)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

파이썬 파일에서 특정 함수나 클래스 정의만 포함할 수 있습니다.

.. literalinclude:: included_code.py
   :language: python
   :pyobject: MyClass
   :caption: included_code.py (MyClass)