"""Request/response schemas of the contract RAG service (Pydantic v2).

These schemas are PROPOSED (mock) versions (B6, B11.1), pending the joint
schema meeting with Engineers 1 and 3. Field names may change after it.
"""

import re
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator, model_validator

from rag_service.app.config import CATEGORIES

SearchMode = Literal["hybrid", "vector", "keyword"]
DiscrepancyStatus = Literal[
    "supported_by_clause",
    "contradicted_by_clause",
    "no_relevant_clause",
    "ambiguous",
]

_SAMPLE_REF_RE = re.compile(r"^[A-Za-z0-9_-]+\.txt$")
_MINIO_REF_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9/_.-]*\.(pdf|txt)$")


def _not_blank(value: str) -> str:
    if not value.strip():
        raise ValueError("must not be blank")
    return value


class Citation(BaseModel):
    clause_number: str = Field(description="Clause number cited, e.g. '5.1'.")
    page: int = Field(ge=1, description="1-based page number of the cited text.")
    quote: str = Field(
        min_length=1, description="Exact supporting quote taken from the clause."
    )
    chunk_id: Optional[str] = Field(
        default=None,
        description="Identifier of the cited chunk. Always set by /ask, optional for /analyze.",
    )
    final_score: Optional[float] = Field(
        default=None, ge=0.0, le=1.0, description="Final relevance score in [0, 1]."
    )

    _quote_not_blank = field_validator("quote")(_not_blank)


class ClauseOut(BaseModel):
    clause_number: str = Field(description="Clause number, e.g. '5.1'.")
    title: Optional[str] = Field(description="Clause title, if one was detected.")
    text: str = Field(description="Full clause text.")
    page_start: int = Field(ge=1, description="First page of the clause (1-based).")
    page_end: int = Field(ge=1, description="Last page of the clause (1-based).")
    categories: list[str] = Field(description="Clause categories (multi-label).")
    parent_clause: Optional[str] = Field(
        default=None, description="Number of the parent clause, if any."
    )
    chunk_id: Optional[str] = Field(
        default=None, description="Identifier of the chunk derived from this clause."
    )
    chunk_index: Optional[int] = Field(
        default=None, description="Index of the chunk within the contract."
    )


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, description="Search query text.")
    top_k: int = Field(
        default=5, ge=1, le=50, description="Number of chunks to return (1 to 50)."
    )
    categories: Optional[list[str]] = Field(
        default=None,
        description="Optional category filter; each value must be a known category.",
    )
    mode: SearchMode = Field(
        default="hybrid", description="Retrieval mode: hybrid, vector or keyword."
    )

    _query_not_blank = field_validator("query")(_not_blank)

    @field_validator("categories")
    @classmethod
    def _check_categories(cls, value: Optional[list[str]]) -> Optional[list[str]]:
        if value is None:
            return value
        unknown = [c for c in value if c not in CATEGORIES]
        if unknown:
            raise ValueError(
                f"unknown categories {unknown}; allowed: {CATEGORIES}"
            )
        return value


class RankedChunk(BaseModel):
    chunk_id: str = Field(description="Chunk identifier.")
    clause_number: str = Field(description="Clause number of the chunk.")
    page: int = Field(ge=1, description="1-based page of the chunk.")
    text: str = Field(description="Chunk text.")
    vector_score: float = Field(ge=0.0, le=1.0, description="Vector channel score in [0, 1].")
    keyword_score: float = Field(ge=0.0, le=1.0, description="Keyword channel score in [0, 1].")
    final_score: float = Field(ge=0.0, le=1.0, description="Final fused score in [0, 1].")


class SearchResponse(BaseModel):
    contract_id: str = Field(description="Contract identifier.")
    mode: SearchMode = Field(description="Retrieval mode that was used.")
    results: list[RankedChunk] = Field(description="Ranked chunks, best first.")
    evidence_found: bool = Field(
        description="False when no chunk reaches the relevance threshold."
    )


class AskRequest(BaseModel):
    question: str = Field(min_length=1, description="Question about the contract.")
    top_k: Optional[int] = Field(
        default=None,
        ge=1,
        le=50,
        description="Number of chunks to retrieve (1 to 50); service default if omitted.",
    )

    _question_not_blank = field_validator("question")(_not_blank)


