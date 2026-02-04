import sys
import yaml
from smolagents import OpenAIServerModel, ToolCallingAgent
from ssh_session import SSHInteractiveSession, make_ssh_tool

def main():
    if len(sys.argv) < 2:
        print("Using: python agent.py \"prompt\"")
        sys.exit(1)

    user_instruction = " ".join(sys.argv[1:])

    with open("config.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    ssh_config = config["ssh"]
    model_config = config["model"]

    session = SSHInteractiveSession(
        hostname=ssh_config["hostname"],
        username=ssh_config["username"],
        password=ssh_config["password"]
    )

    model = OpenAIServerModel(
        model_id=model_config["model_id"],
        api_base=model_config["api_base"],
        api_key=model_config["api_key"]
    )

    send_command_tool = make_ssh_tool(session)

    linux_agent = ToolCallingAgent(
        name="linux_agent",
        model=model,
        description="Agent that works with ssh",
        tools=[send_command_tool]
    )

    response = linux_agent.run(user_instruction)
    print(response)

if __name__ == "__main__":
    main()