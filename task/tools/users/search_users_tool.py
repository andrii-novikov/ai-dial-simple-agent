from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import SearchUserRequest


class SearchUsersTool(BaseUserServiceTool):
    @property
    def name(self) -> str:
        return "search_users"

    @property
    def description(self) -> str:
        return "Tool for searching users"

    @property
    def input_schema(self) -> dict[str, Any]:
        return SearchUserRequest.model_json_schema()

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            return self._user_client.search_users(**arguments)
        except Exception as e:
            return f"Error while searching users: {str(e)}"
