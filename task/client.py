import json
from ctypes import ArgumentError
from typing import Any

import requests

from task.models.message import Message
from task.models.role import Role
from task.tools.base import BaseTool


class DialClient:
    def __init__(
        self,
        endpoint: str,
        deployment_name: str,
        api_key: str,
        tools: list[BaseTool] | None = None,
        debug: bool = False,
    ):
        if not api_key:
            raise ArgumentError("api_key is not provided")

        self.__endpoint = (
            f"{endpoint}/openai/deployments/{deployment_name}/chat/completions"
        )
        self.__api_key = api_key
        self.__tools = [tool.schema for tool in tools] if tools else None
        self.__debug = debug
        self.__tools_dict: dict[str, BaseTool] = {}

        if tools:
            for tool in tools:
                self.__tools_dict[tool.name] = tool

        if self.__debug:
            print("🟢 DialClient initialized")
            print(f"    Endpoint: {self.__endpoint}")
            print(f"    Tools:\n {json.dumps(self.__tools, indent=2)}")

    def get_completion(self, messages: list[Message]) -> Message:
        headers = {"api-key": self.__api_key, "Content-Type": "application/json"}
        request_data = {
            "messages": [msg.to_dict() for msg in messages],
            "tools": self.__tools,
        }

        if self.__debug:
            print("🚀 Get complition:")
            print(f"Headers:\n {json.dumps(headers, indent=2)}")
            print(f"request data:\n {json.dumps(request_data['messages'], indent=2)}")
            print("-" * 50)

        response = requests.post(
            url=self.__endpoint, headers=headers, json=request_data
        )

        if response.status_code == 200:
            response_data = response.json()
            if self.__debug:
                print("🚀 Complition response:")
                print(json.dumps(response_data, indent=2))
                print("-" * 50)
            choice = response_data["choices"][0]
            message_data = choice["message"]
            content = message_data["content"]

            if choice["finish_reason"] == "tool_calls":
                tool_calls = message_data["tool_calls"]
                messages.append(
                    Message(role=Role.AI, content=content, tool_calls=tool_calls)
                )
                tool_messages = self._process_tool_calls(tool_calls)
                messages.extend(tool_messages)
                return self.get_completion(messages)
            else:
                return Message(role=Role.AI, content=content)
        else:
            raise Exception(f"Error: {response.status_code} {response.text}")

    def _process_tool_calls(self, tool_calls: list[dict[str, Any]]) -> list[Message]:
        """Process tool calls and add results to messages."""
        tool_messages = []
        for tool_call in tool_calls:
            tool_call_id = tool_call["id"]
            function = tool_call["function"]
            function_name = function["name"]
            arguments = json.loads(function["arguments"])
            tool_execution_result = self._call_tool(function_name, arguments)
            tool_messages.append(
                Message(
                    role=Role.TOOL,
                    name=function_name,
                    tool_call_id=tool_call_id,
                    content=tool_execution_result,
                )
            )
            if self.__debug:
                print(
                    f"FUNCTION '{function_name}'\n{tool_execution_result}\n{'-' * 50}"
                )  # pyright: ignore[reportOperatorIssue]

        return tool_messages

    def _call_tool(self, function_name: str, arguments: dict[str, Any]) -> str:
        tool = self.__tools_dict[function_name]

        if not tool:
            raise Exception(f"Tool {function_name} not found")

        return tool.execute(arguments)
