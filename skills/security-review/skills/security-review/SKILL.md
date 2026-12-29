---
name: security-review
description: Review a change for the security mistakes that cause real incidents.
when-to-use: The change touches user input, authentication, authorisation, file paths, SQL or shell commands, secrets, dependencies, or anything exposed to the internet.
---

# Security review

Review the diff, not the whole codebase, and answer each question with a file and line.

## Steps

1. **Map the trust boundary.** What comes from outside: request bodies, query strings,
   headers, uploaded files, webhooks, third-party APIs, queue messages? Mark each entry
   point in the diff.
2. **Check input handling.** Every external value is validated for type, length, range
   and format at the boundary, before it reaches logic.
3. **Check injection sinks.** SQL built by string concatenation, shell commands with
   user data, template strings, `eval`, file paths built from input (`../` traversal),
   redirect URLs, XML/HTML output. Use parameterised queries and argument arrays.
4. **Check authorisation on the server.** For every endpoint: who may call it, and does
   the code check that on the server for this specific object, not just "is logged in".
   Look for object IDs taken from the request without an ownership check.
5. **Check secrets.** No keys, tokens, passwords or connection strings in code, tests,
   logs, error messages or fixtures. Confirm secrets come from environment or a secret
   store, and that a leaked one can be rotated.
6. **Check authentication details.** Session and cookie flags (`HttpOnly`, `Secure`,
   `SameSite`), token expiry, password hashing with a slow algorithm, rate limits on
   login and reset, and that logout actually invalidates.
7. **Check output and errors.** No stack traces, internal paths or version banners sent
   to users; no sensitive data in logs.
8. **Check dependencies and config.** New dependency: is it maintained, pinned, and
   actually needed? Debug mode off, permissive CORS only where intended, TLS enforced.
9. **Write findings with severity.** Critical / high / medium / low, each with file,
   line, why it is exploitable, and the fix. If you find nothing, say what you checked.

## Checklist

- [ ] Every new endpoint has an authorisation check on the server.
- [ ] No string-built SQL, shell or paths from user input.
- [ ] No secrets in the diff.
- [ ] Errors returned to users do not leak internals.
- [ ] New dependency justified and pinned.
- [ ] Findings are specific enough to fix without asking you.

## Anti-patterns

- Reporting "consider input validation" with no file and line.
- Trusting a client-side check, a hidden field or a mobile app for authorisation.
- Blocking a release on a theoretical issue while a real one ships unreported.
- Fixing the symptom (escaping in one view) instead of the sink.
