from typing import Literal

from pydantic import BaseModel, Field


class ActionItem(BaseModel):
    """A specific follow-up action extracted from unstructured text."""

    owner: str = Field(
        description="The person, team, or role responsible for the action."
    )
    task: str = Field(
        description="The concrete action that should be completed."
    )
    due_date: str = Field(
        description="The due date if mentioned, otherwise 'not specified'."
    )


class ExtractedRecord(BaseModel):
    """Structured record extracted from an unstructured business message."""

    source_type: Literal[
        "support_ticket",
        "sales_note",
        "incident_report",
        "customer_message",
        "general_business_note",
    ] = Field(description="The type of source text.")

    summary: str = Field(description="A concise business summary of the input.")
    customer_name: str = Field(
        description="Customer or account name if present, otherwise 'not specified'."
    )
    category: str = Field(description="Main category of the request or issue.")
    priority: Literal["low", "medium", "high", "critical"] = Field(
        description="Operational priority."
    )
    sentiment: Literal["negative", "neutral", "positive", "mixed"] = Field(
        description="Overall sentiment."
    )
    risk_level: Literal["low", "medium", "high"] = Field(
        description="Business or operational risk level."
    )
    contains_sensitive_data: bool = Field(
        description="Whether the text appears to include secrets, credentials, payment data, or personal identity data."
    )
    action_items: list[ActionItem] = Field(
        description="Follow-up actions extracted from the text."
    )
    recommended_next_step: str = Field(
        description="Best next step for the business, support, sales, or operations team."
    )


class ExtractionRequest(BaseModel):
    text: str = Field(
        min_length=10,
        description="Unstructured text to extract structured data from.",
    )


class ExtractionResponse(BaseModel):
    extracted_record: ExtractedRecord