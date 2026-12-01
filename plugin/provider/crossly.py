from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from crossly_client import CrosslyClient, CrosslyError


class CrosslyProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            CrosslyClient(credentials.get("crossly_pat", "")).get("/v1/me")
        except CrosslyError as e:
            raise ToolProviderCredentialValidationError(str(e)) from e
        except Exception as e:
            raise ToolProviderCredentialValidationError(f"Could not reach Crossly: {type(e).__name__}") from e
