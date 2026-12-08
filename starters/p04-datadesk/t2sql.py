"""Text to SQL: a question and the schema text in, one checked SELECT out.

The client is created inside to_sql when none is given, so the tests (which pass a fake) need no key.
Settings: GEMINI_API_KEY and CHAT_MODEL from .env (values in the kit's models.md).
"""

from pydantic import BaseModel


class SqlAnswer(BaseModel):
    """The model's reply: the query and one sentence on what it computes."""

    sql: str
    explanation: str


# TODO(task 13): your system instruction (task 13, step 6): PostgreSQL only, one SELECT, only the
# given tables, only the columns asked for, at most 200 rows.
SYSTEM_INSTRUCTION = "Write your system instruction here."

# TODO(task 13): three (question, sql) example pairs that are not gold questions.
EXAMPLES: list[tuple[str, str]] = []


def to_sql(question: str, schema: str, client=None) -> SqlAnswer:
    """Ask CHAT_MODEL for the SQL that answers `question`, given `schema` (from schema_text) and NOTES.

    One client.interactions.create call: model from CHAT_MODEL, SYSTEM_INSTRUCTION (with EXAMPLES),
    input holding the schema text, NOTES and the question, response_format built from
    SqlAnswer.model_json_schema(), and store=False. No temperature, top_p or top_k.
    Returns SqlAnswer.model_validate_json(interaction.output_text); a reply that is not valid JSON
    raises pydantic.ValidationError. `client` defaults to genai.Client(), created here.
    """
    raise NotImplementedError("TODO(task 13): call the Interactions API and validate the reply")
