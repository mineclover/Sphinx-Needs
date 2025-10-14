Need 시각화: 다이어그램
========================

`needflow` 지시어는 need 간의 연결 관계를 자동으로 분석하여 순서도 형태의 다이어그램으로 보여줍니다.

.. needflow:: SPEC_001

Need 시퀀스 다이어그램
----------------------

``needsequence`` 지시어는 need 간의 상호작용을 시퀀스 다이어그램 형태로 보여줍니다.
``needflow`` 와 유사하게 need ID를 인자로 받아 해당 need와 연결된 need들을 분석하여 다이어그램을 생성합니다.

.. needsequence::
   :start: S_PROFILE_PAGE