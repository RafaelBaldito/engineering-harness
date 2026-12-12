# Evidence-driven research method

## Investigation order
1. Identify task boundaries and trusted instructions. Inspect repository root, manifests, architecture documents and existing tests relevant to the request.
2. Locate symbols and entry points. Trace callers, callees, adapters, persistence and error handling. Use targeted searches rather than loading all files.
3. Compare similar implementations and tests; distinguish intended patterns from existing policy violations.
4. Locate external boundaries, permissions, ownership, version constraints and operational assumptions. Check primary documentation only when it resolves a material unknown; do not transmit private code or credentials.
5. Record facts with evidence and scope. Note stale or missing evidence and potential impact. Stop when new searches no longer affect the planning decision.

## Evidence labels
- OBSERVED: directly supported by inspected code, config, test output or reliable primary documentation.
- INFERRED: reasoned from identified evidence, not confirmed.
- UNKNOWN: evidence absent, inaccessible or conflicting.
- CONSTRAINT: authoritative user/project requirement or approved policy.

## Contrastive examples
Good: “OBSERVED: `src/.../routes.py:42` calls the existing use case (replace with actual observed path and line). UNKNOWN: gateway route is managed externally; no access to that repository.”
Bad: “Gateway authorizer is configured correctly; use async SQLAlchemy,” without reading config or checking versions.

Greenfield: confirm runtime constraints, access patterns, integration contracts and available environments; flag unknown traffic assumptions. Do not create a hypothetical existing module map.

## Stop conditions
Research is sufficient when Plan can identify affected boundaries, dependencies, existing behavior, risks and unresolved decisions. For a high-risk uncertainty, identify a focused spike or human decision. Do not research indefinitely or silently resolve conflicting requirements.
