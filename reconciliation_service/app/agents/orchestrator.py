"""E3-S4-01 — Deterministic state-machine orchestrator with optional Semantic Kernel registration."""

from __future__ import annotations

import time
from typing import Any, Protocol

from reconciliation_service.app.agents.state import AgentTraceEntry, AuditState


class AgentStep(Protocol):
    """Contract implemented by each agent in the audit pipeline (A1-A4)."""

    name: str

    def run(self, state: AuditState) -> AuditState: ...


class AuditOrchestrator:
    """Deterministic state-machine orchestrator (A1 -> A2 -> [A3] -> A4)
    with conditional routing, fault isolation, per-step timing, and optional SK registration.
    """

    def __init__(
        self,
        steps: list[AgentStep],
        kernel: Any | None = None,
        sk_plugins: dict[str, Any] | None = None,
    ) -> None:
        self.steps = list(steps)
        self.kernel = kernel
        if self.kernel is not None and sk_plugins:
            for name, plugin in sk_plugins.items():
                self.kernel.add_plugin(plugin, plugin_name=name)

    def run(self, state: AuditState) -> AuditState:
        current = state
        for step in self.steps:
            if hasattr(step, "should_run") and not step.should_run(current):
                current.trace.append(
                    AgentTraceEntry(
                        agent_name=step.name,
                        status="skipped",
                        summary=f"Skipped {step.name} based on AuditState",
                        duration_ms=0.0,
                    )
                )
                continue

            t0 = time.perf_counter()
            try:
                current = step.run(current)
                elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
                current.human_validation_required = True
                if not current.trace or current.trace[-1].agent_name != step.name:
                    current.trace.append(
                        AgentTraceEntry(
                            agent_name=step.name,
                            status="ok",
                            summary=f"Completed {step.name}",
                            duration_ms=elapsed_ms,
                        )
                    )
                elif current.trace[-1].duration_ms == 0.0:
                    current.trace[-1].duration_ms = elapsed_ms
            except Exception as exc:
                elapsed_ms = round((time.perf_counter() - t0) * 1000, 2)
                current.needs_verification = True
                current.technical_error = f"{step.name}: {exc}"
                current.human_validation_required = True
                current.limitations.append(f"{step.name} failed: {exc}")
                current.trace.append(
                    AgentTraceEntry(
                        agent_name=step.name,
                        status="error",
                        summary=f"{step.name} error: {exc}",
                        duration_ms=elapsed_ms,
                    )
                )
                break
        return current


def create_semantic_kernel_if_available() -> Any | None:
    """Lazily instantiate a Semantic Kernel `Kernel` when the optional package is installed."""
    try:
        from semantic_kernel import Kernel  # type: ignore[import-not-found]
    except ImportError:
        return None
    return Kernel()
