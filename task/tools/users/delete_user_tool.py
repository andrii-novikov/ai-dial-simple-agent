from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserRequest


class DeleteUserTool(BaseUserServiceTool):
    @property
    def name(self) -> str:
        return "delete_users"

    @property
    def description(self) -> str:
        # TODO: Provide description of this tool
        return "Tool for deleting a user"

    @property
    def input_schema(self) -> dict[str, Any]:
        return UserRequest.model_json_schema()

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            id = arguments["id"]
            return self._user_client.delete_user(id)
        except Exception as e:
            return f"Error while deleting user by id: {str(e)}"
