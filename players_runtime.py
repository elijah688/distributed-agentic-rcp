from autogen_core import AgentId, DefaultTopicId
import asyncio
from src.players.players import (
    PlayerOne,
    PlayerTwo,
    PlayerOneMessage,
    PlayerTwoMEssage,
)

from autogen_ext.runtimes.grpc import GrpcWorkerAgentRuntime


async def main():
    runtime = GrpcWorkerAgentRuntime(host_address="0.0.0.0:50051")
    await runtime.start()

    await asyncio.gather(
        PlayerOne.register(runtime, "p1", lambda: PlayerOne("p1")),
        PlayerTwo.register(runtime, "p2", lambda: PlayerTwo("p2")),
    )

    res_p1, res_p2 = await asyncio.gather(
        runtime.send_message(PlayerOneMessage(content=""), AgentId("p1", "p1")),
        runtime.send_message(PlayerTwoMEssage(content=""), AgentId("p2", "p2")),
    )

    await asyncio.gather(
        runtime.publish_message(res_p1, topic_id=DefaultTopicId()),
        runtime.publish_message(res_p2, topic_id=DefaultTopicId()),
    )

    await runtime.stop_when_signal()


if __name__ == "__main__":
    asyncio.run(main())
