# Sphinx-Needs 프로젝트

이 프로젝트는 [Sphinx-Needs](https://sphinx-needs.readthedocs.io/)를 사용하여 요구사항 및 관련 문서를 관리하는 방법을 보여주는 예제입니다.

## 설치 가이드

프로젝트를 로컬 환경에서 빌드하기 위해 다음 단계를 따르세요.

1.  **가상 환경 생성**:
    프로젝트의 의존성을 관리하기 위해 가상 환경을 생성하는 것을 권장합니다.

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # macOS/Linux
    # .venv\Scripts\activate  # Windows
    ```

2.  **의존성 설치**:
    `requirements.txt` 파일을 사용하여 필요한 라이브러리를 설치합니다.

    ```bash
    pip install -r requirements.txt
    ```

3.  **Graphviz 설치 (macOS)**:
    PlantUML 다이어그램 렌더링을 위해 Graphviz가 필요합니다. macOS에서는 Homebrew를 사용하여 설치할 수 있습니다.

    ```bash
    brew install graphviz
    ```

## 기본 워크플로우

문서를 수정하고 빌드하는 기본적인 과정은 다음과 같습니다.

1.  **문서 수정**:
    *   `docs/` 디렉토리 내의 `.rst` 파일을 수정하여 내용을 변경하거나 새로운 Need를 추가합니다.
    *   예를 들어, `docs/index.rst` 파일을 수정하여 프로젝트의 메인 페이지를 변경할 수 있습니다.

2.  **HTML 빌드**:
    *   터미널에서 `docs/` 디렉토리로 이동합니다.
    *   다음 명령어를 실행하여 문서를 HTML 형식으로 빌드합니다.

    ```bash
    cd docs
    make html
    ```

3.  **결과 확인**:
    *   빌드가 완료되면 `docs/_build/html/` 디렉토리에서 생성된 결과물을 확인할 수 있습니다.
    *   웹 브라우저에서 `docs/_build/html/index.html` 파일을 열어 문서를 확인하세요.

---

### Need 추가 예시

`.rst` 파일에 다음과 같은 형식으로 새로운 요구사항(Need)을 추가할 수 있습니다.

```rst
.. req:: 새로운 기능 요구사항
   :id: REQ_002
   :status: new

   이곳에 요구사항에 대한 상세 내용을 작성합니다.
```
