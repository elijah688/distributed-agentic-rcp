from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.base import Response
from dataclasses import dataclass
from autogen_core import (
    MessageContext,
    RoutedAgent,
    message_handler,
)

import random


choices = ["rock", "paper", "scissors"]


def random_choice() -> str:
    return random.choice(choices)


@dataclass
class PlayerOneMessage:
    content: str


class PlayerOne(RoutedAgent):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o")
        self._delegate = AssistantAgent(name, model_client=model_client)

    @message_handler
    async def handle_my_message_type(
        self, message: PlayerOneMessage, ctx: MessageContext
    ) -> PlayerOneMessage:
        return PlayerOneMessage(content=random_choice())


@dataclass
class PlayerTwoMEssage:
    content: str


class PlayerTwo(RoutedAgent):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o")
        self._delegate = AssistantAgent(name, model_client=model_client)

    @message_handler
    async def handle_my_message_type(
        self, message: PlayerTwoMEssage, ctx: MessageContext
    ) -> PlayerTwoMEssage:
        return PlayerTwoMEssage(content=random_choice())
