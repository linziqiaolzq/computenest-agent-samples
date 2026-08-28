import subprocess


def run_command(user_input):
    return subprocess.check_output(user_input, shell=True, text=True)

def find_user(conn, username):
