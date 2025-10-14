다양한 Need 유형 및 링크 예제
================================

이 문서에서는 ``conf.py`` 에 정의된 모든 Need 유형의 예시와 여러 Need를 연결하는 방법을 보여줍니다.

모든 Need 유형 샘플
--------------------

아래는 현재 프로젝트에 정의된 모든 Need 유형의 기본 예제입니다.

.. story:: 사용자 프로필 조회
   :id: STORY_001
   :status: done

   사용자는 자신의 프로필 정보를 조회할 수 있다.

.. req:: 프로필 이미지 표시
   :id: R_PROFILE_IMG
   :status: open

   프로필 페이지에 사용자의 프로필 이미지를 표시해야 한다.

.. impl:: 이미지 렌더링 함수
   :id: I_RENDER_IMG
   :status: in_progress

   사용자 프로필 이미지를 가져와 웹 페이지에 렌더링하는 함수를 구현한다.

.. test:: 프로필 이미지 테스트
   :id: T_PROFILE_IMG
   :status: planned

   프로필 이미지가 정상적으로 표시되는지 확인하는 테스트 케이스.

여러 Need에 연결하기
--------------------

하나의 Need는 ``:links:`` 옵션을 사용하여 여러 다른 Need에 연결될 수 있습니다.
각 Need의 ID를 쉼표(`,`)로 구분하여 나열합니다.

아래의 Specification은 위에서 정의한 여러 Need들을 연결하는 예시입니다。

.. spec:: 사용자 프로필 페이지 사양
   :id: S_PROFILE_PAGE
   :status: open
   :links: STORY_001, R_PROFILE_IMG, I_RENDER_IMG, T_PROFILE_IMG

   사용자 프로필 페이지의 전체 사양입니다.

   - 사용자 스토리(STORY_001)를 만족해야 합니다.
   - 프로필 이미지 요구사항(R_PROFILE_IMG)을 포함합니다.
   - 이미지 렌더링 구현(I_RENDER_IMG)을 참조합니다.
   - 관련 테스트 케이스(T_PROFILE_IMG)와 연결됩니다.