class ModelInfo(BaseModel):
    embedding: str = Field(description="Embedding model name and version used.")
    llm: str = Field(description="LLM label used.")
    retrieval_config: str = Field(description="Retrieval configuration version.")


class AskResponse(BaseModel):
    contract_id: str = Field(description="Contract identifier.")
    question: str = Field(description="The question that was asked.")
    answer: str = Field(description="Grounded answer, or a statement that no evidence was found.")
    evidence_found: bool = Field(description="Whether supporting evidence was found.")
    confidence: float = Field(ge=0.0, le=1.0, description="Answer confidence in [0, 1].")
    citations: list[Citation] = Field(description="Verified citations supporting the answer.")
    limitations: str = Field(description="Reservations, e.g. human validation required.")
    model_info: ModelInfo = Field(description="Models and configuration used.")


class Discrepancy(BaseModel):
    discrepancy_id: str = Field(description="Discrepancy identifier, e.g. 'D-001'.")
    type: str = Field(description="Discrepancy type, e.g. 'price_variance'.")
    description: str = Field(description="Description of the discrepancy.")
    supplier_id: Optional[str] = Field(default=None, description="Supplier identifier.")


class AnalysisItem(BaseModel):
    discrepancy_id: str = Field(description="Identifier of the analyzed discrepancy.")
    type: str = Field(description="Discrepancy type.")
    status: DiscrepancyStatus = Field(description="Outcome of the clause analysis.")
    extracted_parameters: dict = Field(
        description="Parameters extracted from clauses (rates, caps, periods); never computed amounts."
    )
    citations: list[Citation] = Field(description="Clauses supporting the analysis.")
    reasoning_summary: str = Field(description="Prudent summary of the reasoning.")
    missing_evidence: list[str] = Field(
        description="Contractual evidence that could not be found."
    )
    human_validation_required: bool = Field(
        default=True, description="Always true: a human must validate the interpretation."
    )


class AnalyzeRequest(BaseModel):
    discrepancies: list[Discrepancy] = Field(
        min_length=1, description="Discrepancies to analyze against the contract."
    )
    supplier_id: Optional[str] = Field(default=None, description="Supplier identifier.")


class AnalyzeResponse(BaseModel):
    contract_id: str = Field(description="Contract identifier.")
    items: list[AnalysisItem] = Field(description="One analysis item per discrepancy.")


class IngestRequest(BaseModel):
    source_type: Literal["sample", "minio"] = Field(
        description="Where the contract comes from: bundled sample or MinIO object."
    )
    source_ref: str = Field(
        description="Bare sample file name ('sample') or MinIO object key ('minio')."
    )
    supplier_id: Optional[str] = Field(default=None, description="Supplier identifier.")
    language: Optional[Literal["fr", "en"]] = Field(
        default=None, description="Contract language, used for full-text configuration."
    )

    @staticmethod
    def _validate_ref(source_type: str, ref: str) -> None:
        if source_type == "sample":
            if not _SAMPLE_REF_RE.fullmatch(ref):
                raise ValueError(
                    "sample source_ref must be a bare file name matching ^[A-Za-z0-9_-]+\\.txt$"
                )
        else:
            if (
                ref.startswith("/")
                or not _MINIO_REF_RE.fullmatch(ref)
                or any(seg in ("", ".", "..") for seg in ref.split("/"))
            ):
                raise ValueError(
                    "minio source_ref must be an object key matching "
                    "^[A-Za-z0-9][A-Za-z0-9/_.-]*\\.(pdf|txt)$ without '..' segments"
                )

    @model_validator(mode="after")
    def _check_source_ref(self) -> "IngestRequest":
        self._validate_ref(self.source_type, self.source_ref)
        return self


class IngestResponse(BaseModel):
    contract_id: str = Field(description="Contract identifier.")
    task_id: str = Field(description="Asynchronous ingestion task identifier.")
    status: str = Field(description="Task status.")
    chunks_indexed: Optional[int] = Field(
        default=None, description="Number of chunks indexed, once known."
    )


class DeleteResponse(BaseModel):
    contract_id: str = Field(description="Contract identifier.")
    deleted_chunks: int = Field(description="Number of chunks removed from the index.")
