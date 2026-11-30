
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Question about Amazon products",
    )

    # top_k: int = Field(
    #     default=5,
    #     ge=1,
    #     le=10,
    #     description="Number of products to retrieve",
    # )

    # chat_history: list[dict] = Field(
    #     default_factory=list,
    #     description="Previous conversation messages",
    # )
