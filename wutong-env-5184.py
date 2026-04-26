import os
import json
import subprocess
import argparse

def create_virtualenv(env_name):
    try:
        subprocess.check_call(['python', '-m', 'venv', env_name])
        return f"Virtual environment '{env_name}' created."
    except Exception as e:
        return str(e)

def activate_virtualenv(env_name):
    activate_script = os.path.join(env_name, 'bin', 'activate')
    if os.path.exists(activate_script):
        os.system(f'source {activate_script}')
        return f"Virtual environment '{env_name}' activated."
    else:
        return f"No such virtual environment: {env_name}"

def deactivate_virtualenv():
    try:
        os.system('deactivate')
        return "Virtual environment deactivated."
    except Exception as e:
        return str(e)

def list_virtualenvs():
    envs = [d for d in os.listdir() if os.path.isdir(d) and os.path.exists(os.path.join(d, 'bin', 'activate'))]
    return json.dumps(envs, indent=4)

def main():
    parser = argparse.ArgumentParser(description="Python virtual environment manager CLI")
    subparsers = parser.add_subparsers(dest='command')

    create_parser = subparsers.add_parser('create', help='Create a new virtual environment')
    create_parser.add_argument('env_name', type=str, help='Name of the virtual environment')
    create_parser.set_defaults(func=create_virtualenv)

    activate_parser = subparsers.add_parser('activate', help='Activate an existing virtual environment')
    activate_parser.add_argument('env_name', type=str, help='Name of the virtual environment')
    activate_parser.set_defaults(func=activate_virtualenv)

    deactivate_parser = subparsers.add_parser('deactivate', help='Deactivate the current virtual environment')
    deactivate_parser.set_defaults(func=deactivate_virtualenv)

    list_parser = subparsers.add_parser('list', help='List all existing virtual environments')
    list_parser