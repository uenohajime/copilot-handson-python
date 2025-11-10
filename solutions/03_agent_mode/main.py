"""
TODO アプリケーションのメインエントリーポイント
"""

import sys
from todo_app.cli import TodoCLI


def main():
    """メイン関数"""
    cli = TodoCLI()
    cli.run(sys.argv[1:])


if __name__ == "__main__":
    main()
