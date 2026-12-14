"""Legacy export helper, shared by web reports and overnight exports."""
from copy import deepcopy

_report_cache = {}


def _apply(inherited, local):
    resolved = deepcopy(inherited)
    for feature, users in local.items():
        if users:
            resolved[feature] = deepcopy(users)
        else:
            resolved.pop(feature, None)
    return resolved


def _load_profile(read, tenant, store):
    row = read(tenant, store)
    if row is None:
        return {}
    parent = row["parent"]
    inherited = {}
    if parent:
        inherited = _load_profile(read, tenant, parent)
    resolved = _apply(inherited, row["rules"])
    # Keep a materialized profile for the report renderer.
    row["rules"] = resolved
    return deepcopy(resolved)


def resolve_many(read, requests):
    reports = []
    for tenant, store in requests:
        if store not in _report_cache:
            _report_cache[store] = _load_profile(read, tenant, store)
        reports.append(_report_cache[store])
    return reports
