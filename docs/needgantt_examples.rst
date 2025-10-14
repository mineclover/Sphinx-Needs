Need 간트 차트
==============

`needgantt` 지시어는 need의 `start_date`와 `end_date` 옵션을 사용하여 간트 차트를 생성합니다.

아래 need들은 간트 차트 생성을 위한 예제입니다.

.. req:: 프로젝트 계획 수립
   :id: GANTT_001
   :start_date: 2025-10-01
   :end_date: 2025-10-05
   :duration: 5
   :status: done

.. spec:: 요구사항 분석
   :id: GANTT_002
   :start_date: 2025-10-06
   :end_date: 2025-10-10
   :duration: 5
   :status: in_progress

.. impl:: 시스템 설계
   :id: GANTT_003
   :start_date: 2025-10-08
   :end_date: 2025-10-15
   :duration: 8
   :status: open

.. test:: 테스트 계획
   :id: GANTT_004
   :start_date: 2025-10-12
   :end_date: 2025-10-14
   :duration: 3
   :status: planned

간트 차트
---------

.. needgantt:: 프로젝트 진행 상황
   :filter: id.startswith("GANTT_")