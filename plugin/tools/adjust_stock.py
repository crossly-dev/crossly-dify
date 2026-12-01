from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from crossly_client import CrosslyClient, CrosslyError, csv, pick, seg  # noqa: F401


class AdjustStockTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            result = self._call(CrosslyClient(self.runtime.credentials.get("crossly_pat", "")), tool_parameters)
        except (CrosslyError, ValueError) as e:
            yield self.create_text_message(f"Crossly: {e}")
            return
        yield self.create_json_message(result if isinstance(result, dict) else {"data": result})

    def _call(self, client: CrosslyClient, p: dict[str, Any]) -> Any:
        body = {"reason": p.get("reason")}
        has_delta = p.get("delta") not in (None, "")
        has_set = p.get("set_to") not in (None, "")
        if has_delta == has_set:
            raise ValueError("send exactly one of delta or set_to")
        if has_delta:
            body["delta"] = p["delta"]
        else:
            body["setTo"] = p["set_to"]
        if p.get("note"):
            body["note"] = p["note"]
        return client.post(f"/v1/inventory/{seg(p, 'item_id')}/adjust", json=body)
