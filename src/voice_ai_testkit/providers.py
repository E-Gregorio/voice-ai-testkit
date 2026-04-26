"""Voice AI provider abstractions.

Each provider exposes an async `send_message(text)` returning a ProviderResponse.
This lets the runner stay agnostic of the underlying API.
"""

from __future__ import annotations

import asyncio
import os
import random
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class ProviderResponse:
    text: str
    latency_ms: float
    success: bool
    error: Optional[str] = None


class Provider(ABC):
    name: str = "base"

    @abstractmethod
    async def send_message(self, text: str) -> ProviderResponse:
        ...


class MockProvider(Provider):
    """Simulates a Voice AI agent with gaussian-ish latency.

    Use this for offline demos and CI runs where you don't want to hit a real API.
    """

    name = "mock"

    def __init__(self, mean_ms: float = 200.0, stdev_ms: float = 60.0,
                 fail_rate: float = 0.0) -> None:
        self.mean_ms = mean_ms
        self.stdev_ms = stdev_ms
        self.fail_rate = fail_rate

    async def send_message(self, text: str) -> ProviderResponse:
        start = time.perf_counter()
        delay = max(20.0, random.gauss(self.mean_ms, self.stdev_ms))
        await asyncio.sleep(delay / 1000.0)
        latency = (time.perf_counter() - start) * 1000.0

        if random.random() < self.fail_rate:
            return ProviderResponse(
                text="", latency_ms=latency, success=False, error="mock-failure"
            )
        return ProviderResponse(
            text=f"[mock-reply to: {text[:40]}]",
            latency_ms=latency,
            success=True,
        )


class ElevenLabsProvider(Provider):
    """ElevenLabs Conversational AI provider.

    Requires:
      - ELEVENLABS_API_KEY env var
      - agent_id of a configured ElevenLabs Conversational AI agent
    """

    name = "elevenlabs"

    def __init__(self, agent_id: str, api_key: Optional[str] = None) -> None:
        self.agent_id = agent_id
        self.api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
        if not self.api_key:
            raise RuntimeError(
                "ELEVENLABS_API_KEY no esta seteado. "
                "Exportalo o pasa api_key al constructor."
            )

    async def send_message(self, text: str) -> ProviderResponse:
        # NOTA: este metodo es un esqueleto. La integracion real depende de la
        # API de ElevenLabs Conversational AI, que evoluciona rapido. Cuando
        # tengamos acceso a un agent real, completamos aqui usando el SDK
        # oficial (`from elevenlabs.client import ElevenLabs`).
        start = time.perf_counter()
        try:
            # Placeholder hasta implementacion real:
            await asyncio.sleep(0.150)
            latency = (time.perf_counter() - start) * 1000.0
            return ProviderResponse(
                text="[elevenlabs-placeholder]",
                latency_ms=latency,
                success=True,
            )
        except Exception as exc:
            latency = (time.perf_counter() - start) * 1000.0
            return ProviderResponse(
                text="", latency_ms=latency, success=False, error=str(exc)
            )


def build_provider(name: str, **kwargs) -> Provider:
    name = name.lower()
    if name == "mock":
        return MockProvider()
    if name == "elevenlabs":
        agent_id = kwargs.get("agent_id")
        if not agent_id:
            raise ValueError("elevenlabs provider requires --agent-id")
        return ElevenLabsProvider(agent_id=agent_id)
    raise ValueError(f"Unknown provider: {name}")
