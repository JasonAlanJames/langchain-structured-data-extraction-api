from app.schemas import ActionItem, ExtractedRecord, ExtractionRequest


def test_extraction_request_schema_accepts_valid_text():
    request = ExtractionRequest(text="Customer Acme Corp has a production outage.")
    assert "Acme" in request.text


def test_action_item_schema():
    action = ActionItem(
        owner="engineering team",
        task="Investigate production login failure.",
        due_date="today",
    )

    assert action.owner == "engineering team"
    assert action.due_date == "today"


def test_extracted_record_schema():
    record = ExtractedRecord(
        source_type="support_ticket",
        summary="Customer reports production login failure.",
        customer_name="Acme Corp",
        category="authentication",
        priority="critical",
        sentiment="negative",
        risk_level="high",
        contains_sensitive_data=False,
        action_items=[
            ActionItem(
                owner="engineering team",
                task="Investigate login failure.",
                due_date="today",
            )
        ],
        recommended_next_step="Escalate to engineering immediately.",
    )

    assert record.priority == "critical"
    assert record.risk_level == "high"
    assert len(record.action_items) == 1