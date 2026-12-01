from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from crossly_client import CrosslyClient, CrosslyError, csv, pick, seg  # noqa: F401


class RespondToOfferTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            result = self._call(CrosslyClient(self.runtime.credentials.get("crossly_pat", "")), tool_parameters)
        except (CrosslyError, ValueError) as e:
            yield self.create_text_message(f"Crossly: {e}")
            return
        yield self.create_json_message(result if isinstance(result, dict) else {"data": result})

    def _call(self, client: CrosslyClient, p: dict[str, Any]) -> Any:
        body = {"action": p.get("action")}
        if body["action"] == "counter":
            if p.get("counter_price") in (None, ""):
                raise ValueError("counter_price is required to counter an offer")
            body["counterCents"] = int(round(float(p["counter_price"]) * 100))
        return client.post(f"/v1/offers/{seg(p, 'offer_id')}/respond", json=body)
