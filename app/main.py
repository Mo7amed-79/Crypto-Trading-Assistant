import argparse
from app.orchestrator import Orchestrator


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--once', action='store_true', help='Run pipeline once')
    args = parser.parse_args()

    orchestrator = Orchestrator()
    if args.once:
        orchestrator.run_once()
    else:
        orchestrator.run_loop()


if __name__ == '__main__':
    main()
