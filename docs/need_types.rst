Need 유형
=========

Sphinx-Needs는 다양한 유형의 need를 미리 정의하고 있으며, 사용자가 직접 정의할 수도 있습니다.
여기서는 몇 가지 기본 유형을 살펴보겠습니다.

.. spec:: 사용자 인증 기능
   :id: SPEC_001
   :status: open

   사용자는 아이디와 비밀번호를 사용하여 시스템에 로그인할 수 있어야 합니다.

.. impl:: 로그인 API 구현
   :id: IMPL_001
   :status: in_progress
   :links: SPEC_001

   사용자 인증을 위한 RESTful API를 구현합니다.

.. test:: 로그인 API 테스트
   :id: TEST_001
   :status: planned
   :links: IMPL_001

   로그인 API가 정확한 사용자 정보에 대해서만 성공적으로 응답하는지 테스트합니다.
