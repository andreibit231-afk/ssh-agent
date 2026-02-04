import paramiko
import time
from smolagents import tool

class SSHInteractiveSession:
    def __init__(self, hostname, username, password=None, port=22, key_filename=None):
        self.ssh = paramiko.SSHClient()
        self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        self.ssh.connect(
            hostname=hostname,
            port=port,
            username=username,
            password=password,
            key_filename=key_filename
        )

        self.channel = self.ssh.invoke_shell()
        self._read_buffer()

    def _read_buffer(self, delay=1, chunk_size=4096, timeout=5):
        output = ""
        start_time = time.time()

        while True:
            if self.channel.recv_ready():
                data = self.channel.recv(chunk_size).decode('utf-8')
                output += data
                start_time = time.time()
            else:
                time.sleep(0.1)

            if time.time() - start_time > timeout:
                break

        return output
        
    def send_command(self, command: str) -> str:
        """
         Sending a command in an interactive ssh session
         Args:
         command: a bash command that will be executed on the remote machine
         """
        delay=1
        timeout=10
        self.channel.send(command + '\n')
        output = ""
        start_time = time.time()

        while True:
            if self.channel.recv_ready():
                data = self.channel.recv(4096).decode('utf-8')
                output += data
                start_time = time.time()
            else:
                time.sleep(delay)


            if time.time() - start_time > timeout:
                break

        return output.strip()

    def close(self):
        if self.ssh:
            self.ssh.close()
            
def make_ssh_tool(session: SSHInteractiveSession):
    @tool
    def send_command(command: str) -> str:
        """
        Send a bash command to the remote Linux machine via SSH.
        Args:
            command: The shell command to execute remotely.
        """
        return session.send_command(command)
    return send_command