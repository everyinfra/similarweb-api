"""SimilarWeb API 示例（SimilarWeb API in Python）。

  python main.py traffic notion.so --out traffic.json        # 流量概览 / traffic overview
  python main.py competitors notion.so --out competitors.csv # 相似网站 / competitors
  python main.py audience notion.so --out audience.json      # 受众画像 / audience
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("traffic", help="网站流量概览 / traffic overview")
    t.add_argument("keyword")
    c = sub.add_parser("competitors", help="相似网站 / similar sites")
    c.add_argument("keyword")
    au = sub.add_parser("audience", help="受众画像 / audience profile")
    au.add_argument("keyword")
    for x in (t, c, au):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "traffic":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "competitors":
        rows, charged = fetch("competitors", {"keyword": a.keyword})
    else:
        rows, charged = fetch("audience", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
