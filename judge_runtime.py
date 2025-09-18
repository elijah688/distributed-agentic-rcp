import asyncio

from src.judge.judge import Judge, JudgeMessage
from autogen_ext.runtimes.grpc import GrpcWorkerAgentRuntime
from autogen_core import DefaultTopicId


async def main():
    runtime = GrpcWorkerAgentRuntime(host_address="localhost:50051")
    await runtime.start()

    await Judge.register(runtime, "judge", lambda: Judge("judge"))

    while True:
        await runtime.publish_message(
            JudgeMessage(content="GO"), topic_id=DefaultTopicId()
        )
        await asyncio.sleep(2)


if __name__ == "__main__":
    asyncio.run(main())
