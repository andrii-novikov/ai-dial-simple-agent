from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserUpdate, UserUpdateRequest


class UpdateUserTool(BaseUserServiceTool):
    @property
    def name(self) -> str:
        return "update_user"

    @property
    def description(self) -> str:
        return "Tool for updating the user"

    @property
    def input_schema(self) -> dict[str, Any]:
        return UserUpdateRequest.model_json_schema()

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            id = arguments["id"]
            new_info = UserUpdate.model_validate(arguments["new_info"])
            return self._user_client.update_user(id, new_info)
        except Exception as e:
            return f"Error while updating a user: {str(e)}"
