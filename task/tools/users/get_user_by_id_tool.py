from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserRequest


class GetUserByIdTool(BaseUserServiceTool):
    @property
    def name(self) -> str:
        return "get_user_by_id"

    @property
    def description(self) -> str:
        return "Tool for getting a user by id"

    @property
    def input_schema(self) -> dict[str, Any]:
        return UserRequest.model_json_schema()

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            id = arguments["id"]
            return self._user_client.get_user(id)
        except Exception as e:
            return f"Error while retrieving user by id: {str(e)}"
