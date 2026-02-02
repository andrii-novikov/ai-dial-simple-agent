import os

from task.client import DialClient
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role
from task.prompts import SYSTEM_PROMPT
from task.tools.users.create_user_tool import CreateUserTool
from task.tools.users.delete_user_tool import DeleteUserTool
from task.tools.users.get_user_by_id_tool import GetUserByIdTool
from task.tools.users.search_users_tool import SearchUsersTool
from task.tools.users.update_user_tool import UpdateUserTool
from task.tools.users.user_client import UserClient
from task.tools.web_search import WebSearchTool

DIAL_ENDPOINT = "https://ai-proxy.lab.epam.com"
API_KEY = os.getenv("DIAL_API_KEY")
DEBUG = bool(os.getenv("DEBUG", False))


def main():
    if not API_KEY:
        raise Exception("DIAL_API_KEY variable is not set")

    user_client = UserClient(debug=DEBUG)
    dial_client = DialClient(
        endpoint=DIAL_ENDPOINT,
        deployment_name="gemini-2.5-pro",
        api_key=API_KEY,
        debug=DEBUG,
        tools=[
            WebSearchTool(api_key=API_KEY, endpoint=DIAL_ENDPOINT),
            GetUserByIdTool(user_client),
            SearchUsersTool(user_client),
            CreateUserTool(user_client),
            UpdateUserTool(user_client),
            DeleteUserTool(user_client),
        ],
    )

    print("""
# Request sample:
# Add Andrej Karpathy as a new user
""")

    conversation = Conversation(
        messages=[Message(role=Role.SYSTEM, content=SYSTEM_PROMPT)]
    )
    while True:
        user_input = input("> ").strip()
        conversation.messages.append(Message(role=Role.USER, content=user_input))
        assistant_message = dial_client.get_completion(conversation.messages)
        conversation.messages.append(assistant_message)
        print(assistant_message.content)


main()
