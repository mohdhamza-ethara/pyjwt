from __future__ import annotations
import json
import warnings
from calendar import timegm
from collections.abc import Iterable
from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING, Any
from . import api_jws
from .exceptions import DecodeError, ExpiredSignatureError, ImmatureSignatureError, InvalidAudienceError, InvalidIssuedAtError, InvalidIssuerError, MissingRequiredClaimError
from .warnings import RemovedInPyjwt3Warning
if TYPE_CHECKING:
    from .algorithms import AllowedPrivateKeys, AllowedPublicKeys

class PyJWT:

    def __init__(self, options: dict[str, Any] | None=None) -> None:
        if options is None:
            options = {}
        self.options: dict[str, Any] = {**self._get_default_options(), **options}

    @staticmethod
    def _get_default_options() -> dict[str, bool | list[str]]:
        pass

    def encode(self, payload: dict[str, Any], key: AllowedPrivateKeys | str | bytes, algorithm: str | None='HS256', headers: dict[str, Any] | None=None, json_encoder: type[json.JSONEncoder] | None=None, sort_headers: bool=True) -> str:
        pass

    def _encode_payload(self, payload: dict[str, Any], headers: dict[str, Any] | None=None, json_encoder: type[json.JSONEncoder] | None=None) -> bytes:
        """
        Encode a given payload to the bytes to be signed.

        This method is intended to be overridden by subclasses that need to
        encode the payload in a different way, e.g. compress the payload.
        """
        pass

    def decode_complete(self, jwt: str | bytes, key: AllowedPublicKeys | str | bytes='', algorithms: list[str] | None=None, options: dict[str, Any] | None=None, verify: bool | None=None, detached_payload: bytes | None=None, audience: str | Iterable[str] | None=None, issuer: str | None=None, leeway: float | timedelta=0, **kwargs: Any) -> dict[str, Any]:
        pass

    def _decode_payload(self, decoded: dict[str, Any]) -> Any:
        """
        Decode the payload from a JWS dictionary (payload, signature, header).

        This method is intended to be overridden by subclasses that need to
        decode the payload in a different way, e.g. decompress compressed
        payloads.
        """
        pass

    def decode(self, jwt: str | bytes, key: AllowedPublicKeys | str | bytes='', algorithms: list[str] | None=None, options: dict[str, Any] | None=None, verify: bool | None=None, detached_payload: bytes | None=None, audience: str | Iterable[str] | None=None, issuer: str | None=None, leeway: float | timedelta=0, **kwargs: Any) -> Any:
        pass

    def _validate_claims(self, payload: dict[str, Any], options: dict[str, Any], audience=None, issuer=None, leeway: float | timedelta=0) -> None:
        pass

    def _validate_required_claims(self, payload: dict[str, Any], options: dict[str, Any]) -> None:
        pass

    def _validate_iat(self, payload: dict[str, Any], now: float, leeway: float) -> None:
        pass

    def _validate_nbf(self, payload: dict[str, Any], now: float, leeway: float) -> None:
        pass

    def _validate_exp(self, payload: dict[str, Any], now: float, leeway: float) -> None:
        pass

    def _validate_aud(self, payload: dict[str, Any], audience: str | Iterable[str] | None, *, strict: bool=False) -> None:
        pass

    def _validate_iss(self, payload: dict[str, Any], issuer: Any) -> None:
        pass
_jwt_global_obj = PyJWT()
encode = _jwt_global_obj.encode
decode_complete = _jwt_global_obj.decode_complete
decode = _jwt_global_obj.decode