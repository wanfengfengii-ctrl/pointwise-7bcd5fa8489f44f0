import subprocess
import sys


def main():
    commands = [('-m', 'unittest', '-v', 'test_station'), ('incident.py',), ('rating.py',)]
    codes = [subprocess.run([sys.executable, '-B', *argv]).returncode for argv in commands]
    return int(any(codes))


if __name__ == '__main__':
    raise SystemExit(main())
