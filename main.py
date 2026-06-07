import argparse
import sys

from config import require_api_key
from screener import ScreeningResult, needs_review, screen_url


def _print_result(res: ScreeningResult) -> None:
    a = res.assessment
    print(f"Name:   {res.name}")
    print(f"DOB:    {res.dob}")
    print(f"URL:    {res.article.url}")
    if res.article.title:
        print(f"Title:  {res.article.title}")
    print(f"Match:  {a.match.value.upper()}")
    print(f"  {a.match_justification}")
    print(f"AMS:    {a.sentiment.value.upper()}")
    print(f"  {a.sentiment_justification}")
    print(f" {'Action: REQUIRES MANUAL REVIEW' if needs_review(a) else ''}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", "--name", required=True, help="Full name to screen")
    parser.add_argument("-d", "--dob", required=True, help="Date of birth (e.g. 1980-04-12 or 12/04/1980)")
    parser.add_argument("-u", "--url", required=True, help="News article URL")
    args = parser.parse_args(argv)

    require_api_key()
    res = screen_url(args.name, args.dob, args.url)
    _print_result(res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
