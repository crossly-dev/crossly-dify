from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from crossly_client import CrosslyClient, CrosslyError, csv, pick, seg  # noqa: F401


class SalesSummaryTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            result = self._call(CrosslyClient(self.runtime.credentials.get("crossly_pat", "")), tool_parameters)
        except (CrosslyError, ValueError) as e:
            yield self.create_text_message(f"Crossly: {e}")
            return
        yield self.create_json_message(result if isinstance(result, dict) else {"data": result})

    def _call(self, client: CrosslyClient, p: dict[str, Any]) -> Any:
        q = pick(p, "days", "tz")
        return {"summary": client.get("/v1/analytics/summary", params=q), "byPlatform": client.get("/v1/analytics/by-platform", params=q)}
