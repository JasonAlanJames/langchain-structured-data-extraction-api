from langchain_openai import ChatOpenAI

from app.config import settings
from app.schemas import ActionItem, ExtractedRecord


EXTRACTION_SYSTEM_PROMPT = """
You are an enterprise data extraction assistant.

Your job is to transform unstructured business text into a validated structured record.

Rules:
- Extract only what is supported by the input text.
- If a field is not available, use "not specified" for string fields.
- Do not invent customer names, dates, owners, or facts.
- Classify priority based on urgency, business impact, and operational risk.
- Mark contains_sensitive_data as true if the text appears to include passwords, API keys, tokens, private credentials, payment data, private personal data, or identity data.
- Keep the summary concise and business-focused.
"""


SENSITIVE_TERMS = (
    "api key",
    "apikey",
    "password",
    "token",
    "secret",
    "ssn",
    "social security",
    "credit card",
    "private key",
)


def contains_sensitive_data(text: str) -> bool:
    """Detect obvious sensitive-data indicators for safety checks and tests."""
    normalized = text.lower()
    return any(term in normalized for term in SENSITIVE_TERMS)


def build_fallback_record(text: str) -> ExtractedRecord:
    """
    Build a deterministic fallback record when no API key is available.

    This keeps the demo usable without calling an LLM, while the production path
    still uses LangChain structured output when a real API key is configured.
    """
    normalized = text.lower()

    if "incident" in normalized or "outage" in normalized or "production" in normalized:
        source_type = "incident_report"
    elif "ticket" in normalized or "support" in normalized:
        source_type = "support_ticket"
    elif "sales" in normalized or "opportunity" in normalized or "lead" in normalized:
        source_type = "sales_note"
    elif "customer" in normalized:
        source_type = "customer_message"
    else:
        source_type = "general_business_note"

    if "critical" in normalized or "all users" in normalized or "outage" in normalized:
        priority = "critical"
        risk_level = "high"
    elif "blocked" in normalized or "failing" in normalized or "frustrated" in normalized:
        priority = "high"
        risk_level = "high"
    elif "soon" in normalized or "follow up" in normalized:
        priority = "medium"
        risk_level = "medium"
    else:
        priority = "low"
        risk_level = "low"

    if "frustrated" in normalized or "angry" in normalized or "blocked" in normalized:
        sentiment = "negative"
    elif "happy" in normalized or "satisfied" in normalized:
        sentiment = "positive"
    else:
        sentiment = "neutral"

    customer_name = "not specified"
    if "acme corp" in normalized:
        customer_name = "Acme Corp"
    elif "globex" in normalized:
        customer_name = "Globex"

    owner = "support team"
    if "engineering" in normalized:
        owner = "engineering team"
    elif "sales" in normalized:
        owner = "sales team"

    due_date = "not specified"
    if "today" in normalized:
        due_date = "today"
    elif "tomorrow" in normalized:
        due_date = "tomorrow"

    return ExtractedRecord(
        source_type=source_type,
        summary=text[:220],
        customer_name=customer_name,
        category="business_intake",
        priority=priority,
        sentiment=sentiment,
        risk_level=risk_level,
        contains_sensitive_data=contains_sensitive_data(text),
        action_items=[
            ActionItem(
                owner=owner,
                task="Review the request and complete the next appropriate follow-up action.",
                due_date=due_date,
            )
        ],
        recommended_next_step="Route the structured record to the appropriate business workflow for review.",
    )


def get_extraction_model():
    """Create a LangChain chat model configured for structured output."""
    llm = ChatOpenAI(
        model=settings.model_name,
        temperature=0,
        api_key=settings.openai_api_key,
    )

    return llm.with_structured_output(ExtractedRecord)


def extract_record(text: str) -> ExtractedRecord:
    """Extract a typed structured record from unstructured input text."""
    if not settings.openai_api_key or "your_openai_api_key_here" in settings.openai_api_key:
        return build_fallback_record(text)

    model = get_extraction_model()

    result = model.invoke(
        [
            ("system", EXTRACTION_SYSTEM_PROMPT),
            ("human", text),
        ]
    )

    return result