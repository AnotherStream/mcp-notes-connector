"""
型定義

プロジェクト全体で使用される型定義を提供します。
"""

from typing import TypedDict


class Notebook(TypedDict):
    """Notebook object."""

    guid: str
    name: str
    stack: str | None
    default_notebook: bool | None


class Note(TypedDict):
    """Note object."""

    guid: str
    title: str
    content: str
    notebook_guid: str
    tags: list[str] | None
    created: int
    updated: int


class SearchResult(TypedDict):
    """Search result object."""

    notes: list[Note]
    total_notes: int
