import sys
import os
import argparse
import json
import uvicorn
from backend.graph import build_graph
from backend.fileoracle import process_query

def main():
    parser = argparse.ArgumentParser(description="FileOracle CLI & Web Oracle")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # serve command
    serve_parser = subparsers.add_parser("serve", help="Start FileOracle web server & API")
    serve_parser.add_argument("--host", default="0.0.0.0", help="Host address to bind")
    serve_parser.add_argument("--port", type=int, default=8000, help="Port to listen on")

    # graph command
    graph_parser = subparsers.add_parser("graph", help="Scan local file tree and output JSON attestation graph")
    graph_parser.add_argument("--root", default=".", help="Root directory path to scan")
    graph_parser.add_argument("--out", help="Output JSON file path")

    # query command
    query_parser = subparsers.add_parser("query", help="Query FileOracle AI engine")
    query_parser.add_argument("prompt", help="Question or prompt for FileOracle")

    args = parser.parse_args()

    if args.command == "serve":
        print(f"🔮 Starting FileOracle server on http://{args.host}:{args.port}...")
        uvicorn.run("backend.main:app", host=args.host, port=args.port, reload=False)

    elif args.command == "graph":
        res = build_graph(args.root)
        out_json = json.dumps(res, indent=2)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(out_json)
            print(f"✓ Attestation graph saved to {args.out}")
        else:
            print(out_json)

    elif args.command == "query":
        res = process_query(args.prompt)
        print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
