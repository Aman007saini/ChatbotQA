"""Simple CLI for QABot"""
from .bot import QABot


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Simple AI Q&A CLI")
    parser.add_argument("--no-color", action="store_true", help="Don't use color in output (not implemented)")
    args = parser.parse_args()

    bot = QABot()
    print("QABot — type a question, Ctrl-C to exit.")
    try:
        while True:
            q = input("> ")
            if not q:
                continue
            ans = bot.answer(q)
            print(ans)
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")


if __name__ == "__main__":
    main()
