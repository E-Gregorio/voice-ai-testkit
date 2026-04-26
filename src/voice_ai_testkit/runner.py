"""Async stress runner."""

from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass, field

from .providers import Provider, ProviderResponse


@dataclass
class StressResult:
    responses: list[ProviderResponse] = field(default_factory=list)
    elapsed_s: float = 0.0

    @property
    def success_count(self) -> int:
        return sum(1 for r in self.responses if r.success)

    @property
    def fail_count(self) -> int:
        return sum(1 for r in self.responses if not r.success)

    @property
    def latencies_ms(self) -> list[float]:
        return [r.latency_ms for r in self.responses if r.success]


async def run_stress(
    provider: Provider,
    total_requests: int,
    concurrent: int,
    payload: str = "Hola, esto es una prueba de carga.",
    on_progress=None,
) -> StressResult:
    """Run `total_requests` calls with at most `concurrent` in flight at once."""
    sem = asyncio.Semaphore(concurrent)
    result = StressResult()
    completed = 0
    completed_lock = asyncio.Lock()

    async def one_call():
        nonlocal completed
        async with sem:
            r = await provider.send_message(payload)
        result.responses.append(r)
        async with completed_lock:
            completed += 1
            if on_progress:
                on_progress(completed, total_requests)

    start = time.perf_counter()
    await asyncio.gather(*(one_call() for _ in range(total_requests)))
    result.elapsed_s = time.perf_counter() - start
    return result
