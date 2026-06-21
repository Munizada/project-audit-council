# Architecture checklist

## Boundaries

Check:

- UI logic separated from business rules
- controllers/routes not doing heavy domain work
- domain logic not tied directly to framework when avoidable
- data access not scattered randomly
- config centralized
- auth/permission logic reusable and consistent

## Maintainability

Check:

- large files doing too much
- duplicated logic
- naming inconsistencies
- circular dependencies
- dead code
- TODO/FIXME in important flows
- fallback logic hiding failures
- mocks in production paths

## Complexity

Check:

- overengineered abstractions
- underengineered critical paths
- confusing folder structure
- unclear ownership of modules
- inconsistent error and result patterns

## Scalability and change risk

Check:

- hot paths with unbounded work
- missing pagination
- tight coupling to external services
- hardcoded assumptions
- poor testability
- lack of observability in critical workflows

## Recommendation rules

For architectural recommendations:

- prefer minimal, staged refactors
- identify the pain and expected payoff
- avoid rewriting the project unless the evidence demands it
- separate urgent risk from long-term polish
