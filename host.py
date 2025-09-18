from autogen_core import AgentId
import asyncio

from autogen_ext.runtimes.grpc import GrpcWorkerAgentRuntime, GrpcWorkerAgentRuntimeHost


async def main():
    host = GrpcWorkerAgentRuntimeHost(address="0.0.0.0:50051")
    host.start()

    await host.stop_when_signal()


if __name__ == "__main__":
    asyncio.run(main())
