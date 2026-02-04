# SSH Tool-Calling Agent

An intelligent agent that interacts with a remote Linux machine over SSH using natural language commands. Built with `smolagents` and `paramiko`, it allows you to execute shell commands on a remote host by simply describing what you want to do.

## Features

- Natural language interface for remote system administration
- Secure SSH connection with password or key authentication
- Configurable via YAML (separate credentials and model settings)
- Command-line interface: pass instructions directly as arguments
- Extensible tool architecture (easy to add more tools)

## Usage

### Install dependencies:
```bash
pip install smolagents paramiko pyyaml
```

### Configuration

Create a `config.yaml` file, for example:

```yaml
ssh:
  hostname: "192.168.0.39"
  username: "ubuntu"
  password: "ubuntu"

model:
  model_id: "qwen3"
  api_base: "http://localhost:1234/v1"
  api_key: "lm-studio"
```

### Run from CLI

```bash
python agent.py "Find out what OS is installed on the remote machine"
python agent.py "Get the MAC address of the remote computer"
```
