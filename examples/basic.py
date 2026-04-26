"""Programmatic usage example.

Run:
    python examples/basic.py
"""

import asyncio

from voice_ai_testkit.metrics import build_report
from voice_ai_testkit.providers import MockProvider
from voice_ai_testkit.runner import run_stress


async def main() -> None:
    provider = MockProvider(mean_ms=180, stdev_ms=50, fail_rate=0.05)
    result = await run_stress(
        provider=provider,
        total_requests=30,
        concurrent=8,
    )
    report = build_report(result.latencies_ms)

    print(f"Total:    {len(result.responses)}")
    print(f"Success:  {result.success_count}")
    print(f"Errors:   {result.fail_count}")
    print(f"Elapsed:  {result.elapsed_s:.2f}s")
    print(f"p50:      {report.p50:.0f} ms")
    print(f"p90:      {report.p90:.0f} ms")
    print(f"p99:      {report.p99:.0f} ms")


if __name__ == "__main__":
    asyncio.run(main())
