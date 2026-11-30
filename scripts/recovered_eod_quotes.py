"""Verify separately preserved Unified prices for an operational EOD gap check.

These records are not Trend Birth observations, stage archives or statistical
inputs. A reviewed pin binds every file's exact bytes to one original Unified
Pages artifact. Reading them never repairs or changes an observed archive.
"""
from __future__ import annotations

from datetime import date
import hashlib
import json
import math
from pathlib import Path
import re


SCHEMA = "trend-birth-recovered-eod-quotes-v1"
PINS_SCHEMA = "trend-birth-recovered-eod-quote-sources-v1"
SCOPE = "unified-as-published"
SOURCE_REPOSITORY = "Garrincha077/StockScout-Unified"
SEMANTICS = "raw-prices-captured-in-original-unified-eod-artifact"
DEFAULT_PIN_PATH = Path(__file__).resolve().parent / "data/recovered-eod-quote-sources.json"
MINIMUM_SOURCE_PRICE_COVERAGE = 0.99

_HEX64 = re.compile(r"[0-9a-f]{64}\Z")
_HEX40 = re.compile(r"[0-9a-f]{40}\Z")
_TICKER = re.compile(r"[A-Z0-9][A-Z0-9.-]{0,19}\Z")
_DAY = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
_SOURCE_KEYS = {
    "repository", "workflowRunId", "headSha", "artifactId", "artifactName",
    "artifactSize", "artifactDigest", "unifiedManifestSha256",
}
_RECORD_KEYS = {
    "schemaVersion", "scope", "sessionDate", "runId", "source", "recovery",
    "priceCount", "prices", "excludedTickers",
}


def _error(message: str) -> ValueError:
    return ValueError("Invalid recovered EOD quote evidence: " + message)


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise _error("duplicate JSON key: " + key)
        result[key] = value
    return result


def _invalid_constant(value):
    raise _error("non-finite JSON number: " + value)


def _decode(raw: bytes):
    try:
        return json.loads(raw, object_pairs_hook=_unique_object,
                          parse_constant=_invalid_constant)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise _error("malformed JSON") from error


def _keys(value, expected: set[str], label: str) -> None:
    if not isinstance(value, dict) or set(value) != expected:
        raise _error(label + " schema")


def _hex(value, regex) -> bool:
    return isinstance(value, str) and regex.fullmatch(value) is not None


def _day(value) -> str:
    if not isinstance(value, str) or not _DAY.fullmatch(value):
        raise _error("session date")
    try:
        date.fromisoformat(value)
    except ValueError as error:
        raise _error("session date") from error
    return value


def _positive_integer(value) -> bool:
    return type(value) is int and value > 0


def _valid_price(value) -> bool:
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value) and value > 0
    except OverflowError:
        return False


def _identity(item: dict) -> None:
    day = _day(item.get("sessionDate"))
    source = item.get("source")
    _keys(source, _SOURCE_KEYS, "source")
    if (source["repository"] != SOURCE_REPOSITORY or
            source["artifactName"] != "github-pages" or
            not _hex(source["headSha"], _HEX40) or
            not _hex(source["unifiedManifestSha256"], _HEX64) or
            not isinstance(source["artifactDigest"], str) or
            not source["artifactDigest"].startswith("sha256:") or
            not _hex(source["artifactDigest"][7:], _HEX64) or
            any(not _positive_integer(source[key]) for key in
                ("workflowRunId", "artifactId", "artifactSize"))):
        raise _error("original source identity")
    if item.get("runId") != f"{day}-eod-{source['workflowRunId']}-1":
        raise _error("source run must be the pinned session and original attempt 1")


def _pins(path: Path) -> dict[str, dict]:
    if not path.is_file() or path.is_symlink():
        raise _error("trusted source pins absent")
    document = _decode(path.read_bytes())
    _keys(document, {"schemaVersion", "sources"}, "source pins")
    if document["schemaVersion"] != PINS_SCHEMA or not isinstance(document["sources"], list):
        raise _error("source pins schema")
    result = {}
    for item in document["sources"]:
        _keys(item, {"sessionDate", "runId", "source", "quoteFileSha256"}, "source pin")
        _identity(item)
        if not _hex(item["quoteFileSha256"], _HEX64):
            raise _error("quote file digest pin")
        day = item["sessionDate"]
        if day in result:
            raise _error("duplicate source session: " + day)
        result[day] = item
    return result


def load_verified_recovered_quotes(directory: Path, pins_path: Path = DEFAULT_PIN_PATH,
                                  *, calendar: dict, as_of: str) -> dict[str, dict]:
    """Read pinned raw quote evidence, without producing observed close records.

    Every file must name a completed-calendar session no later than ``as_of``.
    A caller may use only dates strictly before its current publication when
    checking historical continuity. The current session still requires its
    independently validated observed Review quote record.
    """
    as_of = _day(as_of)
    market_days = {row[0] for row in calendar.get("sessions", [])}
    if as_of not in market_days:
        raise _error("current session absent from exchange calendar")
    if directory.is_symlink():
        raise _error("quote evidence directory is a symlink")
    if not directory.exists():
        return {}
    if not directory.is_dir():
        raise _error("quote evidence path is not a directory")
    files = sorted(directory.glob("*.json"))
    if not files:
        return {}
    pins = _pins(pins_path)
    result = {}
    for path in files:
        day = _day(path.stem)
        if not path.is_file() or path.is_symlink():
            raise _error("quote evidence is not a regular file")
        if day not in market_days or day > as_of:
            raise _error("future or non-exchange session: " + day)
        if day not in pins:
            raise _error("unpinned session: " + day)
        raw = path.read_bytes()
        pin = pins[day]
        if hashlib.sha256(raw).hexdigest() != pin["quoteFileSha256"]:
            raise _error("quote file digest mismatch: " + day)
        record = _decode(raw)
        _keys(record, _RECORD_KEYS, "quote record")
        if record["schemaVersion"] != SCHEMA or record["scope"] != SCOPE:
            raise _error("quote scope/schema")
        _identity(record)
        if (record["sessionDate"] != day or record["runId"] != pin["runId"] or
                record["source"] != pin["source"]):
            raise _error("quote/source pin mismatch: " + day)
        recovery = record["recovery"]
        _keys(recovery, {"observedByTrendBirthOnSession", "semantics"}, "recovery")
        if (recovery["observedByTrendBirthOnSession"] is not False or
                recovery["semantics"] != SEMANTICS):
            raise _error("recovery must not claim an observed Trend Birth session")
        prices, excluded = record["prices"], record["excludedTickers"]
        if (not isinstance(prices, dict) or not isinstance(excluded, dict) or
                not _positive_integer(record["priceCount"]) or
                len(prices) != record["priceCount"]):
            raise _error("quote count or price/exclusion map")
        if any(not _hex(ticker, _TICKER) for ticker in set(prices) | set(excluded)):
            raise _error("ticker must be a canonical uppercase symbol")
        if set(prices) & set(excluded):
            raise _error("priced and excluded tickers overlap")
        for ticker, value in prices.items():
            if not _valid_price(value):
                raise _error("non-positive, non-numeric or non-finite price: " + ticker)
        if any(not isinstance(reason, str) or not reason.strip() or len(reason) > 300
               for reason in excluded.values()):
            raise _error("missing or malformed ticker exclusion reason")
        if len(prices) / (len(prices) + len(excluded)) < MINIMUM_SOURCE_PRICE_COVERAGE:
            raise _error("original Unified price coverage below 99%: " + day)
        result[day] = record
    return result
