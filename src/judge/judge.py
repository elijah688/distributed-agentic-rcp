from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core import (
    MessageContext,
    RoutedAgent,
    message_handler,
    default_subscription,
)
from autogen_agentchat.base import Response
from dataclasses import dataclass
from src.players.players import PlayerOneMessage, PlayerTwoMEssage


@dataclass
class JudgeMessage:
    content: str


judge_instruction = "you're judging a rock, paper, sciscors contest, you'll be given player 1 and player 2's choices, you need to say which player won and why"


def j_with_p1_p2(p1, p2) -> str:
    return f"{judge_instruction}\n Player 1 picked: {p1} \n Player 2 picked{p2}"


@default_subscription
class Judge(RoutedAgent):
    p1: str | None = None
    p2: str | None = None

    def __init__(self, name: str) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o")
        self._delegate = AssistantAgent(name, model_client=model_client)

    @message_handler
    async def on_p1_message(
        self, message: PlayerOneMessage, ctx: MessageContext
    ) -> None:
        self.p1 = message.content

    @message_handler
    async def on_p2_message(
        self, message: PlayerTwoMEssage, ctx: MessageContext
    ) -> None:
        self.p2 = message.content

    @message_handler
    async def res(self, message: JudgeMessage, ctx: MessageContext) -> None:
        print("P1", self.p1)
        print("P2", self.p2)
        res = "I need 2 players"
        if self.p1 and self.p2:
            x: Response = await self._delegate.on_messages(
                [TextMessage(content=j_with_p1_p2(self.p1, self.p2), source="user")],
                ctx.cancellation_token,
            )
            self.p1 = None
            self.p2 = None
            res = x.chat_message.to_text()

        print(res)
