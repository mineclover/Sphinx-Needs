# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Sphinx-Needs Docs'
copyright = '2025, User'
author = 'User'

version = '1.0'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['sphinx_needs', 'sphinxcontrib.plantuml', 'sphinx_design']

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'ko'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = ['_static']

# -- Sphinx-Needs configuration ----------------------------------------------
needs_types = [
    dict(directive="story", title="User Story", prefix="STORY_", color="#BFD8D2", style="node"),
    dict(directive="req", title="Requirement", prefix="R_", color="#DC143C", style="node"),
    dict(directive="spec", title="Specification", prefix="S_", color="#3498db", style="node"),
    dict(directive="impl", title="Implementation", prefix="I_", color="#2ecc71", style="node"),
    dict(directive="test", title="Test Case", prefix="T_", color="#f1c40f", style="node"),
]

# 플로팅(plotting) 시 사용할 폰트 설정 (needpie 등)
needs_plot_configs = {
    "font": "AppleGothic",
}

# 다이어그램 폰트 설정 (needflow 등)
graphviz_dot_args = [
    '-Gfontname=AppleGothic',
    '-Nfontname=AppleGothic',
    '-Efontname=AppleGothic',
]

# needflow 및 needsequence 다이어그램 백엔드 설정
needs_flow_configs = {
    "graph_backend": "plantuml", # PlantUML 사용
}

plantuml = 'java -jar /Users/junwoobang/project/Sphinx-Needs/docs/utils/plantuml.jar -graphvizdot /opt/homebrew/bin/dot'

# Gantt 차트 설정
needs_gantt_configs = {
    "date_format": "%Y-%m-%d",
}

# 전역 옵션 설정
needs_global_options = {
    "status": {"default": "open"},
}

# 추가 옵션 등록
needs_extra_options = ["start_date", "end_date", "priority", "duration"]

# 사용자 정의 레이아웃 정의
needs_layouts = {
    "my_layout": {
        "grid": "complex", # CSS 그리드 값 대신 지원되는 레이아웃 이름 사용
        "layout": {
            "head": "{type_name} {title} ({id})",
            "meta": "Status: {status} | Priority: {priority} | Links: {links}",
            "content": "{content}"
        },
        "style": "custom-need-layout" # 사용자 정의 CSS 클래스 추가
    }
}
